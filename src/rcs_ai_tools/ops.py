"""rcs_ops 客户端方法的 AI 工具层。

通过反射把 ``RcsOpsClient`` 各域（tasks/status/messages/logs/schedule/control/lookups）的
公开查询方法暴露为「发现 -> 描述 -> 调用」三步工具：

* ``rcs_ops_list_operations`` —— 列出 / 搜索可用操作
* ``rcs_ops_describe_operation`` —— 查看参数签名与 JSON Schema
* ``rcs_ops_call`` —— 实际调用并返回 JSON 结果

客户端配置沿用 ``RCS_HOST`` / ``RCS_USERNAME`` / ``RCS_PASSWORD`` 环境变量。
"""

from __future__ import annotations

import inspect
import json
import os
import re
import threading
import types
import typing
from dataclasses import dataclass, field
from datetime import date, datetime, time as dt_time
from decimal import Decimal
from pathlib import Path
from typing import Any

from rcs_ops import RcsOpsClient, RcsOpsError
from rcs_ops.constants import RCMS_WEB, RTAS_WEB
from rcs_ops.services.control import ControlService
from rcs_ops.services.logs import LogService
from rcs_ops.services.lookups import LookupService
from rcs_ops.services.messages import MessageService
from rcs_ops.services.schedule import ScheduleService
from rcs_ops.services.status import StatusService
from rcs_ops.services.tasks import TaskService

DOMAIN_SERVICES: dict[str, type] = {
    "tasks": TaskService,
    "status": StatusService,
    "messages": MessageService,
    "logs": LogService,
    "schedule": ScheduleService,
    "control": ControlService,
    "lookups": LookupService,
}

_DOMAIN_DESCRIPTIONS = {
    "tasks": "任务管理：任务链、子任务单、WCS 任务状态，以及任务详情/流程实例/异常分析查询",
    "status": "模型状态：资源排队、货架/料箱/站点/仓位/巷道/堆叠/电梯/充电桩/AMR 业务状态",
    "messages": "异常处理：发送/接收消息处理（RCS / 其他）、风淋门消息",
    "logs": "日志管理：操作日志、接口日志、历史地图、SLAM 地图版本、告警数据",
    "schedule": "调度任务：理库配置",
    "control": "控制调度：控制干预、任务调度、异常处理、配置查询、资源关系",
    "lookups": "共用下拉/元数据：地图、AMR 类型/类别、流程 key、WCS 服务、区域等",
}

_SAVE_DIR_ENV = "RCS_AI_OUTPUT_DIR"

_BINARY_EXT = {
    "tasks.sub_task_download": ".xlsx",
    "control.config_export": ".zip",
    "logs.alarm_log_download": ".xlsx",
    "logs.his_elc_map_download": ".map",
}

_ENDPOINT_RE = re.compile(
    r"self\._(?P<verb>post|get|download|download_get)\(\s*"
    r"(?P<prefix>RTAS_WEB|RCMS_WEB)\s*,\s*f?\"(?P<path>[^\"]+)\""
)
_PREFIX_VALUES = {"RTAS_WEB": RTAS_WEB, "RCMS_WEB": RCMS_WEB}
_VERB_METHOD = {"post": "POST", "download": "POST", "get": "GET", "download_get": "GET"}


def _type_schema(hint: Any) -> dict[str, Any]:
    if hint is None or hint is inspect.Parameter.empty or hint is Any:
        return {}
    origin = typing.get_origin(hint)
    args = typing.get_args(hint)

    if origin in (typing.Union, types.UnionType):
        non_none = [a for a in args if a is not type(None)]
        if len(non_none) == 1:
            return _type_schema(non_none[0])
        options = [_type_schema(a) for a in non_none]
        return {"anyOf": options} if options else {}

    if hint is bool:
        return {"type": "boolean"}
    if hint is int:
        return {"type": "integer"}
    if hint is float:
        return {"type": "number"}
    if hint is str:
        return {"type": "string"}
    if hint is dict or origin is dict:
        if origin is dict and args and len(args) == 2:
            value_schema = _type_schema(args[1])
            return {"type": "object", "additionalProperties": value_schema} if value_schema else {"type": "object"}
        return {"type": "object"}
    if hint is list or hint is tuple or hint is set or origin in (list, tuple, set):
        if args:
            item = _type_schema(args[0])
            return {"type": "array", "items": item} if item else {"type": "array"}
        return {"type": "array"}
    return {}


def _humanize(name: str) -> str:
    return name.replace("_", " ")


def _extract_endpoint(fn: Any) -> str:
    try:
        source = inspect.getsource(fn)
    except (OSError, TypeError):
        return ""
    m = _ENDPOINT_RE.search(source)
    if not m:
        return ""
    prefix = _PREFIX_VALUES.get(m.group("prefix"), "")
    path = m.group("path")
    return f"{_VERB_METHOD[m.group('verb')]} {prefix}{path}"


@dataclass
class Operation:
    domain: str
    name: str
    fn: Any
    summary: str
    docstring: str
    endpoint: str
    signature: str
    schema: dict[str, Any]
    params: dict[str, dict[str, Any]]
    required: list[str]
    accepts_extra: bool
    returns: str

    @property
    def operation(self) -> str:
        return f"{self.domain}.{self.name}"


@dataclass
class OperationRegistry:
    operations: dict[str, Operation] = field(default_factory=dict)
    by_method: dict[str, list[str]] = field(default_factory=dict)

    @classmethod
    def build(cls) -> "OperationRegistry":
        registry = cls()
        for domain, service_cls in DOMAIN_SERVICES.items():
            for name, member in vars(service_cls).items():
                if name.startswith("_") or not callable(member):
                    continue
                if not isinstance(member, types.FunctionType):
                    continue
                registry.operations[f"{domain}.{name}"] = registry._build_operation(domain, name, member)
                registry.by_method.setdefault(name, []).append(f"{domain}.{name}")
        return registry

    @staticmethod
    def _build_operation(domain: str, name: str, fn: Any) -> Operation:
        try:
            hints = typing.get_type_hints(fn)
        except Exception:
            hints = dict(getattr(fn, "__annotations__", {}) or {})
        sig = inspect.signature(fn)
        properties: dict[str, Any] = {}
        params: dict[str, dict[str, Any]] = {}
        required: list[str] = []
        accepts_extra = False

        for pname, param in sig.parameters.items():
            if pname == "self":
                continue
            if param.kind is inspect.Parameter.VAR_KEYWORD:
                accepts_extra = True
                continue
            if param.kind is inspect.Parameter.VAR_POSITIONAL:
                continue
            hint = hints.get(pname, param.annotation)
            prop = _type_schema(hint)
            has_default = param.default is not inspect.Parameter.empty
            info: dict[str, Any] = {"type": prop.get("type", "any")}
            if has_default:
                default = param.default
                if isinstance(default, (str, int, float, bool)) or default is None:
                    info["default"] = default
                else:
                    info["default"] = str(default)
            else:
                required.append(pname)
            params[pname] = info
            prop = dict(prop)
            if has_default:
                prop["default"] = params[pname]["default"]
            properties[pname] = prop

        schema: dict[str, Any] = {"type": "object", "properties": properties}
        if required:
            schema["required"] = required
        if accepts_extra:
            schema["additionalProperties"] = True

        doc = inspect.getdoc(fn) or ""
        summary = doc.splitlines()[0].strip() if doc else ""
        endpoint = _extract_endpoint(fn)
        if not summary:
            summary = f"{domain} 查询接口" + (f"（{endpoint}）" if endpoint else "")
        ret_hint = hints.get("return", sig.return_annotation)
        if ret_hint is inspect.Signature.empty:
            returns = ""
        elif isinstance(ret_hint, str):
            returns = ret_hint
        else:
            returns = getattr(ret_hint, "__name__", str(ret_hint))
            if returns == "None":
                returns = ""
        display_sig = str(sig).replace("(self, ", "(").replace("(self)", "()")
        return Operation(
            domain=domain,
            name=name,
            fn=fn,
            summary=summary,
            docstring=doc,
            endpoint=endpoint,
            signature=display_sig,
            schema=schema,
            params=params,
            required=required,
            accepts_extra=accepts_extra,
            returns=returns,
        )

    def resolve(self, operation: str) -> Operation:
        key = (operation or "").strip().strip("`")
        if "(" in key:
            key = key.split("(", 1)[0]
        key = key.strip().replace("/", ".").strip(".")
        if key in self.operations:
            return self.operations[key]
        if "." not in key:
            candidates = self.by_method.get(key, [])
            if len(candidates) == 1:
                return self.operations[candidates[0]]
            if len(candidates) > 1:
                raise KeyError(
                    f"方法名 {key} 在多个域中存在，请使用 domain.method 形式: " + ", ".join(candidates)
                )
            # 前缀匹配提示
            similar = [op for op in self.operations if key.lower() in op.lower()][:8]
            hint = f" 相近操作: {', '.join(similar)}" if similar else ""
            raise KeyError(f"未知操作: {operation}。请先调用 rcs_ops_list_operations 查看可用操作。{hint}")
        domain, _, method = key.partition(".")
        if domain not in DOMAIN_SERVICES:
            raise KeyError(f"未知域: {domain}。可用域: {', '.join(DOMAIN_SERVICES)}")
        raise KeyError(f"域 {domain} 中没有方法 {method}。可用: rcs_ops_list_operations(domain='{domain}')")


_registry: OperationRegistry | None = None
_registry_lock = threading.Lock()


def get_registry() -> OperationRegistry:
    global _registry
    if _registry is None:
        with _registry_lock:
            if _registry is None:
                _registry = OperationRegistry.build()
    return _registry


# ----------------------------------------------------------------------
# 客户端生命周期
# ----------------------------------------------------------------------
_client: RcsOpsClient | None = None
_client_lock = threading.Lock()


def get_client() -> RcsOpsClient:
    global _client
    with _client_lock:
        if _client is not None and not getattr(_client, "host", "") and os.environ.get("RCS_HOST"):
            # 进程内先前在未配置环境下创建过客户端，环境变量补齐后重新创建
            close = getattr(_client, "close", None)
            if close:
                close()
            _client = None
        if _client is None:
            _client = RcsOpsClient()
        return _client


def reset_client() -> None:
    """关闭并丢弃当前缓存的客户端（环境变量变更后调用）。"""
    global _client
    with _client_lock:
        if _client is not None:
            close = getattr(_client, "close", None)
            if close:
                close()
            _client = None


# ----------------------------------------------------------------------
# 序列化与结果处理
# ----------------------------------------------------------------------
def _jsonable(value: Any) -> Any:
    if value is None or isinstance(value, (bool, int, float, str)):
        return value
    if isinstance(value, dict):
        return {str(k): _jsonable(v) for k, v in value.items()}
    if isinstance(value, (list, tuple, set)):
        return [_jsonable(v) for v in value]
    if isinstance(value, (datetime, date, dt_time)):
        return value.isoformat()
    if isinstance(value, Decimal):
        return float(value)
    if isinstance(value, bytes):
        return f"<{len(value)} bytes>"
    return str(value)


def _save_binary(data: bytes, op: Operation, save_dir: str = "") -> dict[str, Any]:
    directory = Path(save_dir or os.environ.get(_SAVE_DIR_ENV) or (Path.cwd() / ".rcs_downloads"))
    directory.mkdir(parents=True, exist_ok=True)
    ext = _BINARY_EXT.get(op.operation, ".bin")
    stamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    path = directory / f"{op.domain}_{op.name}_{stamp}{ext}"
    path.write_bytes(data)
    return {
        "ok": True,
        "operation": op.operation,
        "binary": True,
        "saved_to": str(path.resolve()),
        "bytes": len(data),
        "hint": "接口返回二进制文件，已保存到 saved_to 指定的路径。",
    }


# ----------------------------------------------------------------------
# 工具函数
# ----------------------------------------------------------------------
def rcs_ops_list_domains() -> dict[str, Any]:
    """列出 rcs_ops 的查询域、每个域的方法数量及连接配置状态。"""
    registry = get_registry()
    domains = []
    for domain in DOMAIN_SERVICES:
        ops = [op for op in registry.operations.values() if op.domain == domain]
        domains.append(
            {
                "domain": domain,
                "description": _DOMAIN_DESCRIPTIONS.get(domain, ""),
                "operation_count": len(ops),
                "operations": [op.name for op in sorted(ops, key=lambda o: o.name)],
            }
        )
    return {
        "domain_count": len(domains),
        "operation_count": len(registry.operations),
        "domains": domains,
        "configured": {
            "RCS_HOST": bool(os.environ.get("RCS_HOST")),
            "RCS_USERNAME": bool(os.environ.get("RCS_USERNAME")),
            "RCS_PASSWORD": bool(os.environ.get("RCS_PASSWORD")),
        },
        "usage": "先 rcs_ops_describe_operation 查看参数，再 rcs_ops_call(operation='域.方法', arguments={...})。",
    }


def rcs_ops_list_operations(domain: str = "", keyword: str = "") -> dict[str, Any]:
    """列出或搜索 rcs_ops 可调用的查询操作（operation 名、摘要、接口路径、必需参数）。"""
    registry = get_registry()
    domain = (domain or "").strip().lower()
    keyword = (keyword or "").strip().lower()
    if domain and domain not in DOMAIN_SERVICES:
        return {
            "error": f"未知域: {domain}",
            "available_domains": list(DOMAIN_SERVICES),
        }
    terms = [t for t in keyword.split() if t]
    items: list[dict[str, Any]] = []
    for op in sorted(registry.operations.values(), key=lambda o: (list(DOMAIN_SERVICES).index(o.domain), o.name)):
        if domain and op.domain != domain:
            continue
        if terms:
            haystack = " ".join(
                [op.operation, op.summary, op.docstring, op.endpoint, op.domain]
            ).lower()
            if not all(term in haystack for term in terms):
                continue
        items.append(
            {
                "operation": op.operation,
                "summary": op.summary,
                "endpoint": op.endpoint,
                "required": op.required,
                "param_count": len(op.params),
                "accepts_extra": op.accepts_extra,
            }
        )
    return {
        "total": len(items),
        "domain": domain or "all",
        "keyword": keyword,
        "operations": items,
        "hint": "用 rcs_ops_describe_operation(operation) 查看完整参数 Schema。",
    }


def rcs_ops_describe_operation(operation: str) -> dict[str, Any]:
    """查看单个 rcs_ops 操作的说明、签名与 arguments 的 JSON Schema。"""
    registry = get_registry()
    try:
        op = registry.resolve(operation)
    except KeyError as exc:
        return {"error": exc.args[0] if exc.args else str(exc)}
    notes = []
    if op.accepts_extra:
        notes.append(
            "除 properties 中列出的参数外，还可传入任意额外字段（snake_case 会自动转换为 camelCase 传给接口）。"
        )
    if "bytes" in op.returns or "binary" in op.summary or "下载" in op.summary or "导出" in op.summary:
        notes.append("该操作可能返回二进制内容（bytes），rcs_ops_call 会保存为文件并返回 saved_to 路径。")
    notes.append("分页接口通常使用 page_num / page_size 控制分页，返回结构一般为 {\"total\": N, \"data\": [...]}。")
    return {
        "operation": op.operation,
        "domain": op.domain,
        "method": op.name,
        "summary": op.summary,
        "docstring": op.docstring,
        "endpoint": op.endpoint,
        "signature": op.signature,
        "arguments_schema": op.schema,
        "required": op.required,
        "accepts_extra": op.accepts_extra,
        "returns": op.returns,
        "notes": notes,
    }


def rcs_ops_call(
    operation: str,
    arguments: dict[str, Any] | None = None,
    save_dir: str = "",
    max_chars: int = 30000,
) -> dict[str, Any]:
    """调用 rcs_ops 的只读查询操作，返回 JSON 结果；二进制结果保存为文件。"""
    registry = get_registry()
    try:
        op = registry.resolve(operation)
    except KeyError as exc:
        return {"ok": False, "error": exc.args[0] if exc.args else str(exc)}
    if arguments is None:
        arguments = {}
    if not isinstance(arguments, dict):
        return {"ok": False, "error": "arguments 必须是 JSON 对象（dict），例如 {\"page_num\": 1, \"page_size\": 20}"}
    try:
        client = get_client()
        service = getattr(client, op.domain)
        result = getattr(service, op.name)(**arguments)
    except RcsOpsError as exc:
        return {
            "ok": False,
            "operation": op.operation,
            "error": str(exc),
            "code": _jsonable(exc.code),
            "error_type": "RcsOpsError",
        }
    except TypeError as exc:
        return {
            "ok": False,
            "operation": op.operation,
            "error": str(exc),
            "error_type": "TypeError",
            "hint": f"参数不匹配。请调用 rcs_ops_describe_operation('{op.operation}') 查看可用参数: {sorted(op.params)}",
        }
    except Exception as exc:  # noqa: BLE001 - 工具层需要把异常转成可读结果
        return {
            "ok": False,
            "operation": op.operation,
            "error": str(exc),
            "error_type": type(exc).__name__,
        }

    if isinstance(result, (bytes, bytearray)):
        return _save_binary(bytes(result), op, save_dir=save_dir)

    payload: dict[str, Any] = {"ok": True, "operation": op.operation, "result": _jsonable(result)}
    text = json.dumps(payload, ensure_ascii=False, default=str)
    if max_chars and max_chars > 0 and len(text) > max_chars:
        return {
            "ok": True,
            "operation": op.operation,
            "truncated": True,
            "total_chars": len(text),
            "preview": text[:max_chars],
            "hint": (
                f"结果超过 {max_chars} 字符已截断。可缩小 page_size / 增加过滤条件减少数据量，"
                "或调大 max_chars（传 0 表示不截断）。"
            ),
        }
    return payload


def tool_count() -> int:
    return len(get_registry().operations)
