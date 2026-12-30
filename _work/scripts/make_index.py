#!/usr/bin/env python3
"""Generate catalog.md and AGENTS.md for the converted RCS-2000 OPEN-SDK docs.

Usage: python -I make_index.py <sdk.html> <docs_dir>
"""
import importlib.util
import os
import posixpath
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
spec = importlib.util.spec_from_file_location("convert", os.path.join(HERE, "convert.py"))
conv_mod = importlib.util.module_from_spec(spec)
spec.loader.exec_module(conv_mod)

SRC_URL = conv_mod.SRC_URL
FETCH_DATE = conv_mod.FETCH_DATE

SECTION_INFO = {
    "业务API": ("01-business-api/", "对外业务接口（GBT / v3）。调用形如 `openSdkXxxGbtApi.method(param, header)`，`header` 为请求头 Map，必带 `X-lr-request-id`。"),
    "SDK": ("02-sdk/", "Java 风格 SDK 门面类（`xxxOpenSdk.method(...)`），直接调用 RCS 内部能力：设备、载具、电梯、外设、站点、仓位、路径、子任务、任务链、资源、消息等。"),
    "通信": ("03-communication/", "RCS / WCS 跨服务通信（`OpenSdkRcsCommMgr`、`OpenSdkWcsCommMgr`）。"),
    "数据库查询": ("04-database/", "数据库表查询服务（`openSdkXxxService.findByParam / get / findAll`），每张表一个 `OpenSdk*Service`。"),
    "工具类": ("05-utils/", "通用工具：时间、JSON、Redis、锁、系统参数、数据字典、Excel、HTTP、UUID、多语言、服务注册等。"),
    "基线类封装": ("06-baseline/", "SDK 用到的常量、枚举、实体、DTO、信息/参数/结果/值对象（字段定义、继承来源、取值）。"),
    "原生对象": ("07-native/", "未封装的原生 DTO 与 param 对象定义。"),
}

# (intent, [(label, path[, anchor]), ...], note)
ROUTES = [
    ("提交 / 分组 / 取消 / 调整优先级 搬运任务（业务接口）",
     [("OpenSdkRobotTaskGbtApi", "01-business-api/OpenSdkRobotTaskGbtApi.md")],
     "`group` `submit` `continueTaskExt` `cancel` `priority` `preTask`"),
    ("查询任务 / 机器人 / 载具状态（业务接口）",
     [("OpenSdkQueryGbtApi", "01-business-api/OpenSdkQueryGbtApi.md")],
     "`queryTaskStatus` `queryRobotStatus` `queryCarrierStatus`"),
    ("v3 查询 / 操作 / 同步",
     [("OpenSdkRobotTaskApiV3", "01-business-api/OpenSdkRobotTaskApiV3.md")],
     "`doQueryAgvStatus` `doQueryTaskStatus` `doOperateRobot` `doSyncSite`"),
    ("绑定 / 解绑 / 锁定载具（业务接口）",
     [("OpenSdkCarrierGbtApi", "01-business-api/OpenSdkCarrierGbtApi.md")],
     "`bind` `unbind` `lock`"),
    ("物料绑定 / 解绑",
     [("OpenSdkMatLabelGbtApi", "01-business-api/OpenSdkMatLabelGbtApi.md")],
     "`bind` `unbind`"),
    ("储位绑定 / 锁定 / 清空",
     [("OpenSdkSlotGbtApi", "01-business-api/OpenSdkSlotGbtApi.md")],
     "`bind` `lock` `lockBin` `clearStack`"),
    ("区域控制：暂停 / 归巢 / 禁行 / 封锁",
     [("OpenSdkZoneGbtApi", "01-business-api/OpenSdkZoneGbtApi.md")],
     "`pause` `homing` `banish` `blockade`"),
    ("外设任务回调（SPI）",
     [("OpenSdkWcsTaskSpi", "01-business-api/OpenSdkWcsTaskSpi.md")],
     "`notify`"),
    ("设备（AMR）信息：车型、业务状态、所在储位、锁定",
     [("AmrOpenSdk", "02-sdk/AmrOpenSdk.md")],
     "`getAmr` `getAmrModel` `findAmr` `getAmrBusinessStatus` `lockAmr` `queryRobotStatus` …"),
    ("设备控制：暂停 / 排除 / 恢复",
     [("AmrControlOpenSdk", "02-sdk/AmrControlOpenSdk.md")],
     "`pauseAmr` `excludeAmr` `removeAmr` `freeAmr`"),
    ("载具：查询、绑定站点/物料、启停、任务校验",
     [("CarrierOpenSdk", "02-sdk/CarrierOpenSdk.md")],
     "49 个方法，如 `getCarrier` `bindCarrierToSite` `bindCarrierToMat` `enable` `disable` `findByParam`"),
    ("电梯：查询、释放",
     [("LiftOpenSdk", "02-sdk/LiftOpenSdk.md")],
     "`findByParam` `getLift` `getLiftFloor` `releaseLift` `releaseLine` `findLiftList`"),
    ("外设（SDK）：查询、交通灯",
     [("EqptOpenSdk", "02-sdk/EqptOpenSdk.md")],
     "`getEqpt` `findByParam` `trafficLightOperation` `releaseByEqptCode`"),
    ("站点 / 点位：站点信息、储位号转换、启停",
     [("SiteOpenSdk", "02-sdk/SiteOpenSdk.md")],
     "`getSite` `getBySiteCode` `getSlotNo` `releaseSite` `enable` `disable` `findByParam`"),
    ("仓位（SDK）",
     [("BinOpenSdk", "02-sdk/BinOpenSdk.md")],
     "`findByParam` `getBinStatusByDataLabel` `updateDataLabelByBin`"),
    ("路径导航：下一段 / 上一段",
     [("RouterInfoOpenSdk", "02-sdk/RouterInfoOpenSdk.md")],
     "`findNextRoute` `findPreRoute` `findNextRouteNoError` `findPreRouteNoError` `getRouterByBin` `findByEnd`"),
    ("子任务：查询 / 取消 / 软取消 / 重执行",
     [("SubTaskOpenSdk", "02-sdk/SubTaskOpenSdk.md")],
     "`getSubTask` `cancelSubTask` `softCancelSubTask` `reExecSubTask` `getStatusBySubTaskCode` …"),
    ("任务链：查询 / 取消",
     [("TaskChainOpenSdk", "02-sdk/TaskChainOpenSdk.md")],
     "`getTaskChain` `findByParam` `cancel` `cancelTaskForce` …"),
    ("资源申请",
     [("ResourceApplyOpenSdk", "02-sdk/ResourceApplyOpenSdk.md")],
     "`findByParam` `getResourceByChainCode` `updateApplyValue` …"),
    ("消息：接收 / 发送 / 上报",
     [("MsgRcvOpenSdk", "02-sdk/MsgRcvOpenSdk.md"), ("MsgRcvThirdOpenSdk", "02-sdk/MsgRcvThirdOpenSdk.md"),
      ("MsgSendOpenSdk", "02-sdk/MsgSendOpenSdk.md"), ("MsgSendThirdOpenSdk", "02-sdk/MsgSendThirdOpenSdk.md"),
      ("MessageReportOpenSdk", "02-sdk/MessageReportOpenSdk.md")],
     "前四个均 `findByParam`；上报 `MessageReportOpenSdk.report`"),
    ("跨系统调用（RCS / WCS 通信）",
     [("OpenSdkRcsCommMgr", "03-communication/OpenSdkRcsCommMgr.md"), ("OpenSdkWcsCommMgr", "03-communication/OpenSdkWcsCommMgr.md")],
     "`invokeRcs` / `sendMsg`"),
    ("按表查询数据库（AMR、站点、载具、仓位、任务、消息……）",
     [("04-database/ 49 个 Service", "04-database/OpenSdkAmrService.md")],
     "49 个 `OpenSdk*Service`，以 `findByParam`（49 处）/ `get`（44 处）为主，另有少量 `findAll` 及专用查询；见「4.4 数据库查询」分区表"),
    ("时间转换 / 格式化",
     [("OpenSdkDateUtil", "05-utils/OpenSdkDateUtil.md")],
     "`date2String` `toDate` `formatISODate` `currentDate2String` …"),
    ("JSON / XML 转换",
     [("OpenSdkJsonUtil", "05-utils/OpenSdkJsonUtil.md")],
     "`toJson` `fromJson` `jsonToList` `toPojo` `xmlToJson` …"),
    ("Redis 缓存 / 分布式锁",
     [("OpenSdkRedisCacheUtils", "05-utils/OpenSdkRedisCacheUtils.md"), ("OpenSdkRedisLockHelper", "05-utils/OpenSdkRedisLockHelper.md")],
     "`set` `get` `setEx` `setNX` `ttl` `del`；`tryLock` `releaseLock`"),
    ("系统参数读写",
     [("OpenSdkSysParamHelper", "05-utils/OpenSdkSysParamHelper.md")],
     "`getValue` `getIntValue` `getBooleanValue` `getParam` `modifyParam` `addParam`"),
    ("数据字典",
     [("OpenSdkDictHelper", "05-utils/OpenSdkDictHelper.md")],
     "`listByNode` `get` `listChildNodes` `listByParentNode`"),
    ("HTTP 请求（加密）",
     [("OpenSdkHttpUtil", "05-utils/OpenSdkHttpUtil.md")],
     "`postEncrypt` `responseEntity`"),
    ("Excel 导出 / 写入",
     [("OpenSdkExcelUtils", "05-utils/OpenSdkExcelUtils.md")],
     "`exportExcel` `write` `getHeadList`"),
    ("UUID（`X-lr-request-id` 生成）",
     [("OpenSdkUuidUtil", "05-utils/OpenSdkUuidUtil.md")],
     "`generateUuid` `generateUuid32` `generateUuid64` `generateUuid128`"),
    ("多语言词条 / 语言上下文",
     [("OpenSdkLocaleContext", "05-utils/OpenSdkLocaleContext.md"), ("OpenSdkUnifyLocaleHelper", "05-utils/OpenSdkUnifyLocaleHelper.md")],
     "`getLangType`；`getText`"),
    ("服务注册 / 服务发现",
     [("OpenSdkUnifyApplicationHelper", "05-utils/OpenSdkUnifyApplicationHelper.md")],
     "`listServers` `getServerByName` `getServerById` `addApplication` …"),
    ("接口结果 code 转换",
     [("OpenSdkRobotTaskApiUtil", "05-utils/OpenSdkRobotTaskApiUtil.md")],
     "`getCode`"),
    ("参数对象 / 结果对象 / 实体 / 枚举 / 常量 的字段定义",
     [("参数对象", "06-baseline/param.md"), ("结果对象", "06-baseline/result.md"), ("数据模型实体类", "06-baseline/domain-models.md"),
      ("枚举类", "06-baseline/enums.md"), ("常量类", "06-baseline/constants.md"), ("信息对象", "06-baseline/info.md")],
     "基线类封装分区，每个类含原始 `robot.glory...` 类名与字段表"),
    ("未封装的原生 DTO / param 对象",
     [("原生对象 DTO", "07-native/dto.md"), ("原生对象 param", "07-native/param.md")],
     "原生对象分区"),
]


def md_cell(s):
    return s.replace("|", "\\|").replace("\n", " ").strip()


def fmt_link(label, path, anchor=None):
    return "[%s](%s%s)" % (label, path, ("#" + anchor) if anchor else "")


def main():
    html_path, docs_dir = sys.argv[1], sys.argv[2]
    conv = conv_mod.Converter(html_path)
    units = conv.units

    # collect metadata
    metas = []
    for ui, u in enumerate(units):
        items = conv.unit_items(ui) if ui > 0 else []
        metas.append({"ui": ui, "section": u["section"], "title": u["title"], "path": u["path"],
                      "intro": u["intro"], "items": items})

    sections = []
    for m in metas:
        if not sections or sections[-1]["name"] != m["section"]:
            sections.append({"name": m["section"], "cats": []})
        sections[-1]["cats"].append(m)
    # intro is not a category section
    sections[0]["intro"] = True

    cat_metas = [m for m in metas if not m["intro"]]
    n_items = sum(len(m["items"]) for m in cat_metas)
    n_h3 = sum(1 for m in cat_metas for it in m["items"] if it["level"] == 3)
    n_h4 = sum(1 for m in cat_metas for it in m["items"] if it["level"] == 4)
    n_examples = 0
    for u in conv.units[1:]:
        for gi in range(u["top"], u["end"]):
            b = conv.blocks[gi]
            if b.name == "div" and "language-" in " ".join(b.get("class") or []) and b.find("pre") is not None:
                n_examples += 1

    # ---------- catalog.md ----------
    cat = []
    cat.append("# 全量条目索引（catalog）")
    cat.append("> RCS-2000 OPEN-SDK 的扁平化检索表：每一行是一个方法 / 类 / 枚举 / 常量组。")
    cat.append("> 来源: <%s> · 抓取日期: %s" % (SRC_URL, FETCH_DATE))
    cat.append("> 用法: `grep -n \"关键词\" catalog.md` → 命中的「条目」链接直达分类文件内的该条目。分区导航与调用约定见 [AGENTS.md](AGENTS.md)。")
    cat.append("> 规模: %d 个分类分区 / %d 个分类文件 / %d 个条目（H3 %d 个 + H4 %d 个）；总览见 [00-overview.md](00-overview.md)" % (
        len([s for s in sections if not s.get("intro")]), len(cat_metas), n_items, n_h3, n_h4))
    cat.append("")

    sec_no = 0
    for s in sections:
        if s.get("intro"):
            continue
        sec_no += 1
        cat.append("## %d. %s（`%s`）\n" % (sec_no, s["name"], SECTION_INFO[s["name"]][0]))
        cat.append("| 条目 | 说明 | 所属分类 |")
        cat.append("| --- | --- | --- |")
        for m in s["cats"]:
            for it in m["items"]:
                desc = md_cell(it["desc"] or "—")
                if len(desc) > 200:
                    desc = desc[:200] + "…"
                nm = it["name"].replace("`", "")
                cat.append("| [%s](%s#%s) | %s | %s |" % (
                    "`" + nm + "`", m["path"], it["id"], desc.replace("`", "\\`") if False else desc,
                    md_cell(m["title"])))
        cat.append("")
    with open(os.path.join(docs_dir, "catalog.md"), "w", encoding="utf-8", newline="\n") as f:
        f.write("\n".join(cat).rstrip() + "\n")

    # ---------- AGENTS.md ----------
    a = []
    a.append("# RCS-2000 OPEN-SDK 文档 · Agent 检索版")
    a.append("> 原页: <%s>（VuePress 站点「RCS-2000 使用手册 › OPEN-SDK说明」，简体中文）" % SRC_URL)
    a.append("> 抓取日期: %s · 规模: 8 个分区 / %d 个分类文件 / %d 个条目（H3 %d + H4 %d）/ %d 段代码示例" % (
        FETCH_DATE, len(cat_metas), n_items, n_h3, n_h4, n_examples))
    a.append("> 本文件是入口：先按「检索流程」定位，再打开目标分类文件；逐条说明见 [catalog.md](catalog.md)。")

    a.append("""
## 1. 检索流程（给 Agent）

1. **不确定去哪找**：先查全量索引，每行带一句话说明和直达链接
   - `grep -n "关键词" catalog.md`
   - 或按下面「4. 分区导航」里的条目名直接定位分类文件
2. **打开命中的分类文件**：每个分类文件开头有 YAML frontmatter（`title` / `section` / `items` / `tags` / `source`）和「目录」表（条目 → 说明 → 锚点）
3. **读条目**：`**sdk调用：**` 给出调用形式；`**输入字段**` 表（字段名 / 字段类型 / 解释）；`**输出字段**` 表（字段类型 / 解释）
4. **追类型定义**：输入/输出表里的 `OpenSdkXxx` 都是链接，指向 `06-baseline/`（参数、结果、实体、枚举、常量、信息对象）或 `07-native/`（原生 DTO、param）中的字段定义
5. **看示例**：业务API 的每个条目下带 `java` 代码块示例（共 %d 段，集中在 `01-business-api/`）
6. **兜底**：`grep -rn "关键词" .` 搜整个目录；字段/枚举值请在对应分类文件内搜，catalog 不含字段级明细
""" % n_examples)

    a.append("## 2. 文档结构与写法约定\n")
    a.append("""```text
rcs-sdk-docs/
├── AGENTS.md           ← 本文件：入口、约定、分区导航、任务速查
├── catalog.md          ← 全量条目索引（810 个条目，带说明与直达链接）
├── 00-overview.md      ← 原页「OPEN-SDK说明」：编写目的、预期读者、使用前言（import 清单）
├── 01-business-api/    ← 业务API（8 个分类文件）
├── 02-sdk/             ← SDK（21）
├── 03-communication/   ← 通信（2）
├── 04-database/        ← 数据库查询（49）
├── 05-utils/           ← 工具类（13）
├── 06-baseline/        ← 基线类封装（8：constants / enums / domain-models / dto / info / param / result / vo）
└── 07-native/          ← 原生对象（2：dto.md / param.md）
```

写法约定（转换自原页，保持一致）：

- **条目标题**：分类文件内 `##`/`###` 标题即方法名或类名；标题前的 `<a id="..."></a>` 是该条目的锚点（目录、catalog、跨文件链接都指向它）
- **sdk调用**：调用形式，如 `openSdkCarrierGbtApi.bind(bindParam, header)`；`OpenSdk…` 是静态工具类时形如 `OpenSdkDateUtil.date2String(date, pattern)`
- **输入字段 / 输出字段**：`字段名 | 字段类型 | 解释` 和 `字段类型 | 解释`；`List<…>`、`Map<String,String>` 等类型同样可点击
- **基线类**：`基线类：robot.glory.xxx.Xxx` 为对应的原始 Java 类全名（含包路径）
- **字段表**：`# | 字段名 | 类型 | 说明`（模型/枚举/常量另有 `值`、`code`、`typeCode`、`name` 等扩展列）；`项目 | 内容` 表给出 `字段总数`、`继承来源`
- 原页代码块的语法高亮标为 javascript，实际内容是 Java 风格的 open-sdk 调用，本文统一用 java 代码围栏
""")

    a.append("""## 3. 调用通用约定（摘自原文与示例）

- **运行环境**：基于 groovy 脚本，在 TAS 业务编排界面做二次开发；脚本内调用 open-sdk 前需按 [00-overview.md](00-overview.md)「使用前言」的 import 清单导入（`robot.glory.tas.open.sdk.param.*`、`…sdk.dto.*`、`…sdk.basic.domain.*`、`…sdk.basic.param.*`、`…sdk.basic.result.*`、`…sdk.enums.*`、`…sdk.utils.*` 等）
- **请求头**：业务API 的 `header` 参数为 `Map<String,String>`，示例注释写明「接口会对请求头做校验，必加」：

```java
Map<String, String> header = new HashMap<>()
header.put("X-lr-request-id", OpenSdkUuidUtil.generateUuid())
OpenSdkBaseResult res = openSdkCarrierGbtApi.bind(bindParam, header)
```

- **返回**：业务API 常见返回 `OpenSdkBaseResult` 或具体结果对象（如 `OpenSdkSubmitResult`、`OpenSdkTaskQueryResult`），查询类返回 `List<…>`；SDK / 数据库查询见各条目「输出字段」
- **调用对象命名**：`sdk调用` 一行中的变量名即示例里的对象名（`openSdkCarrierGbtApi`、`amrOpenSdk`、`carrierOpenSdk`、`openSdkAmrService`、`OpenSdkDateUtil` 等）
- **数量口径**：`04-database/` 的 Service 以 `findByParam`（49 处）/ `get`（44 处）为主，另有少量 `findAll` 及专用查询；`06-baseline/` 的 8 个文件按对象角色分组（不是按业务域），找某个 `OpenSdkXxxParam` 请用 catalog 或 `grep -rn "OpenSdkXxx" 06-baseline/ 07-native/`
""")

    a.append("## 4. 分区导航\n")
    sec_no = 0
    for s in sections:
        if s.get("intro"):
            continue
        sec_no += 1
        d, blurb = SECTION_INFO[s["name"]]
        n_it = sum(len(m["items"]) for m in s["cats"])
        a.append("### 4.%d %s · `%s`（%d 个分类，%d 个条目）\n" % (sec_no, s["name"], d, len(s["cats"]), n_it))
        a.append(blurb + "\n")
        a.append("| 分类 | 条目 |")
        a.append("| --- | --- |")
        for m in s["cats"]:
            items = " ".join("`%s`" % it["name"].replace("|", "\\|") for it in m["items"])
            a.append("| [%s](%s) | %s |" % (md_cell(m["title"]), m["path"], items))
        a.append("")

    a.append("## 5. 常见任务速查\n")
    a.append("| 需求 | 入口 | 说明 / 关键条目 |")
    a.append("| --- | --- | --- |")
    for intent, links, note in ROUTES:
        a.append("| %s | %s | %s |" % (md_cell(intent), " · ".join(fmt_link(l, p) for l, p in links), md_cell(note)))
    a.append("")

    a.append("""## 6. 原站其他页面（未收录进本目录）

- 配置指南：<https://192.168.6.21/web/rcs/docs/guide/>（地图配置、站点类型、库区、避障/精度方案、SLAM 地图等）
- 任务编排：<https://192.168.6.21/web/rcs/docs/process/>（操作按钮介绍、流程列表、流程节点）
- 外部方法：<https://192.168.6.21/web/rcs/docs/externalMethods/>（外部方法简介、全局参数、业务流程节点）
- 其他语言版本：`/web/rcs/docs/en-US`、`/web/rcs/docs/zh-TW`
""")

    agents_text = "\n".join(a).rstrip() + "\n"
    with open(os.path.join(docs_dir, "AGENTS.md"), "w", encoding="utf-8", newline="\n") as f:
        f.write(agents_text)

    print("catalog.md:", os.path.getsize(os.path.join(docs_dir, "catalog.md")), "bytes")
    print("AGENTS.md:", len(agents_text.encode("utf-8")), "bytes")
    print("stats: cats=%d items=%d (h3=%d h4=%d) examples=%d" % (len(cat_metas), n_items, n_h3, n_h4, n_examples))


if __name__ == "__main__":
    main()
