"""线程安全的基础工具与请求封装。"""

from __future__ import annotations

from typing import Any


def camel(name: str) -> str:
    parts = name.split("_")
    return parts[0] + "".join(p[:1].upper() + p[1:] for p in parts[1:])


def merge_extra(payload: dict, extra: dict) -> dict:
    """把调用方传入的 snake_case 关键字合并成 camelCase 字段。"""
    for key, value in extra.items():
        if value is not None:
            payload[camel(key) if "_" in key else key] = value
    return payload


def time_pair(value: Any) -> tuple[Any, Any] | None:
    if isinstance(value, (list, tuple)) and len(value) == 2:
        return value[0], value[1]
    return None


class ServiceBase:
    def __init__(self, client):
        self._client = client

    def _post(self, prefix: str, path: str, payload: Any = None, **kwargs) -> Any:
        return self._client.request("POST", f"{prefix}{path}", json_body=payload, **kwargs)

    def _get(self, prefix: str, path: str, params: dict | None = None, **kwargs) -> Any:
        return self._client.request("GET", f"{prefix}{path}", params=params, **kwargs)

    def _download(self, prefix: str, path: str, payload: Any = None, **kwargs) -> bytes:
        return self._client.request_raw("POST", f"{prefix}{path}", json_body=payload, **kwargs)

    def _download_get(self, prefix: str, path: str, params: dict | None = None, **kwargs) -> bytes:
        return self._client.request_raw("GET", f"{prefix}{path}", params=params, **kwargs)
