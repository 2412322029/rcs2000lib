"""RCS TAS 文档与 rcs_ops 的 AI 工具集（可嵌入 Python 或作为 MCP 服务运行）。"""

from .docs import (
    DocsIndex,
    get_index,
    resolve_docs_dir,
    reset_index,
    sdk_docs_get_entry,
    sdk_docs_guide,
    sdk_docs_read_file,
    sdk_docs_search,
    sdk_docs_sections,
)
from .ops import (
    get_client,
    get_registry,
    rcs_ops_call,
    rcs_ops_describe_operation,
    rcs_ops_list_domains,
    rcs_ops_list_operations,
    reset_client,
)

__all__ = [
    "DocsIndex",
    "get_client",
    "get_index",
    "get_registry",
    "rcs_ops_call",
    "rcs_ops_describe_operation",
    "rcs_ops_list_domains",
    "rcs_ops_list_operations",
    "reset_client",
    "reset_index",
    "resolve_docs_dir",
    "sdk_docs_get_entry",
    "sdk_docs_guide",
    "sdk_docs_read_file",
    "sdk_docs_search",
    "sdk_docs_sections",
]
