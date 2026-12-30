# rcs-ops

RCS 4.x Portal「运营管理」页面查询接口的 Python 客户端（`/portal/subSystem/rcs/`）。

- 复用 Portal 统一登录（`protocolToken` + `challengeCode` + `login`，SHA-256 / SHA-512 双摘要）
- `Authorization: Bearer <token>` 自动续期，接口返回 401/403 或登录态失效时自动重登一次
- 按菜单域拆分：`tasks` / `status` / `messages` / `logs` / `schedule` / `control` / `lookups`
- 只包含查询类接口（分页查询、下拉映射、详情查询、导出查询）

## 安装

```bash
uv sync
```

或直接使用：

```python
from rcs_ops import RcsOpsClient

client = RcsOpsClient(
    host="https://192.168.6.21",
    username="admin",
    password="******",
)
```

也可省略参数，从环境变量读取：`RCS_HOST`、`RCS_USERNAME`、`RCS_PASSWORD`。

```python
with RcsOpsClient() as client:
    chains = client.tasks.task_chain_list(page_num=1, page_size=20)
    print(chains["total"], chains["data"][0]["taskChainCode"])
```

## 域划分

| 属性 | 对应页面 |
| --- | --- |
| `client.tasks` | 任务管理：任务链管理、子任务单管理、WCS 任务状态，以及任务详情/流程实例/异常分析查询 |
| `client.status` | 模型状态：资源排队、货架/料箱/站点/仓位/巷道/堆叠/电梯/充电桩/AMR 业务状态 |
| `client.messages` | 异常处理：发送/接收消息处理（RCS / 其他）、风淋门消息 |
| `client.logs` | 日志管理：操作日志、接口日志、历史地图、SLAM 地图版本、告警数据 |
| `client.schedule` | 调度任务：理库配置 |
| `client.control` | 控制调度：控制干预、任务调度、异常处理、配置查询、资源关系中的数据查询 |
| `client.lookups` | 各页面共用下拉/元数据查询 |

## 常用示例

### 任务链 / 子任务单

```python
# 任务链分页
page = client.tasks.task_chain_list(
    page_num=1,
    page_size=50,
    task_status="2",
    map_code="BB",
    create_time=["2026-12-30 00:00:00", "2026-12-30 23:59:59"],
)

# 任务链详情
code = page["data"][0]["taskChainCode"]
client.tasks.task_chain_query_third_msg(task_chain_code=code, display_rcs=1, display_wcs=1)
client.tasks.task_chain_query_exception_msg(business_key=page["data"][0]["businessKey"])
client.tasks.sub_task_get_by_task_chain(code, page_size=50)

# 子任务单分页
client.tasks.sub_task_page(
    page_num=1,
    page_size=50,
    task_chain_code=code,
    amr_code="5069",
)

# WCS 任务状态（wcs_code 为空时自动取 getWcsServerList 的第一个）
client.tasks.wcs_task_state_page(page_num=1, page_size=50, device_type="lift")
```

### 模型状态

```python
client.status.pod_status_page(page_num=1, page_size=50, map_code="BB")
client.status.box_status_page(page_num=1, page_size=50, map_code="BB")
client.status.site_status_page(page_num=1, page_size=50, site_code="0514340CC0504883")
client.status.bin_status_page(page_num=1, page_size=50, map_code="BB")
client.status.stack_status_page(page_num=1, page_size=50, map_code="BB")
client.status.slot_layer_page(page_num=1, page_size=50, slot_code="RFRL002A02112")
client.status.lift_status_page(page_num=1, page_size=50)
client.status.charge_pile_status_page(page_num=1, page_size=50)
client.status.amr_business_status_page(page_num=1, page_size=50, amr_code="1")
client.status.resource_apply_page(page_num=1, page_size=50)

# 页面筛选下拉
client.status.map_codes()
client.status.execute_statuses()
client.status.lock_statuses()
client.status.pod_types(carrier_category="20")
client.status.box_types()
client.status.show_areas_by_map("BB")
```

### 异常处理（消息）

```python
client.messages.msg_send_page(page_num=1, page_size=50, send_status="9")
client.messages.msg_rcv_page(page_num=1, page_size=50, req_code="CAED9DBEF865F248")
client.messages.msg_send_third_page(page_num=1, page_size=50)
client.messages.msg_rcv_third_page(page_num=1, page_size=50)
client.messages.shower_msg_page(page_num=1, page_size=50)

client.messages.msg_send_req_types()
client.messages.msg_rcv_req_types()
client.messages.msg_rcv_third_req_types()
client.messages.msg_rcpt_statuses()
client.messages.msg_send_statuses()
client.messages.shower_msg_stage_statuses()
```

### 日志管理

```python
client.logs.operate_log_page(page_num=1, page_size=50)
client.logs.interface_log_page(page_num=1, page_size=50)

client.logs.his_elc_map_page(page_num=1, page_size=50, map_code="BB")
client.logs.slam_map_version_page(page_num=1, page_size=50, elc_map_code="BB")
client.logs.slam_map_list_nav_type()

client.logs.alarm_log_page(page_num=1, page_size=50, alarm_module=1, map_code="BB")
client.logs.alarm_type_tree(1)  # 1=AMR 告警, 2=服务器告警
```

### 调度任务 / 控制调度

```python
client.schedule.adjust_task_page(page_num=1, page_size=50)
client.schedule.adjust_task_channels("BB")
client.schedule.adjust_task_bin_types()

client.control.rwcs_status()
client.control.config_share()
client.control.config_query_eqpt_msg(eqpt_code="EQP001", task_count=10)
client.control.config_query_eqpt_info(eqpt_code="EQP001", task_count=10)
client.control.resource_relation_page(page_num=1, page_size=50, relation_type="载具关联车型")
```

### 共用元数据

```python
client.lookups.maps()                  # {"AA": "FRS1", ...}
client.lookups.available_amr_types()
client.lookups.amr_categories()
client.lookups.all_amr()
client.lookups.process_key_map()
client.lookups.device_types()
client.lookups.wcs_server_list()
```

## 导出类查询

以下方法返回二进制内容（`bytes`），由调用方自行保存：

- `client.tasks.sub_task_download(payload)`
- `client.logs.his_elc_map_download(history_id)`
- `client.logs.alarm_log_download(payload)`
- `client.control.config_export(payload)`（返回 zip）
- 页面对应的 `*_check_count` 接口用于导出前校验数量，入参格式与页面一致：
  `{"columnNames": [...], "param": {...}}`

模型状态页（货架/料箱/站点）的状态导出接口未包含在本库中；维保中心接口未包含在本库中。

## 说明

- 所有分页方法返回接口原始 `data` 结构，通常为 `{"total": N, "data": [...]}`。
- 方法额外支持 `**extra` 透传字段，snake_case 会自动转为 camelCase。
- 当前现场（RCS 4.4.2）实测：`/rcs/rcms/web/log/operate/*`、`/rcs/rcms/web/log/interface/page` 以及 `/rcs/rtas/web/taskChain/queryByBusinessKey` 返回「接口不存在」，前端源码中确有这些调用路径，方法已保留以兼容其他版本。
- `/rcs/rcms/web/log/operate/*`、`/log/interface/page` 属于日志管理页面；若现场升级或部署对应模块后即可使用。

## AI 工具（MCP + Python 嵌入）

把 `rcs-tas-sdk-docs` 文档和 `rcs_ops` 查询接口封装成 AI 可调用的工具，包位于 `src/rcs_ai_tools/`：

| 工具 | 作用 |
| --- | --- |
| `sdk_docs_search(query, section?, limit?)` | 检索 810 个 SDK 文档条目，返回 locator（`文件#锚点`）、说明与摘要 |
| `sdk_docs_get_entry(entry, file?)` | 按条目名（`bind`、`OpenSdkCarrierBindParam`、`OpenSdkCarrierGbtApi.bind`）或 locator 读取完整条目 |
| `sdk_docs_read_file(path, offset?, limit?)` | 按行分页读取 `rcs-tas-sdk-docs/` 下的文件 |
| `sdk_docs_sections()` | 查看 7 个分区、103 个分类文件与条目数量 |
| `sdk_docs_guide()` | 读取文档总入口 `AGENTS.md` |
| `rcs_ops_list_domains()` | 列出 7 个查询域及 129 个方法、连接配置状态 |
| `rcs_ops_list_operations(domain?, keyword?)` | 搜索/列出操作：operation 名、摘要、HTTP 路径、必需参数 |
| `rcs_ops_describe_operation(operation)` | 查看操作签名与 `arguments` 的 JSON Schema |
| `rcs_ops_call(operation, arguments?, save_dir?, max_chars?)` | 调用只读查询；二进制结果（xlsx/zip/map）保存到文件并返回 `saved_to` |

### 作为 MCP 服务运行

```bash
uv run rcs-ai-mcp              # stdio（默认），供 Claude Code / Claude Desktop 等 MCP 客户端使用
uv run rcs-ai-mcp --list-tools # 只打印工具定义
uv run python -m rcs_ai_tools  # 等价入口
uv run rcs-ai-mcp --transport streamable-http --host 127.0.0.1 --port 8000
```

项目根目录已提供 `.mcp.json`（Claude Code 会自动识别，首次需确认启用）。手动注册：

```bash
claude mcp add rcs-ai-tools -- uv run --directory D:/24123/Desktop/lib rcs-ai-mcp
```

Claude Desktop 等其他客户端在配置中写：

```json
{
  "mcpServers": {
    "rcs-ai-tools": {
      "command": "uv",
      "args": ["run", "--directory", "D:/24123/Desktop/lib", "rcs-ai-mcp"],
      "env": {
        "RCS_HOST": "https://192.168.6.21",
        "RCS_USERNAME": "admin",
        "RCS_PASSWORD": "******"
      }
    }
  }
}
```

环境变量：

- `RCS_HOST` / `RCS_USERNAME` / `RCS_PASSWORD`：`rcs_ops` 实时查询的连接配置（不配置也能用文档工具）。
- `RCS_SDK_DOCS_DIR`：`rcs-tas-sdk-docs` 目录（默认自动定位仓库内目录）。
- `RCS_AI_OUTPUT_DIR`：二进制下载默认保存目录（默认 `./.rcs_downloads`）。

### 嵌入 Python 代码

```python
from rcs_ai_tools import sdk_docs_search, sdk_docs_get_entry, rcs_ops_list_operations, rcs_ops_call
from rcs_ai_tools.tools import tool_specs, call_tool

# 1) 直接调用
hits = sdk_docs_search("载具绑定", limit=3)
entry = sdk_docs_get_entry("OpenSdkCarrierGbtApi.bind")   # 或用 hits[0]["locator"]
param = sdk_docs_get_entry(entry["links"][0]["target"])   # 沿类型链接继续查参数对象

print(rcs_ops_list_operations(keyword="任务链")["operations"][0])
data = rcs_ops_call("tasks.task_chain_list", {"page_num": 1, "page_size": 10})

# 2) 交给 LLM function calling：tool_specs() 返回 [{name, description, input_schema}, ...]
specs = tool_specs()
result = call_tool("sdk_docs_search", {"query": "queryTaskStatus"})
```

完整示例见 `examples/embed_demo.py`：

```bash
uv run python examples/embed_demo.py
```

测试：

```bash
uv run python -m unittest discover -s tests -v
```
