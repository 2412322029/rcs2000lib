"""MCP（Model Context Protocol）服务入口：把 rcs-tas-sdk-docs 与 rcs_ops 暴露为 AI 可调用工具。"""

from __future__ import annotations

import argparse
import asyncio
import json
import os

from mcp.server.mcpserver import MCPServer

from . import docs
from .tools import TOOL_FUNCTIONS

INSTRUCTIONS = """\
你是 RCS/TAS 智能助手，可以使用两组工具：

1. RCS-2000 OPEN-SDK 文档（rcs-tas-sdk-docs，静态文档）：
   - sdk_docs_search：按关键词搜索 810 个 SDK 条目（方法 / 类 / 枚举 / 常量），返回 locator。
   - sdk_docs_get_entry：用 locator（如 01-business-api/OpenSdkCarrierGbtApi.md#bind）或条目名（如 bind、OpenSdkCarrierBindParam、OpenSdkCarrierGbtApi.bind）读取完整条目。
   - sdk_docs_read_file / sdk_docs_sections / sdk_docs_guide：分页读文件、查看分区目录、阅读总入口 AGENTS.md。
   回答二开（Groovy/Java SDK 调用、参数对象、枚举、常量、业务API）问题时，先搜索再读条目，并沿条目中的类型链接继续查参数/结果对象。

2. RCS 4.x 运营管理 Portal 实时查询（rcs_ops，只读接口）：
   - rcs_ops_list_domains / rcs_ops_list_operations / rcs_ops_describe_operation：发现域、方法与参数 Schema。
   - rcs_ops_call(operation="域.方法", arguments={...})：调用查询。典型流程：
     rcs_ops_list_operations(keyword="任务链") -> rcs_ops_describe_operation("tasks.task_chain_list") -> rcs_ops_call(...)。
   连接配置来自环境变量 RCS_HOST / RCS_USERNAME / RCS_PASSWORD；结果过大时优先缩小 page_size 或增加过滤条件。
"""


def build_server() -> MCPServer:
    server = MCPServer(
        name="rcs-ai-tools",
        instructions=INSTRUCTIONS,
        version="0.1.0",
    )
    for name, fn in TOOL_FUNCTIONS.items():
        server.add_tool(fn, name=name)
    return server


def main(argv: list[str] | None = None) -> None:
    parser = argparse.ArgumentParser(
        prog="rcs-ai-mcp",
        description="RCS TAS 文档 + rcs_ops 查询工具的 MCP 服务",
    )
    parser.add_argument("--transport", choices=["stdio", "sse", "streamable-http"], default="stdio")
    parser.add_argument("--host", default="127.0.0.1", help="sse / streamable-http 监听地址")
    parser.add_argument("--port", type=int, default=8000, help="sse / streamable-http 监听端口")
    parser.add_argument("--docs-dir", default="", help="rcs-tas-sdk-docs 目录（也可用环境变量 RCS_SDK_DOCS_DIR）")
    parser.add_argument("--list-tools", action="store_true", help="打印工具定义后退出，不启动服务")
    args = parser.parse_args(argv)

    if args.docs_dir:
        os.environ[docs.DOCS_DIR_ENV] = args.docs_dir

    server = build_server()
    if args.list_tools:
        tools = asyncio.run(server.list_tools())
        payload = [
            {"name": t.name, "description": t.description, "input_schema": t.input_schema}
            for t in tools
        ]
        print(json.dumps(payload, ensure_ascii=False, indent=2))
        return

    if args.transport == "stdio":
        server.run("stdio")
    elif args.transport == "sse":
        server.run("sse", host=args.host, port=args.port)
    else:
        server.run("streamable-http", host=args.host, port=args.port)
