"""把 rcs_ai_tools 嵌入 Python 使用示例：文档检索 + rcs_ops 查询 + 导出 LLM 工具定义。"""

import json
import os

from rcs_ai_tools import (
    rcs_ops_call,
    rcs_ops_describe_operation,
    rcs_ops_list_operations,
    sdk_docs_get_entry,
    sdk_docs_search,
)
from rcs_ai_tools.tools import call_tool, tool_specs


def docs_demo() -> None:
    print("== 1. 文档检索 ==")
    hits = sdk_docs_search("载具绑定", limit=3)
    for row in hits["results"]:
        print(f"  {row['score']:>6}  {row['name']:<24} {row['locator']}")

    entry = sdk_docs_get_entry("OpenSdkCarrierGbtApi.bind")
    print(f"\n条目 {entry['name']} ({entry['locator']})：\n{entry['content'][:300]}...")
    print("关联类型:", [link["name"] for link in entry["links"]])

    # 沿类型链接继续读取参数对象
    if entry["links"]:
        param = sdk_docs_get_entry(entry["links"][0]["target"])
        print(f"\n参数对象 {param['name']}:\n{param['content'][:220]}...")


def ops_demo() -> None:
    print("\n== 2. rcs_ops 操作发现 ==")
    found = rcs_ops_list_operations(keyword="任务链")
    print("匹配操作:", [o["operation"] for o in found["operations"]])

    desc = rcs_ops_describe_operation("tasks.task_chain_list")
    print("接口:", desc["endpoint"], "| 必需参数:", desc["required"])

    if not os.environ.get("RCS_HOST"):
        print("未设置 RCS_HOST，跳过真实调用（设置 RCS_HOST / RCS_USERNAME / RCS_PASSWORD 后可调用）。")
        return
    result = rcs_ops_call("tasks.task_chain_list", {"page_num": 1, "page_size": 3})
    print(json.dumps(result, ensure_ascii=False)[:500])


def function_calling_demo() -> None:
    print("\n== 3. 暴露给 LLM 的 function calling 工具定义 ==")
    specs = tool_specs()
    print("工具数量:", len(specs))
    print("工具名:", [s["name"] for s in specs])
    # 直接按 LLM 的工具调用结果分发
    output = call_tool("sdk_docs_search", {"query": "OpenSdkUuidUtil", "limit": 1})
    print("call_tool 示例:", output["results"][0]["locator"])


if __name__ == "__main__":
    docs_demo()
    ops_demo()
    function_calling_demo()
