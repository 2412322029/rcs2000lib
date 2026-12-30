"""与框架无关的工具注册表：可直接嵌入 Python Agent（Anthropic / OpenAI function calling）或供 MCP 服务复用。"""

from __future__ import annotations

import inspect
import typing
from typing import Any, Callable

from . import docs, ops
from .ops import _type_schema

TOOL_FUNCTIONS: dict[str, Callable[..., Any]] = {
    # rcs-tas-sdk-docs 文档检索
    "sdk_docs_search": docs.sdk_docs_search,
    "sdk_docs_get_entry": docs.sdk_docs_get_entry,
    "sdk_docs_read_file": docs.sdk_docs_read_file,
    "sdk_docs_sections": docs.sdk_docs_sections,
    "sdk_docs_guide": docs.sdk_docs_guide,
    # rcs_ops 实时查询
    "rcs_ops_list_domains": ops.rcs_ops_list_domains,
    "rcs_ops_list_operations": ops.rcs_ops_list_operations,
    "rcs_ops_describe_operation": ops.rcs_ops_describe_operation,
    "rcs_ops_call": ops.rcs_ops_call,
}


def _input_schema(fn: Callable[..., Any]) -> dict[str, Any]:
    try:
        hints = typing.get_type_hints(fn)
    except Exception:
        hints = dict(getattr(fn, "__annotations__", {}) or {})
    sig = inspect.signature(fn)
    properties: dict[str, Any] = {}
    required: list[str] = []
    for pname, param in sig.parameters.items():
        prop = dict(_type_schema(hints.get(pname, param.annotation)))
        if param.default is inspect.Parameter.empty:
            required.append(pname)
        else:
            prop["default"] = param.default
        properties[pname] = prop
    schema: dict[str, Any] = {"type": "object", "properties": properties}
    if required:
        schema["required"] = required
    return schema


def tool_specs() -> list[dict[str, Any]]:
    """返回可直接传给 LLM 的工具定义列表（name / description / input_schema）。"""
    specs: list[dict[str, Any]] = []
    for name, fn in TOOL_FUNCTIONS.items():
        specs.append(
            {
                "name": name,
                "description": inspect.getdoc(fn) or "",
                "input_schema": _input_schema(fn),
            }
        )
    return specs


def call_tool(name: str, arguments: dict[str, Any] | None = None) -> Any:
    """按工具名调用工具，返回 JSON 可序列化结果。"""
    fn = TOOL_FUNCTIONS.get(name)
    if fn is None:
        raise KeyError(f"未知工具: {name}。可用工具: {', '.join(TOOL_FUNCTIONS)}")
    if arguments is None:
        arguments = {}
    if not isinstance(arguments, dict):
        raise TypeError("arguments 必须是 dict")
    return fn(**arguments)
