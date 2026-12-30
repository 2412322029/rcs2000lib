"""rcs_ai_tools 单元测试：uv run python -m unittest discover -s tests -v"""

from __future__ import annotations

import asyncio
import json
import tempfile
import unittest
from pathlib import Path
from types import SimpleNamespace
from unittest.mock import patch

from rcs_ai_tools import docs, ops, tools
from rcs_ai_tools.mcp_server import build_server
from rcs_ops import RcsOpsError


class DocsToolsTest(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        docs.reset_index()
        cls.index = docs.get_index()

    def test_index_counts(self):
        self.assertEqual(len(self.index.catalog_rows), 810)
        self.assertEqual(len(self.index.entries), 810)
        sections = docs.sdk_docs_sections()
        self.assertEqual(sections["section_count"], 7)
        self.assertEqual(sections["entry_count"], 810)

    def test_search_english_and_chinese(self):
        top = docs.sdk_docs_search("queryTaskStatus", limit=3)["results"][0]
        self.assertEqual(top["name"], "queryTaskStatus")
        self.assertTrue(top["locator"].startswith("01-business-api/OpenSdkQueryGbtApi.md#"))

        results = docs.sdk_docs_search("载具绑定", limit=3)["results"]
        self.assertTrue(results)
        self.assertIn("Carrier", results[0]["locator"])
        self.assertIn("snippet", results[0])

        filtered = docs.sdk_docs_search("findByParam", section="数据库查询", limit=5)["results"]
        self.assertTrue(filtered)
        self.assertTrue(all(r["section"] == "数据库查询" for r in filtered))

    def test_get_entry_variants(self):
        entry = docs.sdk_docs_get_entry("OpenSdkCarrierGbtApi.bind")
        self.assertEqual(entry["name"], "bind")
        self.assertEqual(entry["locator"], "01-business-api/OpenSdkCarrierGbtApi.md#bind")
        self.assertIn("openSdkCarrierGbtApi.bind(bindParam, header)", entry["content"])
        link_names = [l["name"] for l in entry["links"]]
        self.assertIn("OpenSdkCarrierBindParam", link_names)

        param = docs.sdk_docs_get_entry("01-business-api/OpenSdkCarrierGbtApi.md#bind")
        self.assertEqual(param["name"], "bind")

        baseline = docs.sdk_docs_get_entry("OpenSdkCarrierBindParam")
        self.assertEqual(baseline["name"], "OpenSdkCarrierBindParam")
        self.assertIn("carrierCode", baseline["content"])
        # 链接可以继续解析到同一个条目
        link = entry["links"][0]["target"]
        self.assertEqual(self.index.get_entry(link)["name"], "OpenSdkCarrierBindParam")

        ambiguous = docs.sdk_docs_get_entry("findByParam")
        self.assertTrue(ambiguous["ambiguous"])
        self.assertGreater(ambiguous["count"], 1)

        precise = docs.sdk_docs_get_entry("findByParam", file="04-database/OpenSdkAmrService.md")
        self.assertEqual(precise["description"], "条件查询AMR。")

        missing = docs.sdk_docs_get_entry("no_such_entry_xyz")
        self.assertIn("error", missing)

    def test_read_file_and_traversal(self):
        first = docs.sdk_docs_read_file("AGENTS.md", offset=1, limit=5)
        self.assertEqual(first["start_line"], 1)
        self.assertEqual(first["end_line"], 5)
        self.assertEqual(len(first["content"].split("\n")), 5)
        self.assertTrue(first["has_more"])

        blocked = docs.sdk_docs_read_file("../../README.md")
        self.assertIn("error", blocked)
        absolute = docs.sdk_docs_read_file("D:/Windows/win.ini")
        self.assertIn("error", absolute)

    def test_guide(self):
        guide = docs.sdk_docs_guide()
        self.assertIn("检索流程", guide["content"])


class OpsToolsTest(unittest.TestCase):
    def tearDown(self):
        ops.reset_client()
        ops._client = None

    def test_domains_and_list(self):
        domains = ops.rcs_ops_list_domains()
        self.assertEqual(domains["domain_count"], 7)
        self.assertGreaterEqual(domains["operation_count"], 129)

        listed = ops.rcs_ops_list_operations(domain="tasks")
        self.assertEqual(listed["total"], domains["domains"][0]["operation_count"])

        keyword = ops.rcs_ops_list_operations(keyword="任务链")
        names = [o["operation"] for o in keyword["operations"]]
        self.assertIn("tasks.task_chain_list", names)
        self.assertIn("POST", ops.rcs_ops_list_operations(keyword="taskChain/list")["operations"][0]["endpoint"])

    def test_describe_operation(self):
        desc = ops.rcs_ops_describe_operation("tasks.task_chain_list")
        self.assertEqual(desc["endpoint"], "POST /rcs/rtas/web/taskChain/list")
        props = desc["arguments_schema"]["properties"]
        self.assertEqual(props["page_size"]["type"], "integer")
        self.assertEqual(props["page_size"]["default"], 50)
        self.assertTrue(desc["accepts_extra"])
        self.assertTrue(desc["arguments_schema"]["additionalProperties"])

        unique = ops.rcs_ops_describe_operation("alarm_log_page")
        self.assertEqual(unique["operation"], "logs.alarm_log_page")

        ambiguous = ops.rcs_ops_describe_operation("maps")
        self.assertIn("error", ambiguous)
        self.assertIn("lookups.maps", ambiguous["error"])

        missing = ops.rcs_ops_describe_operation("tasks.nope")
        self.assertIn("error", missing)

    def _fake_client(self):
        calls = {}

        def task_chain_list(page_num=1, page_size=50, **extra):
            calls["args"] = {"page_num": page_num, "page_size": page_size, **extra}
            return {"total": 2, "data": [{"taskChainCode": "TC-1"}, {"taskChainCode": "TC-2"}]}

        def sub_task_download(payload=None, **extra):
            return b"PK\x03\x04fake-xlsx"

        def alarm_log_page(alarm_module=1, **extra):
            raise RcsOpsError("接口不存在", code="404")

        def interface_log_page(page_num=1):
            return {"data": "x" * 5000}

        def alarm_type_tree(alarm_module=1):
            return []

        client = SimpleNamespace(
            tasks=SimpleNamespace(task_chain_list=task_chain_list, sub_task_download=sub_task_download),
            logs=SimpleNamespace(
                alarm_log_page=alarm_log_page, interface_log_page=interface_log_page, alarm_type_tree=alarm_type_tree
            ),
        )
        return client, calls

    def test_call_success_and_extra(self):
        fake, calls = self._fake_client()
        ops._client = fake
        res = ops.rcs_ops_call(
            "tasks.task_chain_list",
            {"page_num": 1, "page_size": 2, "task_chain_code": "TC-1"},
        )
        self.assertTrue(res["ok"])
        self.assertEqual(res["result"]["total"], 2)
        self.assertEqual(calls["args"]["task_chain_code"], "TC-1")

    def test_call_binary_saved(self):
        fake, _ = self._fake_client()
        ops._client = fake
        with tempfile.TemporaryDirectory() as tmp:
            res = ops.rcs_ops_call("tasks.sub_task_download", {}, save_dir=tmp)
            self.assertTrue(res["ok"])
            self.assertTrue(res["binary"])
            saved = Path(res["saved_to"])
            self.assertTrue(saved.is_file())
            self.assertEqual(saved.suffix, ".xlsx")
            self.assertEqual(saved.read_bytes(), b"PK\x03\x04fake-xlsx")

    def test_call_errors_and_truncation(self):
        fake, _ = self._fake_client()
        ops._client = fake
        self.assertFalse(ops.rcs_ops_call("logs.alarm_log_page", {"alarm_module": 1})["ok"])
        bad = ops.rcs_ops_call("logs.alarm_type_tree", {"unknown_param": 1})
        self.assertFalse(bad["ok"])
        self.assertEqual(bad["error_type"], "TypeError")

        truncated = ops.rcs_ops_call("logs.interface_log_page", {}, max_chars=200)
        self.assertTrue(truncated["truncated"])
        self.assertEqual(len(truncated["preview"]), 200)

        self.assertIn("error", ops.rcs_ops_call("nope.nope"))
        self.assertIn("error", ops.rcs_ops_call("tasks.task_chain_list", ["not", "dict"]))


class ToolRegistryTest(unittest.TestCase):
    def test_tool_specs_and_dispatch(self):
        specs = tools.tool_specs()
        names = [s["name"] for s in specs]
        self.assertEqual(len(specs), 9)
        self.assertIn("sdk_docs_search", names)
        self.assertIn("rcs_ops_call", names)
        for spec in specs:
            self.assertEqual(spec["input_schema"]["type"], "object")
            self.assertTrue(spec["description"])

        result = tools.call_tool("sdk_docs_search", {"query": "OpenSdkDateUtil", "limit": 1})
        self.assertEqual(result["count"], 1)
        with self.assertRaises(KeyError):
            tools.call_tool("not_a_tool", {})


class McpServerTest(unittest.TestCase):
    def test_list_and_call_tools(self):
        async def run():
            server = build_server()
            listed = await server.list_tools()
            self.assertEqual(len(listed), 9)
            result = await server.call_tool("sdk_docs_search", {"query": "JSON转List", "limit": 3})
            payload = json.loads(result.content[0].text)
            self.assertTrue(any(r["name"] == "jsonToList" for r in payload["results"]))
            result = await server.call_tool("rcs_ops_list_domains", {})
            self.assertEqual(json.loads(result.content[0].text)["domain_count"], 7)

        asyncio.run(run())


if __name__ == "__main__":
    unittest.main()
