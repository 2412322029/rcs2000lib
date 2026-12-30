---
title: "数据传输对象"
section: "原生对象"
type: category
source: "https://192.168.6.21/web/rcs/docs/sdk/#数据传输对象-1"
items: ["OpenSdkAmrBusinessStatusDTO", "OpenSdkBinDTO", "OpenSdkBinInfoDTO", "OpenSdkBinStatusDTO", "OpenSdkCarrierDTO", "OpenSdkCarrierInfoDTO", "OpenSdkCarrierStatusDTO", "OpenSdkCarrierTaskDTO", "OpenSdkCrossMapTaskDTO", "OpenSdkEqptInfoDTO", "OpenSdkEqptInfoDTO.ExtendParam", "OpenSdkEqptInfoDTO.Conveyor", "OpenSdkLiftFloorDTO", "OpenSdkLiftFloorInfoDTO", "OpenSdkLiftFloorStatusDTO", "OpenSdkMsgRcvDTO", "OpenSdkMsgRcvThirdDTO", "OpenSdkMsgSendDTO", "OpenSdkMsgSendThirdDTO", "OpenSdkResourceApplyDTO", "OpenSdkSiteDTO", "OpenSdkSiteStatusDTO", "OpenSdkSlotDTO", "OpenSdkSlotLayerDTO", "OpenSdkStackDetailDTO", "OpenSdkStackDTO", "OpenSdkStackInfoDTO", "OpenSdkStackLineInfoDTO", "OpenSdkStackLineStatusDTO", "OpenSdkStackStatusDTO", "OpenSdkSubTaskDTO", "OpenSdkTaskChainDTO"]
tags: ["数据传输对象"]
---

<a id="数据传输对象-1"></a>
# 数据传输对象

> 分区: 原生对象 · 条目: 32 · 原页锚点: `数据传输对象-1`

## 目录

| 条目 | 说明 |
| --- | --- |
| [`OpenSdkAmrBusinessStatusDTO`](#opensdkamrbusinessstatusdto) | 字段总数 13，继承来源 AmrBusinessStatus |
| [`OpenSdkBinDTO`](#opensdkbindto) | 字段总数 35，继承来源 Bin |
| [`OpenSdkBinInfoDTO`](#opensdkbininfodto) | 字段总数 3，自身字段 3 个 |
| [`OpenSdkBinStatusDTO`](#opensdkbinstatusdto) | 字段总数 23，继承来源 SlotStatus , BinStatus |
| [`OpenSdkCarrierDTO`](#opensdkcarrierdto) | 字段总数 13，继承来源 Carrier |
| [`OpenSdkCarrierInfoDTO`](#opensdkcarrierinfodto) | 字段总数 3，自身字段 3 个 |
| [`OpenSdkCarrierStatusDTO`](#opensdkcarrierstatusdto) | 字段总数 24，继承来源 CarrierStatus |
| [`OpenSdkCarrierTaskDTO`](#opensdkcarriertaskdto) | 字段总数 15，继承来源 CarrierTask |
| [`OpenSdkCrossMapTaskDTO`](#opensdkcrossmaptaskdto) | 字段总数 18，继承来源 CrossMapTask |
| [`OpenSdkEqptInfoDTO`](#opensdkeqptinfodto) | 字段总数 18，自身字段 1 个，继承来源 EqpInfo |
| [↳ `OpenSdkEqptInfoDTO.ExtendParam`](#opensdkeqptinfodto-extendparam) | 字段28个: pre, tail, startX, startY, endX, endY, layer, column … |
| [↳ `OpenSdkEqptInfoDTO.Conveyor`](#opensdkeqptinfodto-conveyor) | 字段2个: inLine, outLine |
| [`OpenSdkLiftFloorDTO`](#opensdkliftfloordto) | 字段总数 20，自身字段 1 个，继承来源 LiftFloor |
| [`OpenSdkLiftFloorInfoDTO`](#opensdkliftfloorinfodto) | 字段总数 4，自身字段 4 个 |
| [`OpenSdkLiftFloorStatusDTO`](#opensdkliftfloorstatusdto) | 字段总数 11，继承来源 LiftFloorStatus |
| [`OpenSdkMsgRcvDTO`](#opensdkmsgrcvdto) | 字段总数 25，继承来源 MsgRcv |
| [`OpenSdkMsgRcvThirdDTO`](#opensdkmsgrcvthirddto) | 字段总数 16，继承来源 MsgRcvThird |
| [`OpenSdkMsgSendDTO`](#opensdkmsgsenddto) | 字段总数 18，继承来源 MsgSend |
| [`OpenSdkMsgSendThirdDTO`](#opensdkmsgsendthirddto) | 字段总数 23，继承来源 MsgSendThird |
| [`OpenSdkResourceApplyDTO`](#opensdkresourceapplydto) | 字段总数 18，继承来源 ResourceApply |
| [`OpenSdkSiteDTO`](#opensdksitedto) | 字段总数 30，继承来源 Site |
| [`OpenSdkSiteStatusDTO`](#opensdksitestatusdto) | 字段总数 21，继承来源 SlotStatus , SiteStatus |
| [`OpenSdkSlotDTO`](#opensdkslotdto) | 字段总数 3，自身字段 3 个 |
| [`OpenSdkSlotLayerDTO`](#opensdkslotlayerdto) | 字段总数 24，继承来源 SlotLayer |
| [`OpenSdkStackDetailDTO`](#opensdkstackdetaildto) | 字段总数 10，继承来源 StackDetail |
| [`OpenSdkStackDTO`](#opensdkstackdto) | 字段总数 15，继承来源 Stack |
| [`OpenSdkStackInfoDTO`](#opensdkstackinfodto) | 字段总数 3，自身字段 3 个 |
| [`OpenSdkStackLineInfoDTO`](#opensdkstacklineinfodto) | 字段总数 4，自身字段 4 个 |
| [`OpenSdkStackLineStatusDTO`](#opensdkstacklinestatusdto) | 字段总数 7，继承来源 StackLineStatus |
| [`OpenSdkStackStatusDTO`](#opensdkstackstatusdto) | 字段总数 10，继承来源 StackStatus |
| [`OpenSdkSubTaskDTO`](#opensdksubtaskdto) | 字段总数 83，继承来源 SubTask |
| [`OpenSdkTaskChainDTO`](#opensdktaskchaindto) | 字段总数 40，继承来源 TaskChain |

<a id="opensdkamrbusinessstatusdto"></a>
<a id="model-dto-opensdkamrbusinessstatusdto"></a>
## OpenSdkAmrBusinessStatusDTO

| 项目 | 内容 |
| --- | --- |
| 字段总数 | 13 |
| 继承来源 | `AmrBusinessStatus` |

| # | 字段名 | 类型 | 说明 |
| --- | --- | --- | --- |
| 1 | `amrCode` | String | 车号，一个车可能会有多条记录，如CTU，后续RCS才支持多个锁，先按一把锁实现 |
| 2 | `amrTypeCode` | String | AMR类型编号 |
| 3 | `currentMapCode` | String | 小车当前所在地图,，暂时还是先用amr里面的所在地图，该字段只记录未使用 |
| 4 | `executeStatus` | String | 执行状态，空闲、锁定中,后续看情况增加取货中、送货中等状态 |
| 5 | `lockSource` | String | 锁定源，任务单 |
| 6 | `subLockSource` | String | 子锁定源，子任务单 |
| 7 | `slotCategory` | String | 存储对象种类 |
| 8 | `slotCode` | String | 存储对象编号 |
| 9 | `dataLabel` | String | 自定义数据标签 |
| 10 | `createTime` | OffsetDateTime | 自定义数据标签 |
| 11 | `updateTime` | OffsetDateTime | 自定义数据标签 |
| 12 | `createUser` | String | 自定义数据标签 |
| 13 | `updateUser` | String | 自定义数据标签 |

<a id="opensdkbindto"></a>
<a id="model-dto-opensdkbindto"></a>
## OpenSdkBinDTO

| 项目 | 内容 |
| --- | --- |
| 字段总数 | 35 |
| 继承来源 | `Bin` |

| # | 字段名 | 类型 | 说明 |
| --- | --- | --- | --- |
| 1 | `binCode` | String | 仓位编号 |
| 2 | `binName` | String | 别名(客仓编号) |
| 3 | `enableFlag` | Integer | 1是可用， 0为不可用（用户） |
| 4 | `enableFlagText` | String | 是否可用名称 |
| 5 | `binCategory` | String | 所属类型 |
| 6 | `binTypeCode` | String | 仓位类型编号 |
| 7 | `cooX` | Float | X坐标 |
| 8 | `cooY` | Float | Y坐标 |
| 9 | `cooZ` | Float | Z坐标 |
| 10 | `rowCount` | Integer | 行 |
| 11 | `colCount` | Integer | 列数 |
| 12 | `level` | Integer | 层数\内层-2还是外层-1 |
| 13 | `singleFlag` | String | 是否单层 |
| 14 | `maxCapacity` | Integer | 最大容量 |
| 15 | `loadHeightOffset` | Integer | 满叉基准高度 |
| 16 | `sendSeqMax` | Integer | 下发任务数 |
| 17 | `storageType` | String | 载具类型 |
| 18 | `storageCode` | String | 载具编号 |
| 19 | `orgCode` | String | 组织编号 |
| 20 | `mapCode` | String | 地图编号 |
| 21 | `channelCode` | String | 通道编号 |
| 22 | `blkReaCode` | String | 冻结原因 |
| 23 | `dockingFlag` | Integer | 是否可用于(接驳,CTU,叉车业务场景)搬运对象 |
| 24 | `checkStatus` | String | 检测状态\* |
| 25 | `exceptionCause` | String | 异常原因\* |
| 26 | `exceptionPutNum` | Integer | 异常存放次数\* |
| 27 | `mrtaSelect` | Integer | 算法挑选\* |
| 28 | `flexible` | String | 是否弹性存储\* |
| 29 | `flexibleCol` | String | 弹性存储的列\* |
| 30 | `rootBinCode` | String | 弹性存储跟节点\* |
| 31 | `machineDataCode` | String | 机台数据编号\* |
| 32 | `createUser` | String | 创建人 |
| 33 | `createTime` | OffsetDateTime | 创建时间 |
| 34 | `updateUser` | String | 更新人 |
| 35 | `updateTime` | OffsetDateTime | 更新时间 |

<a id="opensdkbininfodto"></a>
<a id="model-dto-opensdkbininfodto"></a>
## OpenSdkBinInfoDTO

| 项目 | 内容 |
| --- | --- |
| 字段总数 | 3 |
| 自身字段 | 3 个 |

| # | 字段名 | 类型 | 说明 |
| --- | --- | --- | --- |
| 1 | `binCode` | String |  |
| 2 | `bin` | [OpenSdkBinDTO](#model-dto-opensdkbindto) |  |
| 3 | `binStatus` | [OpenSdkBinStatusDTO](#model-dto-opensdkbinstatusdto) |  |

<a id="opensdkbinstatusdto"></a>
<a id="model-dto-opensdkbinstatusdto"></a>
## OpenSdkBinStatusDTO

| 项目 | 内容 |
| --- | --- |
| 字段总数 | 23 |
| 继承来源 | `SlotStatus`, `BinStatus` |

| # | 字段名 | 类型 | 说明 |
| --- | --- | --- | --- |
| 1 | `carrierCode` | String | 搬运对象编号 |
| 2 | `carrierDir` | String | 当前记录的货架方向 |
| 3 | `carrierType` | String | 搬运对象类型 载具搬运对象 OR 普通搬运对象 |
| 4 | `carrierCategory` | String | 搬运对象子类型 货架、料箱、托盘、车、包裹等 |
| 5 | `temporaryCarrier` | Integer | 是否临时搬运对象 |
| 6 | `dataLabel` | String | 自定义数据标签 |
| 7 | `inCapacity` | Integer | 可入库容量 |
| 8 | `outCapacity` | Integer | 可出库容量 |
| 9 | `lockedOutCapacity` | Integer | 出库锁定容量 |
| 10 | `lockedInCapacity` | Integer | 入库锁定容量 |
| 11 | `indLock` | Integer | 锁定标记(0未锁定) -- 对于排队任务无效 |
| 12 | `lockSource` | String | 锁定源, 任务生成时锁定, 使用任务单号 |
| 13 | `subLockSource` | String | 锁定的子任务编呈 |
| 14 | `areaCode` | String | 区域编号 |
| 15 | `groupLabel` | String | 组标签 |
| 16 | `createTime` | OffsetDateTime | 创建日期 |
| 17 | `updateTime` | OffsetDateTime | 更新日期 |
| 18 | `createUser` | String |  |
| 19 | `updateUser` | String |  |
| 20 | `binCode` | String | 仓位CODE |
| 21 | `binCategory` | String | 仓位种类 |
| 22 | `storageCode` | String | 载具编号 |
| 23 | `mapCode` | String | 地图编号 |

<a id="opensdkcarrierdto"></a>
<a id="model-dto-opensdkcarrierdto"></a>
## OpenSdkCarrierDTO

| 项目 | 内容 |
| --- | --- |
| 字段总数 | 13 |
| 继承来源 | `Carrier` |

| # | 字段名 | 类型 | 说明 |
| --- | --- | --- | --- |
| 1 | `carrierCode` | String | 载具编号 |
| 2 | `carrierTypeCode` | String | 载具类型编号 |
| 3 | `carrierCategory` | String | 载具种类 |
| 4 | `carrierName` | String | 载具名称 |
| 5 | `enableFlag` | Integer | 是否可用 1是可用， 0为不可用（用户） |
| 6 | `orgCode` | String | 组织编号 |
| 7 | `mapCode` | String | 初始所属地图 |
| 8 | `initAreaCode` | String | 初始所属区域 |
| 9 | `dockingFlag` | Integer | 是否可接驳 |
| 10 | `createUser` | String | 创建人 |
| 11 | `createTime` | OffsetDateTime | 创建时间 |
| 12 | `updateUser` | String | 更新人 |
| 13 | `updateTime` | OffsetDateTime | 更新时间 |

<a id="opensdkcarrierinfodto"></a>
<a id="model-dto-opensdkcarrierinfodto"></a>
## OpenSdkCarrierInfoDTO

| 项目 | 内容 |
| --- | --- |
| 字段总数 | 3 |
| 自身字段 | 3 个 |

| # | 字段名 | 类型 | 说明 |
| --- | --- | --- | --- |
| 1 | `carrierCode` | String |  |
| 2 | `carrier` | [OpenSdkCarrierDTO](#model-dto-opensdkcarrierdto) |  |
| 3 | `carrierStatus` | [OpenSdkCarrierStatusDTO](#model-dto-opensdkcarrierstatusdto) |  |

<a id="opensdkcarrierstatusdto"></a>
<a id="model-dto-opensdkcarrierstatusdto"></a>
## OpenSdkCarrierStatusDTO

| 项目 | 内容 |
| --- | --- |
| 字段总数 | 24 |
| 继承来源 | `CarrierStatus` |

| # | 字段名 | 类型 | 说明 |
| --- | --- | --- | --- |
| 1 | `carrierCode` | String | 载具编号 |
| 2 | `carrierTypeCode` | String | 载具类型编号 |
| 3 | `lockSource` | String | 货架锁定源 |
| 4 | `subLockSource` | String | 子任务锁定源 |
| 5 | `rcsLockSource` | String | 会将载具状态的锁定源和子锁定源清掉,但rcs锁定源不清,再次下发入库任务时还是优先拿rcsLockSource,这样解锁单号才对的上,正常解锁 |
| 6 | `executeStatus` | String | 执行状态：空闲\|已分配任务\|已举升\|在途\|占用状态 |
| 7 | `efStatus` | Integer | 空满状态 |
| 8 | `interrupt` | Integer | 能否打断 |
| 9 | `liftStatus` | Integer | 是否被举升状态(AGV上)， 1:是， 0：否 |
| 10 | `preSlotCode` | String | 上一个存储单元编号 |
| 11 | `preSlotCategory` | String | 上一个存储单元类型 |
| 12 | `slotCode` | String | 当前存储单元编号 |
| 13 | `slotCategory` | String | 存储单元类型 BIN or SITE |
| 14 | `temporaryCarrier` | Integer | 是否临时载具 |
| 15 | `offsetX` | String | X轴偏移 |
| 16 | `offsetY` | String | Y轴偏移 |
| 17 | `offsetT` | String | 偏移角度 |
| 18 | `dataLabel` | String | 自定义数据标签 |
| 19 | `outTimes` | Integer | 料箱出库次数 |
| 20 | `shareType` | String | 拼单类型，CTU使用，举起载具记录在载具上，放下就清空 |
| 21 | `createTime` | OffsetDateTime | 偏移角度 |
| 22 | `updateTime` | OffsetDateTime |  |
| 23 | `createUser` | String |  |
| 24 | `updateUser` | String |  |

<a id="opensdkcarriertaskdto"></a>
<a id="model-dto-opensdkcarriertaskdto"></a>
## OpenSdkCarrierTaskDTO

| 项目 | 内容 |
| --- | --- |
| 字段总数 | 15 |
| 继承来源 | `CarrierTask` |

| # | 字段名 | 类型 | 说明 |
| --- | --- | --- | --- |
| 1 | `carrierTaskCode` | String | 载具任务编号，UUID |
| 2 | `carrierCode` | String | 搬运的搬运对象，可以是载具，也可以是货物(CAR\包裹) |
| 3 | `carrierType` | String | 搬运对象具体类型 |
| 4 | `carrierCategory` | String | 如果是载具, 子类型为(货架、托盘、料箱)，如果为普通，子类型为(CAR，包裹) |
| 5 | `carrierEndDir` | String | 搬运对象终点搬运方向 |
| 6 | `taskChainCode` | String | 任务链编号, 对应流程实例编号 |
| 7 | `taskChainType` | String | 任务链类型，对应流程定义编号 |
| 8 | `businessKey` | String | 业务编号，对应流程实例的业务键，与流程实例编号一一对应 |
| 9 | `endMapCode` | String | 终点地图编号 |
| 10 | `endSlotCode` | String | 终点站点编号 |
| 11 | `endSlotCategory` | String | 终点槽种类(slot or bin) |
| 12 | `createTime` | OffsetDateTime |  |
| 13 | `updateTime` | OffsetDateTime |  |
| 14 | `createUser` | String |  |
| 15 | `updateUser` | String |  |

<a id="opensdkcrossmaptaskdto"></a>
<a id="model-dto-opensdkcrossmaptaskdto"></a>
## OpenSdkCrossMapTaskDTO

| 项目 | 内容 |
| --- | --- |
| 字段总数 | 18 |
| 继承来源 | `CrossMapTask` |

| # | 字段名 | 类型 | 说明 |
| --- | --- | --- | --- |
| 1 | `crossMapTaskCode` | String | 跨地图任务编号 |
| 2 | `mapLinkType` | String | 跨地图类型 |
| 3 | `mapLinkCode` | String | 跨地图编号 |
| 4 | `carrierCode` | String | 载具编号 |
| 5 | `startFloor` | Integer | 起始楼层(门) |
| 6 | `endFloor` | Integer | 目标楼层(门) |
| 7 | `startMapCode` | String | 起始地图编号 |
| 8 | `endMapCode` | String | 目标地图编号 |
| 9 | `startWaitSiteCode` | String | 起始等待点 |
| 10 | `endWaitSiteCode` | String | 目标等待点 |
| 11 | `taskStatus` | String | 任务状态 |
| 12 | `taskChainCode` | String | 任务链编号, 对应流程实例编号 |
| 13 | `taskChainType` | String | 任务链类型，对应流程定义编号 |
| 14 | `businessKey` | String | 业务编号，对应流程实例的业务键，与流程实例编号一一对应 |
| 15 | `createTime` | OffsetDateTime |  |
| 16 | `updateTime` | OffsetDateTime |  |
| 17 | `createUser` | String |  |
| 18 | `updateUser` | String |  |

<a id="opensdkeqptinfodto"></a>
<a id="model-dto-opensdkeqptinfodto"></a>
## OpenSdkEqptInfoDTO

| 项目 | 内容 |
| --- | --- |
| 字段总数 | 18 |
| 自身字段 | 1 个 |
| 继承来源 | `EqpInfo` |

| # | 字段名 | 类型 | 说明 |
| --- | --- | --- | --- |
| 1 | `extendParamJson` | [ExtendParam](#opensdkeqptinfodto-extendparam) | 解析 extendParam |
| 2 | `eqpCode` | String | 外设编号 |
| 3 | `eqpName` | String | 外设名称 |
| 4 | `eqpType` | String | 外设类型(详见EqpTypeEnum) |
| 5 | `orgCode` | String | 组织编号 |
| 6 | `mapCode` | String | 地图编号 |
| 7 | `enableFlag` | String | 是否启用 |
| 8 | `acquireStatus` | Integer | 外设wcs采集状态(1正常 0异常) |
| 9 | `ip` | String | IP |
| 10 | `port` | String | 端口 |
| 11 | `wcsCode` | String | WCS编号 |
| 12 | `siteCode` | String | 接驳位置 |
| 13 | `protocol` | String | 通信方式，占时只有缓存架pod会设置，io和控制器两种 |
| 14 | `extendParam` | String | 扩展参数 |
| 15 | `createUser` | String | 创建人 |
| 16 | `createTime` | OffsetDateTime | 创建时间 |
| 17 | `updateUser` | String | 更新人 |
| 18 | `updateTime` | OffsetDateTime | 更新时间 |

<a id="opensdkeqptinfodto-extendparam"></a>
### OpenSdkEqptInfoDTO.ExtendParam

| # | 字段名 | 类型 | 说明 |
| --- | --- | --- | --- |
| 1 | `pre` | AreaCoord | 前门 |
| 2 | `tail` | AreaCoord | 后门 |
| 3 | `startX` | String | 地图区域左下X坐标 |
| 4 | `startY` | String | 地图区域左下Y坐标 |
| 5 | `endX` | String | 地图区域右上X坐标 |
| 6 | `endY` | String | 地图区域右上Y坐标 |
| 7 | `layer` | String | 层数 |
| 8 | `column` | String | 列数 |
| 9 | `cameraIndex` | String | 相机编号 |
| 10 | `cooX` | String | 点X坐标 |
| 11 | `cooY` | String | 点Y坐标 |
| 12 | `pinRed` | String | 红灯引脚 |
| 13 | `pinYellow` | String | 黄灯引脚 |
| 14 | `startTime` | String | 控制开始时间 |
| 15 | `endTime` | String | 控制结束时间 |
| 16 | `mapCode` | String | 地图编号 |
| 17 | `equipment` | String | 设备名 |
| 18 | `loaderType` | String | 工作站类型 |
| 19 | `applyDistance` | String | 申请开门距离\* |
| 20 | `workMode` | String | 工作模式 |
| 21 | `capacity` | Integer | 容量 |
| 22 | `showerWaitTime` | Integer | 风淋门等待拼车时间 单位 s\* |
| 23 | `lines` | List&lt;[Conveyor](#opensdkeqptinfodto-conveyor)&gt; | 出入输送线 |
| 24 | `protocol` | String | 缓存架通信方式，io(IO) pod(控制器)\* |
| 25 | `controlLight` | String | 是否tas控制缓存架三色灯亮灯，只有io通信才使用 1 是 其它否\* |
| 26 | `applyMode` | String | 自动门申请开门的申请类型\* |
| 27 | `slotCategory` | String | 输送线关联储位类型\* |
| 28 | `slotCode` | String | 输送线关联储位编号\* |

<a id="opensdkeqptinfodto-conveyor"></a>
### OpenSdkEqptInfoDTO.Conveyor

| # | 字段名 | 类型 | 说明 |
| --- | --- | --- | --- |
| 1 | `inLine` | String | 入库输送线 |
| 2 | `outLine` | String | 出库输送线 |

<a id="opensdkliftfloordto"></a>
<a id="model-dto-opensdkliftfloordto"></a>
## OpenSdkLiftFloorDTO

| 项目 | 内容 |
| --- | --- |
| 字段总数 | 20 |
| 自身字段 | 1 个 |
| 继承来源 | `LiftFloor` |

| # | 字段名 | 类型 | 说明 |
| --- | --- | --- | --- |
| 1 | `layoutJsonList` | List&lt;BaseLift.LiftFloor.LayoutJson&gt; |  |
| 2 | `id` | Integer | ID |
| 3 | `liftCode` | String | 电梯编号 |
| 4 | `floor` | Integer | 楼层 |
| 5 | `orgCode` | String | 组织编号 |
| 6 | `mapCode` | String | 地图编号 |
| 7 | `connectionSiteCount` | Integer | 接驳点数量 |
| 8 | `enableFlag` | Integer | 电梯启用状态(1:可用,0:禁用) |
| 9 | `layoutJson` | String | 布局JSON(包括布局/站点编号/安全检测点) |
| 10 | `checkAreaJson` | String | 平层检测区域JSOn(前侧区域/内部区域/后侧区域) |
| 11 | `maxTaskInNum` | Integer | 入电梯任务数阈值 |
| 12 | `maxTaskOutNum` | Integer | 出电梯任务数阈值 |
| 13 | `openDirection` | String | 开门方向 1-前门 2-后门 |
| 14 | `doorTypeOptions` | String | 电梯门类型 1-单开门 2-双开门 |
| 15 | `semiManual` | String | 半人工楼层 1-是 0-否 |
| 16 | `linkedAreaCode` | String | 关联缓存区 |
| 17 | `createUser` | String | 关联缓存区 创建人 |
| 18 | `createTime` | OffsetDateTime | 关联缓存区 创建时间 |
| 19 | `updateUser` | String | 关联缓存区 更新人 |
| 20 | `updateTime` | OffsetDateTime | 关联缓存区 更新时间 |

<a id="opensdkliftfloorinfodto"></a>
<a id="model-dto-opensdkliftfloorinfodto"></a>
## OpenSdkLiftFloorInfoDTO

| 项目 | 内容 |
| --- | --- |
| 字段总数 | 4 |
| 自身字段 | 4 个 |

| # | 字段名 | 类型 | 说明 |
| --- | --- | --- | --- |
| 1 | `liftCode` | String |  |
| 2 | `floor` | Integer |  |
| 3 | `liftFloor` | [OpenSdkLiftFloorDTO](#model-dto-opensdkliftfloordto) |  |
| 4 | `liftFloorStatus` | [OpenSdkLiftFloorStatusDTO](#model-dto-opensdkliftfloorstatusdto) |  |

<a id="opensdkliftfloorstatusdto"></a>
<a id="model-dto-opensdkliftfloorstatusdto"></a>
## OpenSdkLiftFloorStatusDTO

| 项目 | 内容 |
| --- | --- |
| 字段总数 | 11 |
| 继承来源 | `LiftFloorStatus` |

| # | 字段名 | 类型 | 说明 |
| --- | --- | --- | --- |
| 1 | `id` | Integer | ID |
| 2 | `liftCode` | String | 电梯编号 |
| 3 | `floor` | Integer | 楼层 |
| 4 | `currentTaskInNum` | Integer | 当前入电梯任务数阈值 |
| 5 | `currentTaskOutNum` | Integer | 当前出电梯任务数阈值 |
| 6 | `openDirection` | String | 开门方向 0-前门 1-后门 |
| 7 | `semiManual` | String | 半人工楼层 1-是 0-否 |
| 8 | `createTime` | OffsetDateTime | 创建日期 |
| 9 | `updateTime` | OffsetDateTime | 更新日期 |
| 10 | `createUser` | String | 半人工楼层 1-是 0-否 |
| 11 | `updateUser` | String | 半人工楼层 1-是 0-否 |

<a id="opensdkmsgrcvdto"></a>
<a id="model-dto-opensdkmsgrcvdto"></a>
## OpenSdkMsgRcvDTO

| 项目 | 内容 |
| --- | --- |
| 字段总数 | 25 |
| 继承来源 | `MsgRcv` |

| # | 字段名 | 类型 | 说明 |
| --- | --- | --- | --- |
| 1 | `reqCode` | String | 请求编号 |
| 2 | `msgType` | String | 消息类型(对应RCS消息体的msgType) |
| 3 | `reqType` | String | 请求类型 (对应消息体上报类型或操作类型) 及事件转化，如任务结束转化为取消、打断、完成、取货完成、放货完成。 |
| 4 | `reqMsg` | String | 请求消息体 |
| 5 | `rcptStatus` | String | 处理状态(9:已处理, 1:未处理, 2: 异常消息) |
| 6 | `msgFrom` | String | 从哪个RCS或调用方过来, 存IP |
| 7 | `subTaskCode` | String | 任务ID号 |
| 8 | `preSubTaskCode` | String | 前置任务 |
| 9 | `preSubTaskType` | String | 前置任务类型(打断或切换) PreSubTaskTypeEnum |
| 10 | `tryTime` | Integer | 尝试次数 |
| 11 | `dataLabel` | String | 备用字段 |
| 12 | `handleServer` | String | 处理服务（记录哪台服务器处理该消息） |
| 13 | `carrierCode` | String | 货架编号 |
| 14 | `endSlotCode` | String | 任务终点用于消息编排能否执行判断 |
| 15 | `slotCategory` | String |  |
| 16 | `errorMsg` | String | 异常信息 |
| 17 | `preErrorReqCode` | String | 消息不能处理的前一个消息的请求编号 |
| 18 | `resourceType` | String | 资源类型 |
| 19 | `resourceCode` | String | 资源编号 |
| 20 | `taskTime` | OffsetDateTime | rcs任务时间 |
| 21 | `retMsg` | String | 返回消息 |
| 22 | `createTime` | OffsetDateTime | 创建时间 |
| 23 | `updateTime` | OffsetDateTime | 完成时间 |
| 24 | `createUser` | String |  |
| 25 | `updateUser` | String |  |

<a id="opensdkmsgrcvthirddto"></a>
<a id="model-dto-opensdkmsgrcvthirddto"></a>
## OpenSdkMsgRcvThirdDTO

| 项目 | 内容 |
| --- | --- |
| 字段总数 | 16 |
| 继承来源 | `MsgRcvThird` |

| # | 字段名 | 类型 | 说明 |
| --- | --- | --- | --- |
| 1 | `reqCode` | String | 请求编号 |
| 2 | `reqType` | String | 请求类型 |
| 3 | `reqMsg` | String | 请求消息体 |
| 4 | `rcptStatus` | String | 处理状态(9:已处理, 1:未处理, 2: 异常消息) |
| 5 | `fromType` | String | 来源类型 |
| 6 | `msgFrom` | String | 从哪个RCS或调用方过来, 存IP |
| 7 | `taskCode` | String | 任务ID号 |
| 8 | `subTaskCode` | String | 子任务编号 |
| 9 | `handleServer` | String | 处理服务（记录哪台服务器处理该消息） |
| 10 | `retMsg` | String | 返回消息 |
| 11 | `resourceType` | String | 资源类型 |
| 12 | `resourceCode` | String | 资源编号 |
| 13 | `createTime` | OffsetDateTime | 创建时间 |
| 14 | `updateTime` | OffsetDateTime | 完成时间 |
| 15 | `createUser` | String | 资源编号 |
| 16 | `updateUser` | String | 资源编号 |

<a id="opensdkmsgsenddto"></a>
<a id="model-dto-opensdkmsgsenddto"></a>
## OpenSdkMsgSendDTO

| 项目 | 内容 |
| --- | --- |
| 字段总数 | 18 |
| 继承来源 | `MsgSend` |

| # | 字段名 | 类型 | 说明 |
| --- | --- | --- | --- |
| 1 | `reqCode` | String | 请求编号 |
| 2 | `reqType` | String | 请求类型, 如移动货架\移动机器人等 |
| 3 | `sendMsg` | String | 发送第三方平台的消息 |
| 4 | `sendStatus` | String | 发送状态(1已创建, 3正在发送, 9已完成, 0:发送异常) |
| 5 | `retMsg` | String | 返回的消息体 |
| 6 | `rcptStatus` | String | 处理状态(9:已处理, 1:未处理, 2: 异常消息) |
| 7 | `msgType` | String | 消息类型 |
| 8 | `msgFrom` | String | 从哪个RCS或调用方过来, 存IP |
| 9 | `subTaskCode` | String | 任务ID号 |
| 10 | `dataLabel` | String | 自定义数据标签 |
| 11 | `methodName` | String | 第三方的方法名 |
| 12 | `url` | String | 调用的完整URL |
| 13 | `resourceType` | String | 资源类型 |
| 14 | `resourceCode` | String | 资源编号 |
| 15 | `createTime` | OffsetDateTime | 创建时间 |
| 16 | `updateTime` | OffsetDateTime | 完成时间 |
| 17 | `createUser` | String | 资源编号 |
| 18 | `updateUser` | String | 资源编号 |

<a id="opensdkmsgsendthirddto"></a>
<a id="model-dto-opensdkmsgsendthirddto"></a>
## OpenSdkMsgSendThirdDTO

| 项目 | 内容 |
| --- | --- |
| 字段总数 | 23 |
| 继承来源 | `MsgSendThird` |

| # | 字段名 | 类型 | 说明 |
| --- | --- | --- | --- |
| 1 | `reqCode` | String | 请求编号 |
| 2 | `reqType` | String | 请求类型, BusinessNotifyEnum枚举 |
| 3 | `toType` | String | 消息类型(业务系统, WCS服务) |
| 4 | `thirdInvokeType` | String | 调用第三方方式，webservice、rpc |
| 5 | `sendStatus` | String | 发送状态(1已创建, 3正在发送, 9已完成, 0:发送异常，5:已取消) |
| 6 | `rcptStatus` | String | 处理状态(9:已处理, 1:未处理, 2: 异常消息) |
| 7 | `repeatSend` | Integer | 发送失败是否重发标识 |
| 8 | `sendMsg` | String | 发送第三方平台的消息 |
| 9 | `retMsg` | String | 返回的消息体 |
| 10 | `msgTo` | String | 消息发送到哪里？ IP,appCode//域名 |
| 11 | `taskCode` | String | 任务编号 |
| 12 | `subTaskCode` | String | 子任务ID号 |
| 13 | `methodName` | String | 第三方的方法名 |
| 14 | `url` | String | 调用的完整URL,每次通知时从appCode和relativePath里更新 |
| 15 | `relativePath` | String | 通知第三方相对路径 |
| 16 | `isCancelMsg` | Integer | 是否取消消息，取消消息任务取消后继续发送 |
| 17 | `resourceType` | String | 资源类型 |
| 18 | `resourceCode` | String | 资源编号 |
| 19 | `tryTime` | Integer | 尝试次数 |
| 20 | `createTime` | OffsetDateTime | 创建时间 |
| 21 | `updateTime` | OffsetDateTime | 完成时间 |
| 22 | `createUser` | String | 资源编号 |
| 23 | `updateUser` | String | 资源编号 |

<a id="opensdkresourceapplydto"></a>
<a id="model-dto-opensdkresourceapplydto"></a>
## OpenSdkResourceApplyDTO

| 项目 | 内容 |
| --- | --- |
| 字段总数 | 18 |
| 继承来源 | `ResourceApply` |

| # | 字段名 | 类型 | 说明 |
| --- | --- | --- | --- |
| 1 | `resourceApplyCode` | String | 资源申请编号 |
| 2 | `taskChainCode` | String | 任务链编号 |
| 3 | `subTaskCode` | String | 子任务编号 |
| 4 | `applyType` | String | 申请类型 |
| 5 | `applyStrategy` | String | 申请策略,如：时间顺序申请、优先级高的先申请 |
| 6 | `applyParam` | String | 申请参数：多个维度的参数合集 |
| 7 | `paramSerial` | String | 参数序列(分组) |
| 8 | `applyValue` | Long | 申请值:通过申请策略计算出来的一个值。 |
| 9 | `applyStatus` | String | 申请状态 |
| 10 | `applyCount` | Integer | 已申请的次数 |
| 11 | `triggerMessage` | String | 触发消息,消息事件的编号 |
| 12 | `handleServer` | String | 处理服务（记录哪台服务器处理该消息） |
| 13 | `dataLabel` | String | 备用字段 |
| 14 | `errorMsg` | String | 异常信息 |
| 15 | `createTime` | OffsetDateTime | 创建日期 |
| 16 | `updateTime` | OffsetDateTime | 更新日期 |
| 17 | `createUser` | String | 备用字段 |
| 18 | `updateUser` | String | 备用字段 |

<a id="opensdksitedto"></a>
<a id="model-dto-opensdksitedto"></a>
## OpenSdkSiteDTO

| 项目 | 内容 |
| --- | --- |
| 字段总数 | 30 |
| 继承来源 | `Site` |

| # | 字段名 | 类型 | 说明 |
| --- | --- | --- | --- |
| 1 | `uuid` | String | UUID |
| 2 | `siteCode` | String | 站点编号 |
| 3 | `siteName` | String | 别名(呼叫站点) |
| 4 | `enableFlag` | Integer | 是否可用 |
| 5 | `length` | Integer | 长(mm) |
| 6 | `width` | Integer | 宽(mm) |
| 7 | `height` | Integer | 高(mm) |
| 8 | `cooX` | Float | 站点X坐标 |
| 9 | `cooY` | Float | 站点Y坐标 |
| 10 | `cooZ` | Float | 站点Z坐标 |
| 11 | `orgCode` | String | 组织编号 |
| 12 | `mapCode` | String | 所属地图编号 |
| 13 | `haveHolder` | Integer | 是否有支架 |
| 14 | `siteType` | String | 站点类型(地图元素类型) |
| 15 | `areaCode` | String | 区域编号 |
| 16 | `inOutFlag` | String | 内外层标识 |
| 17 | `maxCapacity` | Integer | 最大容量 |
| 18 | `sendSeqMax` | Integer | 下发任务数 |
| 19 | `mapSwitchCode` | String | 地图交接点编号 |
| 20 | `replenishCarrier` | String | 是否自动补充载具 0:否；1：是 |
| 21 | `taskChainType` | String | 任务类型 |
| 22 | `targetRouteParam` | String | 自动补充载具来源 |
| 23 | `heightLimit` | Integer | 限高 |
| 24 | `carrierDir` | String | 货架角度,地图属性中获取(carrierAngleForCms) |
| 25 | `navigateMode` | String | 导航方式 |
| 26 | `wbCodeGroup` | String | 工作台组编号 |
| 27 | `createUser` | String | 创建人 |
| 28 | `createTime` | OffsetDateTime | 创建时间 |
| 29 | `updateUser` | String | 更新人 |
| 30 | `updateTime` | OffsetDateTime | 更新时间 |

<a id="opensdksitestatusdto"></a>
<a id="model-dto-opensdksitestatusdto"></a>
## OpenSdkSiteStatusDTO

| 项目 | 内容 |
| --- | --- |
| 字段总数 | 21 |
| 继承来源 | `SlotStatus`, `SiteStatus` |

| # | 字段名 | 类型 | 说明 |
| --- | --- | --- | --- |
| 1 | `carrierCode` | String | 搬运对象编号 |
| 2 | `carrierDir` | String | 当前记录的货架方向 |
| 3 | `carrierType` | String | 搬运对象类型 载具搬运对象 OR 普通搬运对象 |
| 4 | `carrierCategory` | String | 搬运对象子类型 货架、料箱、托盘、车、包裹等 |
| 5 | `temporaryCarrier` | Integer | 是否临时搬运对象 |
| 6 | `dataLabel` | String | 自定义数据标签 |
| 7 | `inCapacity` | Integer | 可入库容量 |
| 8 | `outCapacity` | Integer | 可出库容量 |
| 9 | `lockedOutCapacity` | Integer | 出库锁定容量 |
| 10 | `lockedInCapacity` | Integer | 入库锁定容量 |
| 11 | `indLock` | Integer | 锁定标记(0未锁定) -- 对于排队任务无效 |
| 12 | `lockSource` | String | 锁定源, 任务生成时锁定, 使用任务单号 |
| 13 | `subLockSource` | String | 锁定的子任务编呈 |
| 14 | `areaCode` | String | 区域编号 |
| 15 | `groupLabel` | String | 组标签 |
| 16 | `createTime` | OffsetDateTime | 创建日期 |
| 17 | `updateTime` | OffsetDateTime | 更新日期 |
| 18 | `createUser` | String |  |
| 19 | `updateUser` | String |  |
| 20 | `uuid` | String | UUID |
| 21 | `siteCode` | String | 地图数据编号(地图编号+X坐标+Y坐标)1 |

<a id="opensdkslotdto"></a>
<a id="model-dto-opensdkslotdto"></a>
## OpenSdkSlotDTO

| 项目 | 内容 |
| --- | --- |
| 字段总数 | 3 |
| 自身字段 | 3 个 |

| # | 字段名 | 类型 | 说明 |
| --- | --- | --- | --- |
| 1 | `siteCode` | String |  |
| 2 | `siteStatus` | [OpenSdkSiteStatusDTO](#model-dto-opensdksitestatusdto) |  |
| 3 | `site` | [OpenSdkSiteDTO](#model-dto-opensdksitedto) |  |

<a id="opensdkslotlayerdto"></a>
<a id="model-dto-opensdkslotlayerdto"></a>
## OpenSdkSlotLayerDTO

| 项目 | 内容 |
| --- | --- |
| 字段总数 | 24 |
| 继承来源 | `SlotLayer` |

| # | 字段名 | 类型 | 说明 |
| --- | --- | --- | --- |
| 1 | `slotLayerCode` | String | 存储层次编号 |
| 2 | `slotCode` | String | 存储对象编号 |
| 3 | `colCount` | Integer | 行数 |
| 4 | `slotCategory` | String | 存储对象类型 |
| 5 | `cooZ` | Float | Z轴高度 |
| 6 | `carrierHeight` | Integer | 载具高度（含货物高度）\* |
| 7 | `inOutLock` | String | 标识出库或入库锁定 |
| 8 | `lockSource` | String | 锁定源, 任务生成时锁定, 使用任务单号 |
| 9 | `subLockSource` | String | 锁定的子任务编呈 |
| 10 | `executeStatus` | String | 执行状态：空闲\|已分配任务\|已举升\|在途\|占用状态 |
| 11 | `liftStatus` | Integer | 是否被举升状态(AGV上)， 1:是， 0：否 |
| 12 | `parentCarrierCode` | String | 父搬运对象编号 |
| 13 | `parentSlotLayerCode` | String | 父堆叠层次编号 |
| 14 | `dataLabel` | String | 备用字段 |
| 15 | `carrierCode` | String | 搬运对象编号 |
| 16 | `carrierDir` | String | 当前记录的货架方向 |
| 17 | `carrierType` | String | 搬运对象类型 载具搬运对象 OR 普通搬运对象 |
| 18 | `carrierCategory` | String | 搬运对象子类型 货架、料箱、托盘、车、包裹等 |
| 19 | `temporaryCarrier` | Integer | 是否临时搬运对象 |
| 20 | `efStatus` | Integer | 载具是否为空 |
| 21 | `createTime` | OffsetDateTime | 创建日期 |
| 22 | `updateTime` | OffsetDateTime | 更新日期 |
| 23 | `createUser` | String | 载具是否为空 |
| 24 | `updateUser` | String | 载具是否为空 |

<a id="opensdkstackdetaildto"></a>
<a id="model-dto-opensdkstackdetaildto"></a>
## OpenSdkStackDetailDTO

| 项目 | 内容 |
| --- | --- |
| 字段总数 | 10 |
| 继承来源 | `StackDetail` |

| # | 字段名 | 类型 | 说明 |
| --- | --- | --- | --- |
| 1 | `siteCode` | String | 站点编号 |
| 2 | `siteType` | String | 站点属性类型(巷道头、巷道尾、巷道缓存区) |
| 3 | `orgCode` | String | 组织编号 |
| 4 | `mapCode` | String | 地图编号 |
| 5 | `stackCode` | String | 巷道编号 |
| 6 | `bufferSeq` | Integer | 巷道缓存区顺序 |
| 7 | `createUser` | String | 创建人 |
| 8 | `createTime` | OffsetDateTime | 创建时间 |
| 9 | `updateUser` | String | 更新人 |
| 10 | `updateTime` | OffsetDateTime | 更新时间 |

<a id="opensdkstackdto"></a>
<a id="model-dto-opensdkstackdto"></a>
## OpenSdkStackDTO

| 项目 | 内容 |
| --- | --- |
| 字段总数 | 15 |
| 继承来源 | `Stack` |

| # | 字段名 | 类型 | 说明 |
| --- | --- | --- | --- |
| 1 | `stackCode` | String | 巷道编号 |
| 2 | `stackName` | String | 巷道别称 |
| 3 | `orgCode` | String | 组织编号 |
| 4 | `mapCode` | String | 地图编号 |
| 5 | `stackCheck` | Integer | 巷道结构完整校验 |
| 6 | `areaCode` | String | 区域编号 |
| 7 | `openFlag` | Integer | 是否开启特征值 |
| 8 | `labelValue` | String | 巷道特征值 |
| 9 | `inOutType` | String | 进出方式 |
| 10 | `enableFlag` | Integer | 启用标识 1-启用 0-禁用 |
| 11 | `manual` | Integer | 是否为人工巷道：人工巷道可任意位置绑定解绑，不用按照顺序 |
| 12 | `createUser` | String | 创建人 |
| 13 | `createTime` | OffsetDateTime | 创建时间 |
| 14 | `updateUser` | String | 更新人 |
| 15 | `updateTime` | OffsetDateTime | 更新时间 |

<a id="opensdkstackinfodto"></a>
<a id="model-dto-opensdkstackinfodto"></a>
## OpenSdkStackInfoDTO

| 项目 | 内容 |
| --- | --- |
| 字段总数 | 3 |
| 自身字段 | 3 个 |

| # | 字段名 | 类型 | 说明 |
| --- | --- | --- | --- |
| 1 | `stackCode` | String |  |
| 2 | `stack` | [OpenSdkStackDTO](#model-dto-opensdkstackdto) |  |
| 3 | `stackStatus` | [OpenSdkStackStatusDTO](#model-dto-opensdkstackstatusdto) |  |

<a id="opensdkstacklineinfodto"></a>
<a id="model-dto-opensdkstacklineinfodto"></a>
## OpenSdkStackLineInfoDTO

| 项目 | 内容 |
| --- | --- |
| 字段总数 | 4 |
| 自身字段 | 4 个 |

| # | 字段名 | 类型 | 说明 |
| --- | --- | --- | --- |
| 1 | `stackCode` | String |  |
| 2 | `siteCode` | String |  |
| 3 | `stackDetail` | [OpenSdkStackDetailDTO](#model-dto-opensdkstackdetaildto) |  |
| 4 | `stackLineStatus` | [OpenSdkStackLineStatusDTO](#model-dto-opensdkstacklinestatusdto) |  |

<a id="opensdkstacklinestatusdto"></a>
<a id="model-dto-opensdkstacklinestatusdto"></a>
## OpenSdkStackLineStatusDTO

| 项目 | 内容 |
| --- | --- |
| 字段总数 | 7 |
| 继承来源 | `StackLineStatus` |

| # | 字段名 | 类型 | 说明 |
| --- | --- | --- | --- |
| 1 | `siteCode` | String | 地图数据编号 |
| 2 | `lockSource` | String | 锁定源 |
| 3 | `inOutLock` | String | 标识出库或入库锁定 |
| 4 | `stackCode` | String | 巷道编号 |
| 5 | `bufferSeq` | Integer | 序列 |
| 6 | `createTime` | OffsetDateTime |  |
| 7 | `updateTime` | OffsetDateTime |  |

<a id="opensdkstackstatusdto"></a>
<a id="model-dto-opensdkstackstatusdto"></a>
## OpenSdkStackStatusDTO

| 项目 | 内容 |
| --- | --- |
| 字段总数 | 10 |
| 继承来源 | `StackStatus` |

| # | 字段名 | 类型 | 说明 |
| --- | --- | --- | --- |
| 1 | `stackCode` | String | 巷道编号 |
| 2 | `inCapacity` | Integer | 可入库容量 |
| 3 | `outCapacity` | Integer | 可出库容量 |
| 4 | `lockedOutCapacity` | Integer | 出库锁定容量 |
| 5 | `lockedInCapacity` | Integer | 入库锁定容量 |
| 6 | `labelValue` | String | 巷道特征值 |
| 7 | `createTime` | OffsetDateTime | 创建日期 |
| 8 | `updateTime` | OffsetDateTime | 更新日期 |
| 9 | `createUser` | String |  |
| 10 | `updateUser` | String |  |

<a id="opensdksubtaskdto"></a>
<a id="model-dto-opensdksubtaskdto"></a>
## OpenSdkSubTaskDTO

| 项目 | 内容 |
| --- | --- |
| 字段总数 | 83 |
| 继承来源 | `SubTask` |

| # | 字段名 | 类型 | 说明 |
| --- | --- | --- | --- |
| 1 | `seqTask` | Integer | 是否顺序出库，1:是， 0:否 |
| 2 | `assign` | Integer | 是否已认领 |
| 3 | `nodeId` | String | 哪个节点生成的子任务 |
| 4 | `nodeName` | String | 节点名称 |
| 5 | `temporaryCarrier` | Integer | 是否临时搬运对象 |
| 6 | `groupSeq` | Long | 按组顺序出库 |
| 7 | `amrStatus` | String | 小车执行状态, 任务开始, 装载货架, 任务完成 |
| 8 | `sendTaskTime` | OffsetDateTime | 下发任务时间 |
| 9 | `taskStartTime` | OffsetDateTime | 任务开始时间 |
| 10 | `moveCompleteTime` | OffsetDateTime | 移动完成时间 |
| 11 | `liftCompleteTime` | OffsetDateTime | 举升货架完成时间 |
| 12 | `transportCompleteTime` | OffsetDateTime | 搬运货架完成时间 |
| 13 | `downCompleteTime` | OffsetDateTime | 放下货架完成时间 |
| 14 | `loadItemTime` | OffsetDateTime | 开始装载时间 |
| 15 | `enterQueueTime` | OffsetDateTime | 进入排队区时间 |
| 16 | `endTime` | OffsetDateTime | 任务完成时间 |
| 17 | `subTaskCode` | String | 子任务编号，对应流程实例的节点任务编号 |
| 18 | `taskNodeType` | String | 任务节点类型，对应流程实例的节点任务类型，如搬运任务节点，设备任务节点，外设任务节点。 |
| 19 | `subTaskType` | String | 子任务类型，对应CMS12个任务模板任务组节点，以及10个设备任务类型 |
| 20 | `taskChainCode` | String | 任务链编号, 对应流程实例编号 |
| 21 | `taskChainType` | String | 任务链类型，对应流程定义编号 |
| 22 | `businessKey` | String | 业务编号，对应流程实例的业务键，与流程实例编号一一对应 |
| 23 | `taskGroupCode` | String | 任务组编号，一个任务组，如按组分配 |
| 24 | `parentTaskCode` | String | 顺序出库父编号 |
| 25 | `seqId` | Long | 顺序出库序列 |
| 26 | `carrierCode` | String | 搬运的搬运对象，可以是载具，也可以是货物(CAR\包裹) |
| 27 | `carrierType` | String | 搬运对象的具体类型 |
| 28 | `carrierCategory` | String | 如果是载具, 子类型为(货架、托盘、料箱)，如果为普通，子类型为(CAR，包裹) |
| 29 | `carrierStartDir` | String | 搬运对象起点搬运方向 |
| 30 | `carrierEndDir` | String | 搬运对象终点搬运方向 |
| 31 | `taskStatus` | String | 任务状态(1:已创建，2:已发送， 5：已取消， 9：已完成) |
| 32 | `crossVisionDoor` | String | 是否经过视觉门 |
| 33 | `applyStatus` | String | 申请状态 |
| 34 | `interrupt` | Integer | 任务能够被打断， 能被打断的任务， 接收到打断消息后， 载具不用背到目标点，任务直接完成。 |
| 35 | `rootPiCode` | String | 根流程实例编号 |
| 36 | `startSlotCode` | String | 起始站点编号 |
| 37 | `startSlotCategory` | String | 起始槽类型(slot or bin) |
| 38 | `rootPdCode` | String | 根流程定义编号 |
| 39 | `endSlotCode` | String | 终点站点编号 |
| 40 | `endSlotCategory` | String | 终点站点类型(slot or bin) |
| 41 | `sourceEndSlotCode` | String | 原始终点站点编号 |
| 42 | `sourceEndSlotCategory` | String | 原始终点站点类型(slot or bin) |
| 43 | `startStackCode` | String | 起点巷道编号 |
| 44 | `endStackCode` | String | 终点巷道编号 |
| 45 | `amrCategory` | String | AMR系列 |
| 46 | `amrType` | String | 车型 |
| 47 | `amrCode` | String | AMR编号，任务开始时记录设备编号 |
| 48 | `robots` | `List<String>` | AMR编号车号集合 |
| 49 | `orgCode` | String | 组织编号 |
| 50 | `mapCode` | String | 该节点任务的起点地图编号 |
| 51 | `endMapCode` | String | 该节点任务的终点地图编号 |
| 52 | `amrStartDir` | String | 任务起始点方向 |
| 53 | `amrEndDir` | String | 任务终点方向 |
| 54 | `priority` | Integer | 任务优先级 |
| 55 | `subTaskGenParam` | String | 子任务生成参数 |
| 56 | `subTaskMsg` | String | 任务执行消息(已解析，待下发给RCS或WCS) |
| 57 | `cancelMsg` | String | 取消消息 |
| 58 | `restartX` | String | 重发任务的x坐标 |
| 59 | `restartY` | String | 重发任务的y坐标 |
| 60 | `cancelSubTaskCode` | String | 取消的任务编号，取消重发/换车时使用 |
| 61 | `interruptSubTaskCode` | String | 打断该任务的任务编号 |
| 62 | `switchSubTaskCode` | String | 切换终点的子任务编号 |
| 63 | `replaceAgvFlag` | Boolean | 是否是换车 |
| 64 | `cancelType` | String | 取消类型区分 cancelTypeEnum |
| 65 | `cancelFlag` | String | 取消标志 cancelFlagEnum |
| 66 | `customField` | String | 自定义字段, 存JSON格式 |
| 67 | `notifyFlag` | Integer | 是否通知业务系统 |
| 68 | `notifyValues` | String | [ |
| 69 | `labelValue` | String | 标签 |
| 70 | `trustRcsCarrierPos` | Integer | 是否信任rcs起点 |
| 71 | `createTime` | OffsetDateTime | 创建日期 |
| 72 | `updateTime` | OffsetDateTime | 状态变更日期 |
| 73 | `createUser` | String | [ |
| 74 | `updateUser` | String | [ |
| 75 | `amrAction` | String | 动作类型：滚动-ROLL，举升-LIFT，翻盖-RENOVATE |
| 76 | `operationType` | String | 执行机构对接操作：COLLECT-接料, DELIVERY-送料 |
| 77 | `startMileage` | String | 起始里程 |
| 78 | `endMileage` | String | 终点里程 |
| 79 | `startBattery` | Integer | 起始电量 |
| 80 | `endBattery` | Integer | 终点电量 |
| 81 | `remark` | String | 子任务的自动备注信息 |
| 82 | `cobot` | String | 合车任务，AMR编号 |
| 83 | `destCrossSiteCode` | String | 切地图目标地图切换点 |

<a id="opensdktaskchaindto"></a>
<a id="model-dto-opensdktaskchaindto"></a>
## OpenSdkTaskChainDTO

| 项目 | 内容 |
| --- | --- |
| 字段总数 | 40 |
| 继承来源 | `TaskChain` |

| # | 字段名 | 类型 | 说明 |
| --- | --- | --- | --- |
| 1 | `taskChainCode` | String | 任务链编号, 唯一编号，初始值与businessKey一致 |
| 2 | `businessKey` | String | 业务编号，对应流程实例的业务键，与流程实例编号一一对应 |
| 3 | `piCode` | String | 流程实例编号(process instance) (任务流程编号) |
| 4 | `taskChainType` | String | 任务链类型，对应流程定义编号(任务流程类型) |
| 5 | `processDefId` | String | 流程定义ID |
| 6 | `rootProcessInstanceId` | String | 根节点任务流程实例编号 |
| 7 | `taskGroupCode` | String | 任务组编号，一个任务组，如按组顺序出库 |
| 8 | `groupSeq` | Long | 按组顺序出库 |
| 9 | `seqTask` | Integer | 是否顺序出库 |
| 10 | `parentTaskCode` | String | 顺序出库父编号 |
| 11 | `seqId` | Long | 顺序出库序列 |
| 12 | `mapCode` | String | 地图编号 |
| 13 | `amrCode` | String | AMR编号，任务开始时记录设备编号 |
| 14 | `taskStatus` | String | 任务状态(-1:顺序出库排队中,1:已创建，2:已执行， 5：已取消， 9：已完成) |
| 15 | `maxTime` | Integer | 流程最大执行时间S (超时时长) |
| 16 | `priority` | Integer | 任务优先级 |
| 17 | `taskGenParam` | String | 任务链生成参数 |
| 18 | `taskCancelParam` | String | 任务取消参数 |
| 19 | `cancelReason` | String | 取消参数 |
| 20 | `cancelReportConfig` | String | 取消上报的配置 |
| 21 | `cancelReportMsgBody` | String | 取消上报报文模板 |
| 22 | `sourceType` | String | 任务链来源类型，用户生成、软取消生成、系统自动生成 |
| 23 | `sendTaskTime` | OffsetDateTime | 下发任务时间 |
| 24 | `taskStartTime` | OffsetDateTime | 任务开始时间 |
| 25 | `loadItemTime` | OffsetDateTime | 开始装载时间 |
| 26 | `endTime` | OffsetDateTime | 任务完成时间 |
| 27 | `createTime` | OffsetDateTime | 创建日期 |
| 28 | `updateTime` | OffsetDateTime | 更新日期 |
| 29 | `createUser` | String | 流程定义ID |
| 30 | `updateUser` | String | 流程定义ID |
| 31 | `strategyValue` | String | GROUP_SEQ枚举时采用如下策略 |
| 32 | `dataLabel` | String | 自定义数据标签 |
| 33 | `startRouteType` | String | 起始站点类型 \* |
| 34 | `startRouteCode` | String | 起始站点值 \* |
| 35 | `endRouteType` | String | 终点站点类型 \* |
| 36 | `endRouteCode` | String | 终点站点类型 \* |
| 37 | `carrierCode` | String | 载具编号\* |
| 38 | `traceId` | String | 链路ID\* |
| 39 | `cobot` | String | 合车任务，AMR编号\* |
| 40 | `crossMapResources` | String | 关联电梯编号 |
