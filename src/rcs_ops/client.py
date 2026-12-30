"""RCS 4.x Portal 统一登录 + 查询请求封装。"""

from __future__ import annotations

import hashlib
import json
import logging
import os
import threading
import time
import uuid
from typing import Any

import httpx

from .constants import RCMS_WEB, RTAS_WEB, UNIFY_PREFIX

logger = logging.getLogger(__name__)

_AUTH_RETRY_HINTS = ("登录", "token", "Token", "未授权", "认证", "鉴权", "过期")

_USER_AGENT = (
    "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 "
    "(KHTML, like Gecko) Chrome/143.0.0.0 Safari/537.36"
)


class RcsOpsError(RuntimeError):
    """RCS 运营管理接口调用失败。"""

    def __init__(self, message: str, code: Any = None, payload: Any = None):
        super().__init__(message)
        self.code = code
        self.payload = payload


def _sha256_upper(text: str) -> str:
    return hashlib.sha256(text.encode("utf-8")).hexdigest().upper()


def _sha512_upper(text: str) -> str:
    return hashlib.sha512(text.encode("utf-8")).hexdigest().upper()


def normalize_host(host: str) -> str:
    host = str(host or "").strip().rstrip("/")
    for suffix in ("/portal/", "/portal"):
        if host.endswith(suffix):
            host = host[: -len(suffix)]
            break
    if host and "://" not in host:
        host = "https://" + host
    return host


class RcsOpsClient:
    """RCS 4.x 运营管理只读查询客户端（同步、线程安全）。

    默认从环境变量 ``RCS_HOST`` / ``RCS_USERNAME`` / ``RCS_PASSWORD`` 读取配置。
    """

    def __init__(
        self,
        host: str | None = None,
        username: str | None = None,
        password: str | None = None,
        *,
        timeout: float = 30.0,
        client_type: str = "web",
        verify: bool = False,
        token_ttl: float = 20 * 60,
    ):
        self.host = normalize_host(host if host is not None else os.environ.get("RCS_HOST", ""))
        self.username = str(username if username is not None else os.environ.get("RCS_USERNAME", ""))
        self.password = str(password if password is not None else os.environ.get("RCS_PASSWORD", ""))
        self.client_type = str(client_type or "web")
        self.timeout = timeout
        self._token_ttl = token_ttl
        self._lock = threading.RLock()
        self._token = ""
        self._login_at = 0.0
        self.client = httpx.Client(
            base_url=self.host,
            verify=verify,
            timeout=timeout,
            headers=self._base_headers(),
            follow_redirects=True,
        )

        from .services.control import ControlService
        from .services.logs import LogService
        from .services.lookups import LookupService
        from .services.messages import MessageService
        from .services.schedule import ScheduleService
        from .services.status import StatusService
        from .services.tasks import TaskService

        self.lookups = LookupService(self)
        self.tasks = TaskService(self)
        self.status = StatusService(self)
        self.messages = MessageService(self)
        self.logs = LogService(self)
        self.schedule = ScheduleService(self)
        self.control = ControlService(self)

    def _base_headers(self) -> dict[str, str]:
        return {
            "User-Agent": _USER_AGENT,
            "Accept": "application/json, text/plain, */*",
            "Accept-Language": "zh-CN;q=0.9",
            "Content-Type": "application/json;charset=UTF-8",
            "X-lr-lang": "zh_CN",
            "X-Lr-Timezone": "CTT",
            "X-lr-source": "RCSFRONT",
            "X-lr-project": "DataMeta",
            "X-lr-subsystem": "rcs",
            "Origin": self.host,
            "Referer": f"{self.host}/portal/login",
        }

    def close(self) -> None:
        try:
            self.client.close()
        except Exception:
            pass

    def __enter__(self):
        return self

    def __exit__(self, exc_type, exc_val, exc_tb):
        self.close()

    @property
    def token(self) -> str:
        return self._token

    # ------------------------------------------------------------------
    # 登录
    # ------------------------------------------------------------------
    def login(self, force: bool = False) -> str:
        with self._lock:
            if not force and self._token and time.time() - self._login_at < self._token_ttl:
                return self._token
            if not self.host:
                raise RcsOpsError("未配置 host（参数 host 或环境变量 RCS_HOST）")
            if not self.username or not self.password:
                raise RcsOpsError("未配置 username / password（参数或环境变量 RCS_USERNAME / RCS_PASSWORD）")

            self._token = ""
            self.client.cookies.clear()
            self.client.headers.pop("Authorization", None)

            resp = self.client.get(f"{UNIFY_PREFIX}/unify/protocol")
            self._raise_http(resp, "获取协议标记失败")

            resp = self.client.get(
                f"{UNIFY_PREFIX}/unify/challengeCode",
                params={"username": self.username, "clientType": self.client_type, "purpose": 0},
            )
            challenge = self._json(resp, "获取 challengeCode 失败")
            data = challenge.get("data") or {}
            code_id = str(data.get("codeId") or "")
            if not code_id:
                raise RcsOpsError(challenge.get("message") or "challengeCode 返回为空", challenge.get("code"), challenge)

            salt = str(data.get("salt") or "")
            payload = {
                "username": self.username,
                "password": _sha256_upper(_sha256_upper(self.password + salt) + code_id),
                "longPwd": _sha512_upper(_sha512_upper(self.password + salt) + code_id),
                "authId": data.get("authId", ""),
                "captchaCode": "",
                "clientType": self.client_type,
                "loginMethod": "0",
            }
            resp = self.client.post(f"{UNIFY_PREFIX}/unify/login", json=payload)
            body = self._json(resp, "登录失败")
            if not body.get("success"):
                raise RcsOpsError(body.get("message") or "登录失败", body.get("code"), body)

            token = str((body.get("data") or {}).get("token") or "")
            if not token:
                raise RcsOpsError("登录成功但未返回 token", body.get("code"))
            self._token = token
            self._login_at = time.time()
            self.client.headers["Authorization"] = f"Bearer {token}"
            logger.info("RCS 登录成功: %s", self.host)
            return token

    # ------------------------------------------------------------------
    # 请求
    # ------------------------------------------------------------------
    @staticmethod
    def _raise_http(resp: httpx.Response, message: str) -> None:
        if resp.status_code in (401, 403):
            raise RcsOpsError(f"{message}: HTTP {resp.status_code}", resp.status_code)
        resp.raise_for_status()

    @staticmethod
    def _json(resp: httpx.Response, message: str) -> dict:
        try:
            body = resp.json()
        except Exception as exc:
            raise RcsOpsError(f"{message}: 响应不是 JSON ({resp.status_code})") from exc
        if not isinstance(body, dict):
            raise RcsOpsError(f"{message}: 响应结构异常")
        return body

    def _raw(self, method: str, path: str, *, params=None, json_body=None, timeout=None, _retry=True) -> httpx.Response:
        self.login()
        try:
            with self._lock:
                resp = self.client.request(
                    method,
                    path,
                    params=params,
                    json=json_body,
                    timeout=timeout or self.timeout,
                    headers={"X-lr-request-id": uuid.uuid4().hex},
                )
        except httpx.HTTPError as exc:
            raise RcsOpsError(f"请求 {path} 失败: {exc}") from exc

        if resp.status_code in (401, 403) and _retry:
            self.login(force=True)
            return self._raw(method, path, params=params, json_body=json_body, timeout=timeout, _retry=False)
        return resp

    def request(self, method: str, path: str, *, params=None, json_body=None, timeout=None) -> Any:
        try:
            resp = self._raw(method, path, params=params, json_body=json_body, timeout=timeout)
        except RcsOpsError:
            raise
        body = self._json(resp, f"请求 {path} 失败")
        if body.get("success") is False or (
            body.get("success") is None
            and body.get("code") not in (None, "0", "0x0000-0000-0000-0000", 0)
            and body.get("data") is None
        ):
            message = str(body.get("message") or "")
            if any(hint in message for hint in _AUTH_RETRY_HINTS) and self._token:
                self.login(force=True)
                resp = self._raw(method, path, params=params, json_body=json_body, timeout=timeout, _retry=False)
                body = self._json(resp, f"请求 {path} 失败")
                if not (body.get("success") is False):
                    return body.get("data")
            raise RcsOpsError(message or f"接口失败: {path}", body.get("code"), body)
        return body.get("data")

    def request_raw(self, method: str, path: str, *, params=None, json_body=None, timeout=None) -> bytes:
        resp = self._raw(method, path, params=params, json_body=json_body, timeout=timeout)
        self._raise_http(resp, f"下载 {path} 失败")
        content_type = resp.headers.get("content-type", "")
        if "application/json" in content_type:
            try:
                body = resp.json()
                if isinstance(body, dict) and body.get("success") is False:
                    raise RcsOpsError(body.get("message") or f"接口失败: {path}", body.get("code"), body)
            except ValueError:
                pass
        return resp.content


__all__ = [
    "RCMS_WEB",
    "RTAS_WEB",
    "UNIFY_PREFIX",
    "RcsOpsClient",
    "RcsOpsError",
    "normalize_host",
]
