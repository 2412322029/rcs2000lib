# RCS-2000 OPEN-SDK 文档 · Agent 检索版
> 原页: <https://192.168.6.21/web/rcs/docs/sdk/>（VuePress 站点「RCS-2000 使用手册 › OPEN-SDK说明」，简体中文）
> 抓取日期: 2026-12-30 · 规模: 8 个分区 / 103 个分类文件 / 810 个条目（H3 664 + H4 146）/ 27 段代码示例
> 本文件是入口：先按「检索流程」定位，再打开目标分类文件；逐条说明见 [catalog.md](catalog.md)。

## 1. 检索流程（给 Agent）

1. **不确定去哪找**：先查全量索引，每行带一句话说明和直达链接
   - `grep -n "关键词" catalog.md`
   - 或按下面「4. 分区导航」里的条目名直接定位分类文件
2. **打开命中的分类文件**：每个分类文件开头有 YAML frontmatter（`title` / `section` / `items` / `tags` / `source`）和「目录」表（条目 → 说明 → 锚点）
3. **读条目**：`**sdk调用：**` 给出调用形式；`**输入字段**` 表（字段名 / 字段类型 / 解释）；`**输出字段**` 表（字段类型 / 解释）
4. **追类型定义**：输入/输出表里的 `OpenSdkXxx` 都是链接，指向 `06-baseline/`（参数、结果、实体、枚举、常量、信息对象）或 `07-native/`（原生 DTO、param）中的字段定义
5. **看示例**：业务API 的每个条目下带 `java` 代码块示例（共 27 段，集中在 `01-business-api/`）
6. **兜底**：`grep -rn "关键词" .` 搜整个目录；字段/枚举值请在对应分类文件内搜，catalog 不含字段级明细

## 2. 文档结构与写法约定

```text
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

## 3. 调用通用约定（摘自原文与示例）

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

## 4. 分区导航

### 4.1 业务API · `01-business-api/`（8 个分类，27 个条目）

对外业务接口（GBT / v3）。调用形如 `openSdkXxxGbtApi.method(param, header)`，`header` 为请求头 Map，必带 `X-lr-request-id`。

| 分类 | 条目 |
| --- | --- |
| [OpenSdkCarrierGbtApi(载具相关接口)](01-business-api/OpenSdkCarrierGbtApi.md) | `bind` `unbind` `lock` |
| [OpenSdkMatLabelGbtApi(物料相关接口)](01-business-api/OpenSdkMatLabelGbtApi.md) | `bind` `unbind` |
| [OpenSdkQueryGbtApi(查询相关接口)](01-business-api/OpenSdkQueryGbtApi.md) | `queryTaskStatus` `queryRobotStatus` `queryCarrierStatus` |
| [OpenSdkRobotTaskGbtApi(任务相关接口)](01-business-api/OpenSdkRobotTaskGbtApi.md) | `group` `submit` `continueTaskExt` `cancel` `priority` `preTask` |
| [OpenSdkSlotGbtApi(储位相关接口)](01-business-api/OpenSdkSlotGbtApi.md) | `bind` `lock` `lockBin` `clearStack` |
| [OpenSdkWcsTaskSpi(外设相关接口)](01-business-api/OpenSdkWcsTaskSpi.md) | `notify` |
| [OpenSdkZoneGbtApi(区域控制相关接口)](01-business-api/OpenSdkZoneGbtApi.md) | `pause` `homing` `banish` `blockade` |
| [OpenSdkRobotTaskApiV3(v3查询相关接口)](01-business-api/OpenSdkRobotTaskApiV3.md) | `doQueryAgvStatus` `doQueryTaskStatus` `doOperateRobot` `doSyncSite` |

### 4.2 SDK · `02-sdk/`（21 个分类，156 个条目）

Java 风格 SDK 门面类（`xxxOpenSdk.method(...)`），直接调用 RCS 内部能力：设备、载具、电梯、外设、站点、仓位、路径、子任务、任务链、资源、消息等。

| 分类 | 条目 |
| --- | --- |
| [AmrOpenSdk(设备SDK)](02-sdk/AmrOpenSdk.md) | `getAmrBusinessStatusByDataLabel` `updateDataLabelByAmr` `getSiteAmrCode` `getAmr` `getAmrModel` `findAmr` `freeAmrToRcs` `getAmrSlotCode` `getAmrSlot` `getSlotAmrCode` `getAmrBusinessStatus` `lockAmr` `amrInSlotCode` `getAmrNumControlCount` `queryRobotStatus` |
| [AmrControlOpenSdk(设备控制SDK)](02-sdk/AmrControlOpenSdk.md) | `pauseAmr` `excludeAmr` `removeAmr` `freeAmr` |
| [CarrierOpenSdk(载具SDK)](02-sdk/CarrierOpenSdk.md) | `getCarrier` `getCarrierType` `getCarrierInfoStructure` `getCarrierHeight` `hasTask` `unAssigned` `releaseCarrier` `bindCarrierToSite` `unbindFromSite` `unbindFromSiteOfCheckCarrierTask(3参数)` `unbindFromSiteOfCheckCarrierTask(4参数)` `bindCarrierToMat` `unbindFromMat` `enable` `disable` `freeCarrier` `replaceCarrier` `genTempCarrierCode` `getCarrierCount` `getCarrierNoByCarrierCode` `getCarrierStatus` `checkAndSaveCarrierTask` `findBoxFromPod` `findCarrierListFromPod` `findCarrierFromSlot` `checkPodCarrierBinHasTask` `checkBoxPodHasTask` `getPodBoxBinTaskNum` `getBoxPodTaskNum` `getPodIdleEmptyBinsNum` `getPodIdleEmptyBins` `checkPodEfStatus` `getCarrierTypeByCarrierInfo` `checkCarrierPosition` `isCarrierOnSite` `carrierHasAmrTask(3参数)` `carrierHasAmrTask(4参数)` `carrierHasAmrTaskLock` `carrierAmrTaskLock` `putDownAndFreeCarrier` `releaseCarrierAndCleanupResources` `isCarrierOnLiftWaitSite` `cancelTaskCarrierIsLift` `genTempCarrierStatusAndBin` `getCarrierByDataLabel` `updateDataLabelByCarrier` `findByParam` `unBindCarrierInBin` `unBindCarrierInSite` |
| [EqptOpenSdk(外设SDK)](02-sdk/EqptOpenSdk.md) | `findByParam` `trafficLightOperation` `getEqptBySlot` `getEqpt` `getEqptBySite` `getEqptBySlotInner` `getEqptBySlotCode` `releaseByEqptCode` |
| [LiftOpenSdk(电梯SDK)](02-sdk/LiftOpenSdk.md) | `findByParam` `getLift` `getLiftFloor` `releaseLift` `releaseLine` `findLiftList` |
| [BinOpenSdk(仓位SDK)](02-sdk/BinOpenSdk.md) | `getBinStatusByDataLabel` `updateDataLabelByBin` `findByParam` |
| [SiteOpenSdk(站点SDK)](02-sdk/SiteOpenSdk.md) | `getSiteStatusByDataLabel` `updateDataLabelBySlot` `findByParam` `getDataLabelBySite` `getSiteCodesByArea` `getSlotNoBySite(单参数)` `getSlotNoBySite(双参数)` `getSlotNoByBin` `getSlotNoByTskReport` `releaseSite` `getSiteStatus` `getBySiteCode` `getSlotNo(SlotCategoryEnum)` `getSlotNo(String)` `getSlotNo(单字符串)` `enable` `disable` `getSite` `getSiteByBinCode` `getSlotModel` `getSlotNoByCodeOrName` |
| [SlotLayerOpenSdk(存储单元层次SDK)](02-sdk/SlotLayerOpenSdk.md) | `findByParam` `getSlotLayerInSite` |
| [StackLineOpenSdk(巷道行SDK)](02-sdk/StackLineOpenSdk.md) | `findByParam` |
| [StackOpenSdk(巷道SDK)](02-sdk/StackOpenSdk.md) | `findByParam` |
| [RouterInfoOpenSdk(路径SDK)](02-sdk/RouterInfoOpenSdk.md) | `getRouterByBin` `findNextRoute` `findPreRoute` `findNextRouteNoError` `findPreRouteNoError` `findByEnd` |
| [CarrierTaskOpenSdk(载具任务SDK)](02-sdk/CarrierTaskOpenSdk.md) | `findByParam` |
| [CrossMapTaskOpenSdk(跨地图任务SDK)](02-sdk/CrossMapTaskOpenSdk.md) | `findByParam` |
| [SubTaskOpenSdk(子任务SDK)](02-sdk/SubTaskOpenSdk.md) | `findByParam` `getStatusBySubTaskCode` `getSubTask` `getTransportTask` `getMoveTask` `cancelSubTask` `reExecSubTask` `getDetectTask` `getChargeTask` `updateSubTaskEndSlot` `updateTaskToRcs` `getLatestSubTaskCode` `getActuatorTask` `getAmrScriptControlTask` `getChangeMapTask` `softCancelSubTask(单参数)` `softCancelSubTask(双参数)` `softCancelSubTaskSystemAuto(双参数)` `softCancelSubTaskSystemAuto(三参数)` `softCancelSubTaskByTaskChain` `checkNextTask` |
| [TaskChainOpenSdk(任务链SDK)](02-sdk/TaskChainOpenSdk.md) | `getTaskChain` `getTaskChainByDataLabel` `updateDataLabelByTaskChain` `findByParam` `getTaskChainInner` `cancelTaskForce` `cancel` |
| [ResourceApplyOpenSdk(资源申请SDK)](02-sdk/ResourceApplyOpenSdk.md) | `getResourceByChainCode` `getResourceByDataLabel` `updateApplyValue` `updateDataLabelByTaskChainCode` `findByParam` |
| [MsgRcvOpenSdk(接收RCS消息SDK)](02-sdk/MsgRcvOpenSdk.md) | `findByParam` |
| [MsgRcvThirdOpenSdk(接收其他消息SDK)](02-sdk/MsgRcvThirdOpenSdk.md) | `findByParam` |
| [MsgSendOpenSdk(发送RCS消息SDK)](02-sdk/MsgSendOpenSdk.md) | `findByParam` |
| [MsgSendThirdOpenSdk(发送其他消息SDK)](02-sdk/MsgSendThirdOpenSdk.md) | `findByParam` |
| [MessageReportOpenSdk(消息上报SDK)](02-sdk/MessageReportOpenSdk.md) | `report` |

### 4.3 通信 · `03-communication/`（2 个分类，5 个条目）

RCS / WCS 跨服务通信（`OpenSdkRcsCommMgr`、`OpenSdkWcsCommMgr`）。

| 分类 | 条目 |
| --- | --- |
| [OpenSdkRcsCommMgr(RCS通信)](03-communication/OpenSdkRcsCommMgr.md) | `invokeRcs(基础)` `invokeRcs(带traceId)` `invokeRcs(指定服务)` |
| [OpenSdkWcsCommMgr(WCS通信)](03-communication/OpenSdkWcsCommMgr.md) | `sendMsg(指定服务对象)` `sendMsg(服务编号)` |

### 4.4 数据库查询 · `04-database/`（49 个分类，110 个条目）

数据库表查询服务（`openSdkXxxService.findByParam / get / findAll`），每张表一个 `OpenSdk*Service`。

| 分类 | 条目 |
| --- | --- |
| [OpenSdkAlarmLogMinService(告警日志操作表)](04-database/OpenSdkAlarmLogMinService.md) | `findByParam` |
| [OpenSdkAlarmTypeService(告警类型表)](04-database/OpenSdkAlarmTypeService.md) | `findByParam` `get` |
| [OpenSdkAmrService(AMR配置表)](04-database/OpenSdkAmrService.md) | `findByParam` `get` `findAll` |
| [OpenSdkAmrStatusService(AMR状态表)](04-database/OpenSdkAmrStatusService.md) | `findByParam` `get` |
| [OpenSdkAmrTypeService(AMR类型表)](04-database/OpenSdkAmrTypeService.md) | `findByParam` `get` |
| [OpenSdkAreaService(区域表)](04-database/OpenSdkAreaService.md) | `findByParam` `get` |
| [OpenSdkBeeperItemService(呼叫器按钮配置表)](04-database/OpenSdkBeeperItemService.md) | `findByParam` `get` |
| [OpenSdkBeeperService(呼叫器信息表)](04-database/OpenSdkBeeperService.md) | `findByParam` `get` |
| [OpenSdkBinRelationService(仓位关联关系表)](04-database/OpenSdkBinRelationService.md) | `findByParam` |
| [OpenSdkBinService(仓位表)](04-database/OpenSdkBinService.md) | `findByParam` `get` |
| [OpenSdkBinTypeService(仓位类型表)](04-database/OpenSdkBinTypeService.md) | `findByParam` `get` |
| [OpenSdkCarrierService(载具表)](04-database/OpenSdkCarrierService.md) | `findByParam` `get` |
| [OpenSdkCarrierTypeInfoService(载具类型参数表)](04-database/OpenSdkCarrierTypeInfoService.md) | `findByParam` `get` |
| [OpenSdkCarrierTypeService(载具类型表)](04-database/OpenSdkCarrierTypeService.md) | `findByParam` `get` `findAll` |
| [OpenSdkChannelService(通道表)](04-database/OpenSdkChannelService.md) | `findByParam` `get` |
| [OpenSdkChargeStrategyService(AMR充电策略表)](04-database/OpenSdkChargeStrategyService.md) | `findByParam` `get` |
| [OpenSdkElcMapService(地图信息表)](04-database/OpenSdkElcMapService.md) | `findByParam` `get` `findWithOutXml` `findAll` |
| [OpenSdkEqpInfoService(外设配置表)](04-database/OpenSdkEqpInfoService.md) | `findByParam` `get` `getByEqpCodeOrName` |
| [OpenSdkFieldExtService(扩展字段对象表)](04-database/OpenSdkFieldExtService.md) | `findByParam` `get` |
| [OpenSdkFieldExtValueService(扩展字段数据表)](04-database/OpenSdkFieldExtValueService.md) | `findByParam` `get` `findFieldExtValue` |
| [OpenSdkLabelRelationService(标签关系表)](04-database/OpenSdkLabelRelationService.md) | `findByParam` `get` |
| [OpenSdkLabelService(标签表)](04-database/OpenSdkLabelService.md) | `findByParam` `get` |
| [OpenSdkLiftFloorService(电梯楼层详情表)](04-database/OpenSdkLiftFloorService.md) | `findByParam` `get` |
| [OpenSdkLiftService(电梯表)](04-database/OpenSdkLiftService.md) | `findByParam` `get` |
| [OpenSdkLiftWaitSiteService(电梯等待点详情表)](04-database/OpenSdkLiftWaitSiteService.md) | `findByParam` `findById` |
| [OpenSdkRackService(存储架表)](04-database/OpenSdkRackService.md) | `findByParam` `get` |
| [OpenSdkResourceRelationService(资源关联关系表)](04-database/OpenSdkResourceRelationService.md) | `findByParam` |
| [OpenSdkRouteInfoService(路径信息表)](04-database/OpenSdkRouteInfoService.md) | `findByParam` `saveAll` |
| [OpenSdkServerService(服务配置表)](04-database/OpenSdkServerService.md) | `findByParam` `findAllServerWithAesKey` `get` |
| [OpenSdkSiteService(站点表)](04-database/OpenSdkSiteService.md) | `findByParam` `get` `getSiteByCoordinate` `getSitesByCoordinates` `getByCode` |
| [OpenSdkSlamMapService(SLAM地图信息表)](04-database/OpenSdkSlamMapService.md) | `findByParam` `get` |
| [OpenSdkStackDetailService(巷道结构详情表)](04-database/OpenSdkStackDetailService.md) | `findByParam` `get` |
| [OpenSdkStackService(巷道表)](04-database/OpenSdkStackService.md) | `findByParam` `get` |
| [OpenSdkAmrBusinessStatusService(AMR业务状态表)](04-database/OpenSdkAmrBusinessStatusService.md) | `findByParam` `get` |
| [OpenSdkBinStatusService(仓位状态表)](04-database/OpenSdkBinStatusService.md) | `findByParam` `get` `findByModelPage` |
| [OpenSdkCarrierStatusService(载具状态表)](04-database/OpenSdkCarrierStatusService.md) | `findByParam` `get` `findByMapCodes` |
| [OpenSdkLiftFloorStatusService(电梯楼层状态表)](04-database/OpenSdkLiftFloorStatusService.md) | `findByParam` `get` `getByFloor` |
| [OpenSdkMsgRcvService(接收RCS消息处理表)](04-database/OpenSdkMsgRcvService.md) | `findByParam` `get` |
| [OpenSdkMsgRcvThirdService(接收其他消息处理表)](04-database/OpenSdkMsgRcvThirdService.md) | `findByParam` `get` |
| [OpenSdkMsgSendService(发送RCS消息处理表)](04-database/OpenSdkMsgSendService.md) | `findByParam` `get` |
| [OpenSdkMsgSendThirdService(发送其他消息处理表)](04-database/OpenSdkMsgSendThirdService.md) | `findByParam` `get` |
| [OpenSdkResourceApplyService(资源申请表)](04-database/OpenSdkResourceApplyService.md) | `findByParam` `get` |
| [OpenSdkResourceReleaseService(资源释放表表)](04-database/OpenSdkResourceReleaseService.md) | `findByParam` `get` |
| [OpenSdkSiteStatusService(站点状态表)](04-database/OpenSdkSiteStatusService.md) | `findByParam` `findHasCarrierSiteStatus` `get` `findEmptySiteStatus` |
| [OpenSdkSlotLayerService(存储单元层次表)](04-database/OpenSdkSlotLayerService.md) | `findByParam` `get` |
| [OpenSdkStackLineStatusService(巷道行状态表)](04-database/OpenSdkStackLineStatusService.md) | `findByParam` `get` |
| [OpenSdkStackStatusService(巷道状态表)](04-database/OpenSdkStackStatusService.md) | `findByParam` `get` |
| [OpenSdkSubTaskService(子任务表)](04-database/OpenSdkSubTaskService.md) | `findByParam` `get` |
| [OpenSdkTaskChainService(任务链表)](04-database/OpenSdkTaskChainService.md) | `findByParam` `get` |

### 4.5 工具类 · `05-utils/`（13 个分类，90 个条目）

通用工具：时间、JSON、Redis、锁、系统参数、数据字典、Excel、HTTP、UUID、多语言、服务注册等。

| 分类 | 条目 |
| --- | --- |
| [OpenSdkLocaleContext(语言上下文解析工具)](05-utils/OpenSdkLocaleContext.md) | `getLangType` |
| [OpenSdkDateUtil(时间转换工具)](05-utils/OpenSdkDateUtil.md) | `内部枚举` `OpenSdkDateUtil.F_DATA_FORMAT` `OpenSdkDateUtil.DATE_FORMAT` `formatISODateString` `formatISODate` `formatDateStringToUTC` `formatDateStringToTimeZone` `utcToDate` `offsetDateTime2String` `currentDate2String` `date2String` `toDate` |
| [OpenSdkDictHelper(数据字典工具)](05-utils/OpenSdkDictHelper.md) | `相关对象` `OpenSdkDictEntryNotifyDTO` `OpenSdkDictNodeNotifyDTO` `listByNode` `get` `listChildNodes` `listByParentNode(单参数)` `listByParentNode(双参数)` |
| [OpenSdkExcelUtils(Excel工具)](05-utils/OpenSdkExcelUtils.md) | `相关对象` `OpenSdkColumnName` `OpenSdkExcelHead` `exportExcel` `getHeadList` `write` |
| [OpenSdkJsonUtil(Json工具)](05-utils/OpenSdkJsonUtil.md) | `jsonToList` `toJson` `fromJson` `toCollection` `toPojo(TypeRef)` `toPojo(内外类)` `json2map` `xmlToJson` |
| [OpenSdkRedisCacheUtils(redis缓存工具)](05-utils/OpenSdkRedisCacheUtils.md) | `set` `get(带类型)` `get` `ttl` `hasKey` `del(单键)` `del(多键)` `setEx(毫秒)` `setNX(无超时)` `setNX(带超时)` `getInt` `getStr` `increment` `decrement` `removeKey` `publishMessage` |
| [OpenSdkRedisLockHelper(redis锁工具)](05-utils/OpenSdkRedisLockHelper.md) | `tryLock` `releaseLock` |
| [OpenSdkSysParamHelper(系统参数工具)](05-utils/OpenSdkSysParamHelper.md) | `相关对象` `OpenSdkSysParamNotifyDTO` `OpenSdkSysParamAddDTO` `getValue(带系统)` `getValue(不带系统)` `getIntValue(带系统)` `getIntValue(不带系统)` `getBooleanValue(带系统)` `getBooleanValue(不带系统)` `getParam(带系统)` `getParam(不带系统)` `modifyParam(带系统)` `modifyParam(不带系统)` `addParam` |
| [OpenSdkUnifyLocaleHelper(统一构架多语言词条获取工具)](05-utils/OpenSdkUnifyLocaleHelper.md) | `getText` |
| [OpenSdkUnifyApplicationHelper(统一构架服务注册工具)](05-utils/OpenSdkUnifyApplicationHelper.md) | `相关对象` `OpenSdkApplicationDTO` `OpenSdkApplicationQueryDTO` `listByParam` `listServers(带系统)` `listServers` `getServerByName(带系统)` `getServerByName` `getServerById(带系统)` `getServerById` `addApplication` |
| [OpenSdkUuidUtil(UUID工具)](05-utils/OpenSdkUuidUtil.md) | `generateUuid` `generateUuid32` `generateUuid64` `generateUuid128` |
| [OpenSdkHttpUtil(http工具)](05-utils/OpenSdkHttpUtil.md) | `相关对象` `OpenSdkApiMsg` `OpenSdkHeaderParam` `responseEntity` `postEncrypt` |
| [OpenSdkRobotTaskApiUtil(接口结果code转换工具)](05-utils/OpenSdkRobotTaskApiUtil.md) | `getCode(OpenSdkResult)` `getCode(String)` |

### 4.6 基线类封装 · `06-baseline/`（8 个分类，372 个条目）

SDK 用到的常量、枚举、实体、DTO、信息/参数/结果/值对象（字段定义、继承来源、取值）。

| 分类 | 条目 |
| --- | --- |
| [常量类](06-baseline/constants.md) | `OpenSdkCmsConstants` `OpenSdkCmsConstants.ServerTypeCode` `OpenSdkCmsConstants.ServerSyncConstants` `OpenSdkCmsConstants.ConnectionTestType` `OpenSdkCmsConstants.DbType` `OpenSdkCmsConstants.OracleConnectionType` `OpenSdkCmsConstants.RestartType` `OpenSdkCmsConstants.AESKey` `OpenSdkCmsConstants.RcsCollectStatus` `OpenSdkCmsConstants.SyncStatus` `OpenSdkCmsConstants.SyncMode` `OpenSdkCmsConstants.OperType` `OpenSdkCmsConstants.BeeperConstants` `OpenSdkCmsConstants.CarrierCrossBeamAngel` `OpenSdkCmsConstants.SiteFieldExtName` `OpenSdkCmsConstants.AmrFieldExtName` `OpenSdkCmsConstants.DefaultServerType` `OpenSdkCmsConstants.RouteInfoType` `OpenSdkCmsConstants.MapElementType` `OpenSdkCmsConstants.DictGlobalLimit` `OpenSdkCmsConstants.SysParam` `OpenSdkCmsConstants.LICENSE_SALE_ITEM` `OpenSdkCmsConstants.CTU_CTRL_AREA_MODE` `OpenSdkCmsConstants.CTU_CTRL_AREA_SUBTYPE` `OpenSdkCmsConstants.TASK_STATUS` `OpenSdkCmsConstants.AMR_DOCKING_DATA_TYPE` `OpenSdkCmsConstants.BIN_CHECK_STATUS` `OpenSdkCmsConstants.MAP_ARG_CODE` `OpenSdkCmsConstants.ManualMaintain` `OpenSdkCmsConstants.ALARM_CLASSIFICATION` `OpenSdkCmsConstants.MapArguments` `OpenSdkCmsConstants.STRATEGY_TYPE` `OpenSdkCmsConstants.NETWORK_ACCESS` `OpenSdkCmsConstants.ROUTE_LABLE` `OpenSdkCmsConstants.MQTT_TOPIC` `OpenSdkCmsConstants.SHUT_DOWN_MODE` `OpenSdkCmsConstants.ShutdownStrategyExecutionResult` `OpenSdkCmsConstants.SpiType` `OpenSdkTasBaseConstants` `OpenSdkTasBaseConstants.RCS_MSG_RCV_REQ_TYPE` `OpenSdkTasBaseConstants.THIRD_MSG_RCV_REQ_TYPE` `OpenSdkTasBaseConstants.RCS_MSG_SEND_RSP_TYPE` `OpenSdkTasBaseConstants.DATA_TYPE` `OpenSdkTasBaseConstants.BIND_TYPE` `OpenSdkTasBaseConstants.ScriptLangType` `OpenSdkTasBaseConstants.ActionType` `OpenSdkTasBaseConstants.CancelFromType` `OpenSdkTasBaseConstants.CtuDockTaskStage` `OpenSdkTasBaseConstants.ANALYSE` `OpenSdkTasBaseConstants.ExtraValues` `OpenSdkTasBaseConstants.ThirdEqpt` `OpenSdkTasBaseConstants.BusinessNotifyTopic` `OpenSdkTasBaseConstants.ProcessDefinitionType` `OpenSdkTasBaseContext` |
| [枚举类](06-baseline/enums.md) | `OpenSdkAmrCategoryEnum` `OpenSdkAreaCategoryEnum` `OpenSdkBinCategoryEnum` `OpenSdkCancelTypeEnum` `OpenSdkCarrierCategoryEnum` `OpenSdkCarrierExecuteStatusEnum` `OpenSdkContinueTriggerTypeEnum` `OpenSdkEqptTypeEnum` `OpenSdkErrorCodeTypeEnum` `OpenSdkGlobalTermEnum` `OpenSdkHeaderEnum` `OpenSdkLangTypeEnum` `OpenSdkMsgRcptStatusEnum` `OpenSdkPositionTypeEnum` `OpenSdkResourceRelationTypeEnum` `OpenSdkResourceTypeEnum` `OpenSdkRouteLabelEnum` `OpenSdkRouteTypeEnum` `OpenSdkSiteLockEnum` `OpenSdkSiteStoreTypeEnum` `OpenSdkSiteTypeEnum` `OpenSdkSlotBindEnum` `OpenSdkSlotCategoryEnum` `OpenSdkStackInOutLockEnum` `OpenSdkSubTaskStatusEnum` `OpenSdkTargetRouteEnum` `OpenSdkTargetRouteEnum.TargetRouteType` `OpenSdkTaskChainStatusEnum` `OpenSdkTasUnifyErrorCode` `OpenSdkTasUnifyErrorCode.GBT` `OpenSdkTasUnifyErrorCode.MODULE` `OpenSdkTrafficLightOperateEnum` `OpenSdkWhetherEnum` `OpenSdkZoneBanishEnum` `OpenSdkZoneBlockadeEnum` |
| [数据模型实体类](06-baseline/domain-models.md) | `OpenSdkAlarmLogMin` `OpenSdkAlarmType` `OpenSdkAmr` `OpenSdkAmrBusinessStatus` `OpenSdkAmrStatus` `OpenSdkAmrType` `OpenSdkArea` `OpenSdkBeeper` `OpenSdkBeeperItem` `OpenSdkBin` `OpenSdkBinRelation` `OpenSdkBinStatus` `OpenSdkBinType` `OpenSdkCarrier` `OpenSdkCarrierStatus` `OpenSdkCarrierType` `OpenSdkCarrierTypeInfo` `OpenSdkChannel` `OpenSdkChargeStrategy` `OpenSdkElcMap` `OpenSdkEqpInfo` `OpenSdkFieldExt` `OpenSdkFieldExtValue` `OpenSdkLabel` `OpenSdkLabelRelation` `OpenSdkLift` `OpenSdkLiftFloor` `OpenSdkLiftFloorStatus` `OpenSdkLiftWaitSite` `OpenSdkMsgRcv` `OpenSdkMsgRcvThird` `OpenSdkMsgSend` `OpenSdkMsgSendThird` `OpenSdkRack` `OpenSdkResourceApply` `OpenSdkResourceRelation` `OpenSdkResourceRelease` `OpenSdkRouteInfo` `OpenSdkServer` `OpenSdkSite` `OpenSdkSiteStatus` `OpenSdkSlamMap` `OpenSdkSlotLayer` `OpenSdkStack` `OpenSdkStackDetail` `OpenSdkStackLineStatus` `OpenSdkStackStatus` `OpenSdkSubTask` `OpenSdkTaskChain` |
| [数据传输对象](06-baseline/dto.md) | `OpenSdkBinStatusDO` `OpenSdkPageParameterDTO` `OpenSdkServerDto` |
| [信息对象](06-baseline/info.md) | `OpenSdkActuatorTask` `OpenSdkAmrModel` `OpenSdkAmrNo` `OpenSdkAmrScriptControlTask` `OpenSdkAngleInfo` `OpenSdkBaseAmrTask` `OpenSdkBaseAmrTask.Carrier` `OpenSdkBaseAmrTask.Task` `OpenSdkBaseAmrTask.Amr` `OpenSdkBaseAmrTask.Bin` `OpenSdkBaseCarrier` `OpenSdkBaseSlot` `OpenSdkCarrierByStrategyDto` `OpenSdkCarrierInfo` `OpenSdkCarrierInfoStructure` `OpenSdkCarrierInfoStructure.OpenSdkCarrierChain` `OpenSdkCarrierInfoStructure.OpenSdkCarrierCrossBeam` `OpenSdkCarrierModel` `OpenSdkCarrierNo` `OpenSdkCarrierNo.OpenSdkSlot` `OpenSdkCarrierNo.OpenSdkStack` `OpenSdkCarrierNo.OpenSdkArea` `OpenSdkChangeMapTask` `OpenSdkChargeTask` `OpenSdkDetectTask` `OpenSdkEqptNo` `OpenSdkEvacuationArea` `OpenSdkEvacuationArea.Data` `OpenSdkEvacuationArea.TargetAreaPos` `OpenSdkEvacuationArea.PosUpLeft` `OpenSdkEvacuationArea.PosDownRight` `OpenSdkEvacuationArea.Attribution` `OpenSdkExtra` `OpenSdkExtra.Bin` `OpenSdkLiftFloorNo` `OpenSdkLiftNo` `OpenSdkLineNo` `OpenSdkLineNo.Segment` `OpenSdkSegmentPoint` `OpenSdkMoveTask` `OpenSdkRouteInfoNo` `OpenSdkSlotBindCarrier` `OpenSdkSlotModel` `OpenSdkSlotNo` `OpenSdkSlotNo.Stack` `OpenSdkSlotNo.Carrier` `OpenSdkSlotNo.Eqpt` `OpenSdkTargetRoute` `OpenSdkTaskChainNo` `OpenSdkTaskReport` `OpenSdkTaskReport.Statistics` `OpenSdkTaskReport.SubTaskInfo` `OpenSdkTaskReport.Work` `OpenSdkTaskReport.ScriptReport` `OpenSdkTaskReport.Interrupt` `OpenSdkTaskReport.Cancel` `OpenSdkTaskReport.FinishInfo` `OpenSdkTaskReport.Carrier` `OpenSdkTaskReport.Task` `OpenSdkTaskReport.Amr` `OpenSdkTaskReport.Bin` `OpenSdkTaskReport.StartPos` `OpenSdkTaskReport.Slot` `OpenSdkTransportTask` `OpenSdkUpdateTask` `OpenSdkUpdateTask.Task` `OpenSdkUpdateTask.Carrier` `OpenSdkUpdateTask.Start` `OpenSdkUpdateTask.End` `OpenSdkUpdateTask.Slot` `OpenSdkUpdateTask.Work` `OpenSdkUpdateTask.TaskApplyReport` `OpenSdkUpdateTask.ApplyReport` `OpenSdkUpdateTask.DenseTask` `OpenSdkUpdateTask.Timestamp` `OpenSdkUpdateTask.CtuPickStation` `OpenSdkUpdateTaskResult` `OpenSdkUpdateTaskResult.Task` |
| [参数对象](06-baseline/param.md) | `OpenSdkAbstractParam` `OpenSdkAlarmLogMinParam` `OpenSdkAlarmTypeParam` `OpenSdkAmrBusinessStatusParam` `OpenSdkAmrParam` `OpenSdkAmrStatusParam` `OpenSdkAmrTypeParam` `OpenSdkAreaParam` `OpenSdkBanishParam` `OpenSdkBanishParam.Extra` `OpenSdkBaseParam` `OpenSdkBeeperItemParam` `OpenSdkBeeperParam` `OpenSdkBindBinParam` `OpenSdkBindMatParam` `OpenSdkBindSiteParam` `OpenSdkBinLockParam` `OpenSdkBinLockParam.StgBinInfo` `OpenSdkBinLockParamV3` `OpenSdkBinLockParamV3.StgBinInfo` `OpenSdkBinParam` `OpenSdkBinRelationParam` `OpenSdkBinStatusParam` `OpenSdkBinTypeParam` `OpenSdkBlockadeParam` `OpenSdkBlockadeParam.Extra` `OpenSdkBlockAreaParam` `OpenSdkCancelParam` `OpenSdkCancelParam.ReturnTaskCarrier` `OpenSdkCancelTaskParam` `OpenSdkCarrierBindParam` `OpenSdkCarrierLockParam` `OpenSdkCarrierParam` `OpenSdkCarrierQueryParam` `OpenSdkCarrierStatusParam` `OpenSdkCarrierTaskParam` `OpenSdkCarrierTypeInfoParam` `OpenSdkCarrierTypeParam` `OpenSdkCarrierUnBindParam` `OpenSdkChannelParam` `OpenSdkChargeStrategyParam` `OpenSdkClearRoadWayParam` `OpenSdkClearStackParam` `OpenSdkContinueParam` `OpenSdkContinueTaskParam` `OpenSdkCrossMapTaskParam` `OpenSdkElcMapParam` `OpenSdkEqpInfoParam` `OpenSdkEqptNotifyParam` `OpenSdkFieldExtParam` `OpenSdkFieldExtValueParam` `OpenSdkFindAmrParam` `OpenSdkFindLiftByStrategyParam` `OpenSdkGenTaskParam` `OpenSdkGroupParam` `OpenSdkGroupParam.Data` `OpenSdkHomingParam` `OpenSdkLabelParam` `OpenSdkLabelRelationParam` `OpenSdkLiftFloorParam` `OpenSdkLiftFloorStatusParam` `OpenSdkLiftParam` `OpenSdkLiftWaitSiteParam` `OpenSdkMatLabelBindParam` `OpenSdkMatLabelUnBindParam` `OpenSdkMsgRcvParam` `OpenSdkMsgRcvThirdParam` `OpenSdkMsgSendParam` `OpenSdkMsgSendThirdParam` `OpenSdkOperateRobotParamV3` `OpenSdkPauseParam` `OpenSdkPauseParam.Extra` `OpenSdkPositionCode` `OpenSdkPreTaskParam` `OpenSdkPreTaskParamV3` `OpenSdkPriorityParam` `OpenSdkQueryAgvStatusParamV3` `OpenSdkQueryPodBerthParamV3` `OpenSdkQueryTaskStatusParamV3` `OpenSdkRackParam` `OpenSdkResourceApplyParam` `OpenSdkResourceRelationParam` `OpenSdkResourceReleaseParam` `OpenSdkRobotQueryParam` `OpenSdkRouteInfoParam` `OpenSdkServerParam` `OpenSdkSiteLockParam` `OpenSdkSiteLockParamV3` `OpenSdkSiteParam` `OpenSdkSiteStatusParam` `OpenSdkSlamMapParam` `OpenSdkSlotBindParam` `OpenSdkSlotLayerParam` `OpenSdkStackDetailParam` `OpenSdkStackLineStatusParam` `OpenSdkStackParam` `OpenSdkStackStatusParam` `OpenSdkStationPlanParam` `OpenSdkStationPlanParam.Coordinate` `OpenSdkSubmitParam` `OpenSdkSubTaskParam` `OpenSdkSyncSiteParam` `OpenSdkTaskChainParam` `OpenSdkTaskPriority` `OpenSdkTaskPriorityParam` `OpenSdkTaskQueryParam` `OpenSdkTypeValue` |
| [结果对象](06-baseline/result.md) | `OpenSdkBanishResult` `OpenSdkBanishResult.Data` `OpenSdkBaseResult` `OpenSdkBlockadeResult` `OpenSdkBlockadeResult.Data` `OpenSdkCancelResult` `OpenSdkCancelResult.Data` `OpenSdkCarrierQueryResult` `OpenSdkCarrierQueryResult.ResultData` `OpenSdkContinueResult` `OpenSdkContinueResult.Data` `OpenSdkGroupResult` `OpenSdkGroupResult.Data` `OpenSdkHomingResult` `OpenSdkHomingResult.Data` `OpenSdkPauseResult` `OpenSdkPauseResult.Data` `OpenSdkPreTaskResult` `OpenSdkPreTaskResult.Data` `OpenSdkPriorityResult` `OpenSdkPriorityResult.Data` `OpenSdkResult` `OpenSdkResultV3` `OpenSdkRobotQueryResult` `OpenSdkRobotQueryResult.ResultData` `OpenSdkRobotQueryResult.RobotStatus` `OpenSdkRobotQueryResult.Warnings` `OpenSdkRobotResult` `OpenSdkRobotResult.StatusInfo` `OpenSdkRobotResult.Target` `OpenSdkRobotResult.Alarm` `OpenSdkRobotResult.LmrInfo` `OpenSdkRobotResult.FmrInfo` `OpenSdkRobotResult.CtuInfo` `OpenSdkRobotResult.ActuatorInfo` `OpenSdkRobotResult.CmrInfo` `OpenSdkRobotResult.BinList` `OpenSdkRobotResult.Bin` `OpenSdkRobotResult.LoadStatus` `OpenSdkSubmitResult` `OpenSdkSubmitResult.Data` `OpenSdkTaskQueryResult` `OpenSdkTaskQueryResult.ResultData` `OpenSdkTaskQueryResult.Waring` `OpenSdkWcsNotifyResult` |
| [值对象](06-baseline/vo.md) | `OpenSdkBasePageVO` |

### 4.7 原生对象 · `07-native/`（2 个分类，50 个条目）

未封装的原生 DTO 与 param 对象定义。

| 分类 | 条目 |
| --- | --- |
| [数据传输对象](07-native/dto.md) | `OpenSdkAmrBusinessStatusDTO` `OpenSdkBinDTO` `OpenSdkBinInfoDTO` `OpenSdkBinStatusDTO` `OpenSdkCarrierDTO` `OpenSdkCarrierInfoDTO` `OpenSdkCarrierStatusDTO` `OpenSdkCarrierTaskDTO` `OpenSdkCrossMapTaskDTO` `OpenSdkEqptInfoDTO` `OpenSdkEqptInfoDTO.ExtendParam` `OpenSdkEqptInfoDTO.Conveyor` `OpenSdkLiftFloorDTO` `OpenSdkLiftFloorInfoDTO` `OpenSdkLiftFloorStatusDTO` `OpenSdkMsgRcvDTO` `OpenSdkMsgRcvThirdDTO` `OpenSdkMsgSendDTO` `OpenSdkMsgSendThirdDTO` `OpenSdkResourceApplyDTO` `OpenSdkSiteDTO` `OpenSdkSiteStatusDTO` `OpenSdkSlotDTO` `OpenSdkSlotLayerDTO` `OpenSdkStackDetailDTO` `OpenSdkStackDTO` `OpenSdkStackInfoDTO` `OpenSdkStackLineInfoDTO` `OpenSdkStackLineStatusDTO` `OpenSdkStackStatusDTO` `OpenSdkSubTaskDTO` `OpenSdkTaskChainDTO` |
| [param](07-native/param.md) | `OpenSdkAmrMeddleModelParam` `OpenSdkBinModelParam` `OpenSdkCarrierModelParam` `OpenSdkCarrierTaskModelParam` `OpenSdkCrossMapTaskModelParam` `OpenSdkEqptInfoModelParam` `OpenSdkLiftFloorModelParam` `OpenSdkMsgRcvModelParam` `OpenSdkMsgRcvThirdModelParam` `OpenSdkMsgSendModelParam` `OpenSdkMsgSendThirdModelParam` `OpenSdkResourceApplyModelParam` `OpenSdkSlotLayerModelParam` `OpenSdkSlotModelParam` `OpenSdkStackLineModelParam` `OpenSdkStackModelParam` `OpenSdkSubTaskModelParam` `OpenSdkTaskChainModelParam` |

## 5. 常见任务速查

| 需求 | 入口 | 说明 / 关键条目 |
| --- | --- | --- |
| 提交 / 分组 / 取消 / 调整优先级 搬运任务（业务接口） | [OpenSdkRobotTaskGbtApi](01-business-api/OpenSdkRobotTaskGbtApi.md) | `group` `submit` `continueTaskExt` `cancel` `priority` `preTask` |
| 查询任务 / 机器人 / 载具状态（业务接口） | [OpenSdkQueryGbtApi](01-business-api/OpenSdkQueryGbtApi.md) | `queryTaskStatus` `queryRobotStatus` `queryCarrierStatus` |
| v3 查询 / 操作 / 同步 | [OpenSdkRobotTaskApiV3](01-business-api/OpenSdkRobotTaskApiV3.md) | `doQueryAgvStatus` `doQueryTaskStatus` `doOperateRobot` `doSyncSite` |
| 绑定 / 解绑 / 锁定载具（业务接口） | [OpenSdkCarrierGbtApi](01-business-api/OpenSdkCarrierGbtApi.md) | `bind` `unbind` `lock` |
| 物料绑定 / 解绑 | [OpenSdkMatLabelGbtApi](01-business-api/OpenSdkMatLabelGbtApi.md) | `bind` `unbind` |
| 储位绑定 / 锁定 / 清空 | [OpenSdkSlotGbtApi](01-business-api/OpenSdkSlotGbtApi.md) | `bind` `lock` `lockBin` `clearStack` |
| 区域控制：暂停 / 归巢 / 禁行 / 封锁 | [OpenSdkZoneGbtApi](01-business-api/OpenSdkZoneGbtApi.md) | `pause` `homing` `banish` `blockade` |
| 外设任务回调（SPI） | [OpenSdkWcsTaskSpi](01-business-api/OpenSdkWcsTaskSpi.md) | `notify` |
| 设备（AMR）信息：车型、业务状态、所在储位、锁定 | [AmrOpenSdk](02-sdk/AmrOpenSdk.md) | `getAmr` `getAmrModel` `findAmr` `getAmrBusinessStatus` `lockAmr` `queryRobotStatus` … |
| 设备控制：暂停 / 排除 / 恢复 | [AmrControlOpenSdk](02-sdk/AmrControlOpenSdk.md) | `pauseAmr` `excludeAmr` `removeAmr` `freeAmr` |
| 载具：查询、绑定站点/物料、启停、任务校验 | [CarrierOpenSdk](02-sdk/CarrierOpenSdk.md) | 49 个方法，如 `getCarrier` `bindCarrierToSite` `bindCarrierToMat` `enable` `disable` `findByParam` |
| 电梯：查询、释放 | [LiftOpenSdk](02-sdk/LiftOpenSdk.md) | `findByParam` `getLift` `getLiftFloor` `releaseLift` `releaseLine` `findLiftList` |
| 外设（SDK）：查询、交通灯 | [EqptOpenSdk](02-sdk/EqptOpenSdk.md) | `getEqpt` `findByParam` `trafficLightOperation` `releaseByEqptCode` |
| 站点 / 点位：站点信息、储位号转换、启停 | [SiteOpenSdk](02-sdk/SiteOpenSdk.md) | `getSite` `getBySiteCode` `getSlotNo` `releaseSite` `enable` `disable` `findByParam` |
| 仓位（SDK） | [BinOpenSdk](02-sdk/BinOpenSdk.md) | `findByParam` `getBinStatusByDataLabel` `updateDataLabelByBin` |
| 路径导航：下一段 / 上一段 | [RouterInfoOpenSdk](02-sdk/RouterInfoOpenSdk.md) | `findNextRoute` `findPreRoute` `findNextRouteNoError` `findPreRouteNoError` `getRouterByBin` `findByEnd` |
| 子任务：查询 / 取消 / 软取消 / 重执行 | [SubTaskOpenSdk](02-sdk/SubTaskOpenSdk.md) | `getSubTask` `cancelSubTask` `softCancelSubTask` `reExecSubTask` `getStatusBySubTaskCode` … |
| 任务链：查询 / 取消 | [TaskChainOpenSdk](02-sdk/TaskChainOpenSdk.md) | `getTaskChain` `findByParam` `cancel` `cancelTaskForce` … |
| 资源申请 | [ResourceApplyOpenSdk](02-sdk/ResourceApplyOpenSdk.md) | `findByParam` `getResourceByChainCode` `updateApplyValue` … |
| 消息：接收 / 发送 / 上报 | [MsgRcvOpenSdk](02-sdk/MsgRcvOpenSdk.md) · [MsgRcvThirdOpenSdk](02-sdk/MsgRcvThirdOpenSdk.md) · [MsgSendOpenSdk](02-sdk/MsgSendOpenSdk.md) · [MsgSendThirdOpenSdk](02-sdk/MsgSendThirdOpenSdk.md) · [MessageReportOpenSdk](02-sdk/MessageReportOpenSdk.md) | 前四个均 `findByParam`；上报 `MessageReportOpenSdk.report` |
| 跨系统调用（RCS / WCS 通信） | [OpenSdkRcsCommMgr](03-communication/OpenSdkRcsCommMgr.md) · [OpenSdkWcsCommMgr](03-communication/OpenSdkWcsCommMgr.md) | `invokeRcs` / `sendMsg` |
| 按表查询数据库（AMR、站点、载具、仓位、任务、消息……） | [04-database/ 49 个 Service](04-database/OpenSdkAmrService.md) | 49 个 `OpenSdk*Service`，以 `findByParam`（49 处）/ `get`（44 处）为主，另有少量 `findAll` 及专用查询；见「4.4 数据库查询」分区表 |
| 时间转换 / 格式化 | [OpenSdkDateUtil](05-utils/OpenSdkDateUtil.md) | `date2String` `toDate` `formatISODate` `currentDate2String` … |
| JSON / XML 转换 | [OpenSdkJsonUtil](05-utils/OpenSdkJsonUtil.md) | `toJson` `fromJson` `jsonToList` `toPojo` `xmlToJson` … |
| Redis 缓存 / 分布式锁 | [OpenSdkRedisCacheUtils](05-utils/OpenSdkRedisCacheUtils.md) · [OpenSdkRedisLockHelper](05-utils/OpenSdkRedisLockHelper.md) | `set` `get` `setEx` `setNX` `ttl` `del`；`tryLock` `releaseLock` |
| 系统参数读写 | [OpenSdkSysParamHelper](05-utils/OpenSdkSysParamHelper.md) | `getValue` `getIntValue` `getBooleanValue` `getParam` `modifyParam` `addParam` |
| 数据字典 | [OpenSdkDictHelper](05-utils/OpenSdkDictHelper.md) | `listByNode` `get` `listChildNodes` `listByParentNode` |
| HTTP 请求（加密） | [OpenSdkHttpUtil](05-utils/OpenSdkHttpUtil.md) | `postEncrypt` `responseEntity` |
| Excel 导出 / 写入 | [OpenSdkExcelUtils](05-utils/OpenSdkExcelUtils.md) | `exportExcel` `write` `getHeadList` |
| UUID（`X-lr-request-id` 生成） | [OpenSdkUuidUtil](05-utils/OpenSdkUuidUtil.md) | `generateUuid` `generateUuid32` `generateUuid64` `generateUuid128` |
| 多语言词条 / 语言上下文 | [OpenSdkLocaleContext](05-utils/OpenSdkLocaleContext.md) · [OpenSdkUnifyLocaleHelper](05-utils/OpenSdkUnifyLocaleHelper.md) | `getLangType`；`getText` |
| 服务注册 / 服务发现 | [OpenSdkUnifyApplicationHelper](05-utils/OpenSdkUnifyApplicationHelper.md) | `listServers` `getServerByName` `getServerById` `addApplication` … |
| 接口结果 code 转换 | [OpenSdkRobotTaskApiUtil](05-utils/OpenSdkRobotTaskApiUtil.md) | `getCode` |
| 参数对象 / 结果对象 / 实体 / 枚举 / 常量 的字段定义 | [参数对象](06-baseline/param.md) · [结果对象](06-baseline/result.md) · [数据模型实体类](06-baseline/domain-models.md) · [枚举类](06-baseline/enums.md) · [常量类](06-baseline/constants.md) · [信息对象](06-baseline/info.md) | 基线类封装分区，每个类含原始 `robot.glory...` 类名与字段表 |
| 未封装的原生 DTO / param 对象 | [原生对象 DTO](07-native/dto.md) · [原生对象 param](07-native/param.md) | 原生对象分区 |

## 6. 原站其他页面（未收录进本目录）

- 配置指南：<https://192.168.6.21/web/rcs/docs/guide/>（地图配置、站点类型、库区、避障/精度方案、SLAM 地图等）
- 任务编排：<https://192.168.6.21/web/rcs/docs/process/>（操作按钮介绍、流程列表、流程节点）
- 外部方法：<https://192.168.6.21/web/rcs/docs/externalMethods/>（外部方法简介、全局参数、业务流程节点）
- 其他语言版本：`/web/rcs/docs/en-US`、`/web/rcs/docs/zh-TW`
