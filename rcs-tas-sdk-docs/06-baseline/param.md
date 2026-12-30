---
title: "参数对象"
section: "基线类封装"
type: category
source: "https://192.168.6.21/web/rcs/docs/sdk/#参数对象"
items: ["OpenSdkAbstractParam", "OpenSdkAlarmLogMinParam", "OpenSdkAlarmTypeParam", "OpenSdkAmrBusinessStatusParam", "OpenSdkAmrParam", "OpenSdkAmrStatusParam", "OpenSdkAmrTypeParam", "OpenSdkAreaParam", "OpenSdkBanishParam", "OpenSdkBanishParam.Extra", "OpenSdkBaseParam", "OpenSdkBeeperItemParam", "OpenSdkBeeperParam", "OpenSdkBindBinParam", "OpenSdkBindMatParam", "OpenSdkBindSiteParam", "OpenSdkBinLockParam", "OpenSdkBinLockParam.StgBinInfo", "OpenSdkBinLockParamV3", "OpenSdkBinLockParamV3.StgBinInfo", "OpenSdkBinParam", "OpenSdkBinRelationParam", "OpenSdkBinStatusParam", "OpenSdkBinTypeParam", "OpenSdkBlockadeParam", "OpenSdkBlockadeParam.Extra", "OpenSdkBlockAreaParam", "OpenSdkCancelParam", "OpenSdkCancelParam.ReturnTaskCarrier", "OpenSdkCancelTaskParam", "OpenSdkCarrierBindParam", "OpenSdkCarrierLockParam", "OpenSdkCarrierParam", "OpenSdkCarrierQueryParam", "OpenSdkCarrierStatusParam", "OpenSdkCarrierTaskParam", "OpenSdkCarrierTypeInfoParam", "OpenSdkCarrierTypeParam", "OpenSdkCarrierUnBindParam", "OpenSdkChannelParam", "OpenSdkChargeStrategyParam", "OpenSdkClearRoadWayParam", "OpenSdkClearStackParam", "OpenSdkContinueParam", "OpenSdkContinueTaskParam", "OpenSdkCrossMapTaskParam", "OpenSdkElcMapParam", "OpenSdkEqpInfoParam", "OpenSdkEqptNotifyParam", "OpenSdkFieldExtParam", "OpenSdkFieldExtValueParam", "OpenSdkFindAmrParam", "OpenSdkFindLiftByStrategyParam", "OpenSdkGenTaskParam", "OpenSdkGroupParam", "OpenSdkGroupParam.Data", "OpenSdkHomingParam", "OpenSdkLabelParam", "OpenSdkLabelRelationParam", "OpenSdkLiftFloorParam", "OpenSdkLiftFloorStatusParam", "OpenSdkLiftParam", "OpenSdkLiftWaitSiteParam", "OpenSdkMatLabelBindParam", "OpenSdkMatLabelUnBindParam", "OpenSdkMsgRcvParam", "OpenSdkMsgRcvThirdParam", "OpenSdkMsgSendParam", "OpenSdkMsgSendThirdParam", "OpenSdkOperateRobotParamV3", "OpenSdkPauseParam", "OpenSdkPauseParam.Extra", "OpenSdkPositionCode", "OpenSdkPreTaskParam", "OpenSdkPreTaskParamV3", "OpenSdkPriorityParam", "OpenSdkQueryAgvStatusParamV3", "OpenSdkQueryPodBerthParamV3", "OpenSdkQueryTaskStatusParamV3", "OpenSdkRackParam", "OpenSdkResourceApplyParam", "OpenSdkResourceRelationParam", "OpenSdkResourceReleaseParam", "OpenSdkRobotQueryParam", "OpenSdkRouteInfoParam", "OpenSdkServerParam", "OpenSdkSiteLockParam", "OpenSdkSiteLockParamV3", "OpenSdkSiteParam", "OpenSdkSiteStatusParam", "OpenSdkSlamMapParam", "OpenSdkSlotBindParam", "OpenSdkSlotLayerParam", "OpenSdkStackDetailParam", "OpenSdkStackLineStatusParam", "OpenSdkStackParam", "OpenSdkStackStatusParam", "OpenSdkStationPlanParam", "OpenSdkStationPlanParam.Coordinate", "OpenSdkSubmitParam", "OpenSdkSubTaskParam", "OpenSdkSyncSiteParam", "OpenSdkTaskChainParam", "OpenSdkTaskPriority", "OpenSdkTaskPriorityParam", "OpenSdkTaskQueryParam", "OpenSdkTypeValue"]
tags: ["参数对象"]
---

<a id="参数对象"></a>
# 参数对象

> 分区: 基线类封装 · 条目: 107 · 原页锚点: `参数对象`

## 目录

| 条目 | 说明 |
| --- | --- |
| [`OpenSdkAbstractParam`](#opensdkabstractparam) | 基线类：robot.glory.tas.frame.msg.v3.api.param.AbstractParam |
| [`OpenSdkAlarmLogMinParam`](#opensdkalarmlogminparam) | 基线类：robot.glory.cms.param.AlarmLogMinParam |
| [`OpenSdkAlarmTypeParam`](#opensdkalarmtypeparam) | 基线类：robot.glory.cms.param.AlarmTypeParam |
| [`OpenSdkAmrBusinessStatusParam`](#opensdkamrbusinessstatusparam) | 基线类：robot.glory.tas.module.status.param.AmrBusinessStatusParam |
| [`OpenSdkAmrParam`](#opensdkamrparam) | 基线类：robot.glory.cms.param.AmrParam |
| [`OpenSdkAmrStatusParam`](#opensdkamrstatusparam) | 基线类：robot.glory.cms.param.AmrStatusParam |
| [`OpenSdkAmrTypeParam`](#opensdkamrtypeparam) | 基线类：robot.glory.cms.param.AmrTypeParam |
| [`OpenSdkAreaParam`](#opensdkareaparam) | 基线类：robot.glory.cms.param.AreaParam |
| [`OpenSdkBanishParam`](#opensdkbanishparam) | 基线类：java.io.Serializable |
| [↳ `OpenSdkBanishParam.Extra`](#opensdkbanishparam-extra) | 字段3个: posUpLeft, posDownRight, values |
| [`OpenSdkBaseParam`](#opensdkbaseparam) | 基线类：robot.glory.tas.frame.msg.v3.api.param.BaseParam |
| [`OpenSdkBeeperItemParam`](#opensdkbeeperitemparam) | 基线类：robot.glory.cms.param.BeeperItemParam |
| [`OpenSdkBeeperParam`](#opensdkbeeperparam) | 基线类：robot.glory.cms.param.BeeperParam |
| [`OpenSdkBindBinParam`](#opensdkbindbinparam) | 基线类：robot.glory.tas.frame.msg.v3.api.param.BindBinParam |
| [`OpenSdkBindMatParam`](#opensdkbindmatparam) | 基线类：robot.glory.tas.frame.msg.v3.api.param.BindMatParam |
| [`OpenSdkBindSiteParam`](#opensdkbindsiteparam) | 基线类：robot.glory.tas.frame.msg.v3.api.param.BindSiteParam |
| [`OpenSdkBinLockParam`](#opensdkbinlockparam) | 基线类：robot.glory.tas.frame.model.fixresource.slot.msg.dto.param.BinLockParam |
| [↳ `OpenSdkBinLockParam.StgBinInfo`](#opensdkbinlockparam-stgbininfo) | 字段2个: stgBinCode, action |
| [`OpenSdkBinLockParamV3`](#opensdkbinlockparamv3) | 基线类：robot.glory.tas.frame.msg.v3.api.param.BinLockParamV3 |
| [↳ `OpenSdkBinLockParamV3.StgBinInfo`](#opensdkbinlockparamv3-stgbininfo) | 字段2个: stgBinCode, action |
| [`OpenSdkBinParam`](#opensdkbinparam) | 基线类：robot.glory.cms.param.BinParam |
| [`OpenSdkBinRelationParam`](#opensdkbinrelationparam) | 基线类：robot.glory.cms.param.BinRelationParam |
| [`OpenSdkBinStatusParam`](#opensdkbinstatusparam) | 基线类：robot.glory.tas.module.status.param.BinStatusParam |
| [`OpenSdkBinTypeParam`](#opensdkbintypeparam) | 基线类：robot.glory.cms.param.BinTypeParam |
| [`OpenSdkBlockadeParam`](#opensdkblockadeparam) | 基线类：java.io.Serializable |
| [↳ `OpenSdkBlockadeParam.Extra`](#opensdkblockadeparam-extra) | 字段3个: posUpLeft, posDownRight, values |
| [`OpenSdkBlockAreaParam`](#opensdkblockareaparam) | 基线类：robot.glory.tas.frame.msg.v3.api.param.BlockAreaParam |
| [`OpenSdkCancelParam`](#opensdkcancelparam) | 基线类：java.io.Serializable |
| [↳ `OpenSdkCancelParam.ReturnTaskCarrier`](#opensdkcancelparam-returntaskcarrier) | 字段2个: returnTaskChainCode, carrierCode |
| [`OpenSdkCancelTaskParam`](#opensdkcanceltaskparam) | 基线类：robot.glory.tas.frame.msg.v3.api.param.CancelTaskParam |
| [`OpenSdkCarrierBindParam`](#opensdkcarrierbindparam) | 基线类：java.io.Serializable |
| [`OpenSdkCarrierLockParam`](#opensdkcarrierlockparam) | 基线类：java.io.Serializable |
| [`OpenSdkCarrierParam`](#opensdkcarrierparam) | 基线类：robot.glory.cms.param.CarrierParam |
| [`OpenSdkCarrierQueryParam`](#opensdkcarrierqueryparam) | 基线类：robot.glory.tas.frame.model.item.msg.gbt.query.dto.param.CarrierQueryParam |
| [`OpenSdkCarrierStatusParam`](#opensdkcarrierstatusparam) | 基线类：robot.glory.tas.module.status.param.CarrierStatusParam |
| [`OpenSdkCarrierTaskParam`](#opensdkcarriertaskparam) | 基线类：robot.glory.tas.module.task.param.CarrierTaskParam |
| [`OpenSdkCarrierTypeInfoParam`](#opensdkcarriertypeinfoparam) | 基线类：robot.glory.cms.param.CarrierTypeInfoParam |
| [`OpenSdkCarrierTypeParam`](#opensdkcarriertypeparam) | 基线类：robot.glory.cms.param.CarrierTypeParam |
| [`OpenSdkCarrierUnBindParam`](#opensdkcarrierunbindparam) | 基线类：java.io.Serializable |
| [`OpenSdkChannelParam`](#opensdkchannelparam) | 基线类：robot.glory.cms.param.ChannelParam |
| [`OpenSdkChargeStrategyParam`](#opensdkchargestrategyparam) | 基线类：robot.glory.cms.param.ChargeStrategyParam |
| [`OpenSdkClearRoadWayParam`](#opensdkclearroadwayparam) | 基线类：robot.glory.tas.frame.msg.v3.api.param.ClearRoadWayParam |
| [`OpenSdkClearStackParam`](#opensdkclearstackparam) | 基线类：robot.glory.tas.frame.model.fixresource.slot.msg.dto.param.ClearStackParam |
| [`OpenSdkContinueParam`](#opensdkcontinueparam) | 基线类：java.io.Serializable |
| [`OpenSdkContinueTaskParam`](#opensdkcontinuetaskparam) | 基线类：robot.glory.tas.frame.msg.v3.api.param.ContinueTaskParam |
| [`OpenSdkCrossMapTaskParam`](#opensdkcrossmaptaskparam) | 基线类：robot.glory.tas.module.task.param.CrossMapTaskParam |
| [`OpenSdkElcMapParam`](#opensdkelcmapparam) | 基线类：robot.glory.cms.param.ElcMapParam |
| [`OpenSdkEqpInfoParam`](#opensdkeqpinfoparam) | 基线类：robot.glory.cms.param.EqpInfoParam |
| [`OpenSdkEqptNotifyParam`](#opensdkeqptnotifyparam) | 基线类：robot.glory.tas.frame.model.common.dto.param.BpmnParam |
| [`OpenSdkFieldExtParam`](#opensdkfieldextparam) | 基线类：robot.glory.cms.param.FieldExtParam |
| [`OpenSdkFieldExtValueParam`](#opensdkfieldextvalueparam) | 基线类：robot.glory.cms.param.FieldExtValueParam |
| [`OpenSdkFindAmrParam`](#opensdkfindamrparam) | 基线类：robot.glory.tas.frame.model.robot.param.FindAmrParam |
| [`OpenSdkFindLiftByStrategyParam`](#opensdkfindliftbystrategyparam) | 基线类：robot.glory.tas.module.strategy.param.FindLiftByStrategyParam |
| [`OpenSdkGenTaskParam`](#opensdkgentaskparam) | 基线类：robot.glory.tas.frame.msg.v3.api.param.GenTaskParam |
| [`OpenSdkGroupParam`](#opensdkgroupparam) | 基线类：java.io.Serializable |
| [↳ `OpenSdkGroupParam.Data`](#opensdkgroupparam-data) | 字段3个: robotTaskCode, sequence, extra |
| [`OpenSdkHomingParam`](#opensdkhomingparam) | 基线类：robot.glory.tas.frame.model.robot.msg.gbt.zone.dto.param.HomingParam |
| [`OpenSdkLabelParam`](#opensdklabelparam) | 基线类：robot.glory.cms.module.label.param.LabelParam |
| [`OpenSdkLabelRelationParam`](#opensdklabelrelationparam) | 基线类：robot.glory.cms.module.label.param.LabelRelationParam |
| [`OpenSdkLiftFloorParam`](#opensdkliftfloorparam) | 基线类：robot.glory.cms.param.LiftFloorParam |
| [`OpenSdkLiftFloorStatusParam`](#opensdkliftfloorstatusparam) | 基线类：robot.glory.tas.module.status.param.LiftFloorStatusParam |
| [`OpenSdkLiftParam`](#opensdkliftparam) | 基线类：robot.glory.cms.param.LiftParam |
| [`OpenSdkLiftWaitSiteParam`](#opensdkliftwaitsiteparam) | 基线类：robot.glory.cms.param.LiftWaitSiteParam |
| [`OpenSdkMatLabelBindParam`](#opensdkmatlabelbindparam) | 基线类：java.io.Serializable |
| [`OpenSdkMatLabelUnBindParam`](#opensdkmatlabelunbindparam) | 基线类：java.io.Serializable |
| [`OpenSdkMsgRcvParam`](#opensdkmsgrcvparam) | 基线类：robot.glory.cms.common.BaseParam |
| [`OpenSdkMsgRcvThirdParam`](#opensdkmsgrcvthirdparam) | 基线类：robot.glory.cms.common.BaseParam |
| [`OpenSdkMsgSendParam`](#opensdkmsgsendparam) | 基线类：robot.glory.cms.common.BaseParam |
| [`OpenSdkMsgSendThirdParam`](#opensdkmsgsendthirdparam) | 基线类：robot.glory.cms.common.BaseParam |
| [`OpenSdkOperateRobotParamV3`](#opensdkoperaterobotparamv3) | 基线类：robot.glory.tas.frame.msg.v3.api.param.OperateRobotParamV3 |
| [`OpenSdkPauseParam`](#opensdkpauseparam) | 基线类：java.io.Serializable |
| [↳ `OpenSdkPauseParam.Extra`](#opensdkpauseparam-extra) | 字段3个: posUpLeft, posDownRight, values |
| [`OpenSdkPositionCode`](#opensdkpositioncode) | 基线类：robot.glory.tas.frame.msg.v3.api.param.PositionCode |
| [`OpenSdkPreTaskParam`](#opensdkpretaskparam) | 基线类：java.io.Serializable |
| [`OpenSdkPreTaskParamV3`](#opensdkpretaskparamv3) | 基线类：robot.glory.tas.frame.msg.v3.api.param.PreTaskParamV3 |
| [`OpenSdkPriorityParam`](#opensdkpriorityparam) | 基线类：java.io.Serializable |
| [`OpenSdkQueryAgvStatusParamV3`](#opensdkqueryagvstatusparamv3) | 基线类：robot.glory.tas.frame.msg.v3.api.param.QueryAgvStatusParamV3 |
| [`OpenSdkQueryPodBerthParamV3`](#opensdkquerypodberthparamv3) | 基线类：robot.glory.tas.frame.msg.v3.api.param.QueryPodBerthParamV3 |
| [`OpenSdkQueryTaskStatusParamV3`](#opensdkquerytaskstatusparamv3) | 基线类：robot.glory.tas.frame.msg.v3.api.param.QueryTaskStatusParamV3 |
| [`OpenSdkRackParam`](#opensdkrackparam) | 基线类：robot.glory.cms.param.RackParam |
| [`OpenSdkResourceApplyParam`](#opensdkresourceapplyparam) | 基线类：robot.glory.cms.common.BaseParam |
| [`OpenSdkResourceRelationParam`](#opensdkresourcerelationparam) | 基线类：robot.glory.cms.param.ResourceRelationParam |
| [`OpenSdkResourceReleaseParam`](#opensdkresourcereleaseparam) | 基线类: robot.glory.tas.module.status.param.ResourceReleaseParam |
| [`OpenSdkRobotQueryParam`](#opensdkrobotqueryparam) | 基线类：robot.glory.tas.frame.model.robot.msg.gbt.query.dto.param.RobotQueryParam |
| [`OpenSdkRouteInfoParam`](#opensdkrouteinfoparam) | 基线类：robot.glory.cms.param.RouteInfoParam |
| [`OpenSdkServerParam`](#opensdkserverparam) | 基线类：robot.glory.cms.param.ServerParam |
| [`OpenSdkSiteLockParam`](#opensdksitelockparam) | 基线类：java.io.Serializable |
| [`OpenSdkSiteLockParamV3`](#opensdksitelockparamv3) | 基线类：robot.glory.tas.frame.msg.v3.api.param.SiteLockParamV3 |
| [`OpenSdkSiteParam`](#opensdksiteparam) | 基线类：robot.glory.cms.param.SiteParam |
| [`OpenSdkSiteStatusParam`](#opensdksitestatusparam) | 基线类：robot.glory.tas.module.status.param.SiteStatusParam |
| [`OpenSdkSlamMapParam`](#opensdkslammapparam) | 基线类：robot.glory.cms.param.SlamMapParam |
| [`OpenSdkSlotBindParam`](#opensdkslotbindparam) | 基线类：robot.glory.tas.frame.model.fixresource.slot.dto.param.SlotBindParam |
| [`OpenSdkSlotLayerParam`](#opensdkslotlayerparam) | 基线类：robot.glory.tas.module.status.param.SlotLayerParam |
| [`OpenSdkStackDetailParam`](#opensdkstackdetailparam) | 基线类：robot.glory.cms.param.StackDetailParam |
| [`OpenSdkStackLineStatusParam`](#opensdkstacklinestatusparam) | 基线类：robot.glory.tas.module.status.param.StackLineStatusParam |
| [`OpenSdkStackParam`](#opensdkstackparam) | 基线类：robot.glory.cms.param.StackParam |
| [`OpenSdkStackStatusParam`](#opensdkstackstatusparam) | 基线类：robot.glory.tas.module.status.param.StackStatusParam |
| [`OpenSdkStationPlanParam`](#opensdkstationplanparam) | 基线类：robot.glory.cms.common.BaseParam |
| [↳ `OpenSdkStationPlanParam.Coordinate`](#opensdkstationplanparam-coordinate) | 字段2个: cooX, cooY |
| [`OpenSdkSubmitParam`](#opensdksubmitparam) | 基线类：robot.glory.tas.frame.model.task.dto.param.SubmitParam |
| [`OpenSdkSubTaskParam`](#opensdksubtaskparam) | 基线类：robot.glory.cms.common.BaseParam |
| [`OpenSdkSyncSiteParam`](#opensdksyncsiteparam) | 基线类：robot.glory.tas.frame.msg.v3.api.param.SyncSiteParam |
| [`OpenSdkTaskChainParam`](#opensdktaskchainparam) | 基线类：robot.glory.tas.module.task.param.TaskChainParam |
| [`OpenSdkTaskPriority`](#opensdktaskpriority) | 基线类：robot.glory.tas.frame.msg.v3.api.param.TaskPriority |
| [`OpenSdkTaskPriorityParam`](#opensdktaskpriorityparam) | 基线类：robot.glory.tas.frame.msg.v3.api.param.TaskPriorityParam |
| [`OpenSdkTaskQueryParam`](#opensdktaskqueryparam) | 基线类：robot.glory.tas.frame.model.task.msg.gbt.api.query.dto.param.TaskQueryParam |
| [`OpenSdkTypeValue`](#opensdktypevalue) | 基线类：robot.glory.tas.frame.model.fixresource.route.dto.TypeValue |

<a id="opensdkabstractparam"></a>
## OpenSdkAbstractParam

基线类：`robot.glory.tas.frame.msg.v3.api.param.AbstractParam`

| 项目 | 内容 |
| --- | --- |
| 字段总数 | 9 |
| 自身字段 | 3 个 |
| 继承来源 | `BaseParam` |

| # | 字段名 | 类型 | 说明 |
| --- | --- | --- | --- |
| 1 | `interfaceName` | String |  |
| 2 | `mapCode` | String | 地图编号 |
| 3 | `mapShortName` | String | 地图简称 |
| 4 | `likeFlag` | Boolean |  |
| 5 | `lockFlag` | Boolean |  |
| 6 | `rowNum` | Integer |  |
| 7 | `page` | [OpenSdkPageParameterDTO](dto.md#dto-opensdkpageparameterdto) |  |
| 8 | `langType` | String |  |
| 9 | `checkSort` | Boolean |  |

<a id="opensdkalarmlogminparam"></a>
<a id="param-opensdkalarmlogminparam"></a>
## OpenSdkAlarmLogMinParam

基线类：`robot.glory.cms.param.AlarmLogMinParam`

| 项目 | 内容 |
| --- | --- |
| 字段总数 | 9 |
| 继承来源 | `AlarmLogMinParam` |

| # | 字段名 | 类型 | 说明 |
| --- | --- | --- | --- |
| 1 | `alarmModule` | Integer |  |
| 2 | `sourceCode` | String |  |
| 3 | `sourceCodes` | `Collection<String>` |  |
| 4 | `param1` | String |  |
| 5 | `param1s` | `Collection<String>` |  |
| 6 | `startBeginDate` | String |  |
| 7 | `endBeginDate` | String |  |
| 8 | `startCreateTime` | String |  |
| 9 | `endCreateTime` | String |  |

<a id="opensdkalarmtypeparam"></a>
<a id="param-opensdkalarmtypeparam"></a>
## OpenSdkAlarmTypeParam

基线类：`robot.glory.cms.param.AlarmTypeParam`

| 项目 | 内容 |
| --- | --- |
| 字段总数 | 19 |
| 继承来源 | `BaseParam`, `AlarmTypeParam` |

| # | 字段名 | 类型 | 说明 |
| --- | --- | --- | --- |
| 1 | `likeFlag` | Boolean |  |
| 2 | `lockFlag` | Boolean |  |
| 3 | `rowNum` | Integer |  |
| 4 | `page` | [OpenSdkPageParameterDTO](dto.md#dto-opensdkpageparameterdto) |  |
| 5 | `langType` | String |  |
| 6 | `checkSort` | Boolean |  |
| 7 | `id` | Integer | ID |
| 8 | `typeCode` | Integer | 告警类型编号 |
| 9 | `alarmTypeName` | String | 告警类型名称 |
| 10 | `alarmClassification` | Integer | 告警分类 |
| 11 | `parentCode` | Integer | 告警父编号 |
| 12 | `alarmTypeCode` | Long | 告警类型编号 |
| 13 | `onlySubType` | Boolean | 仅子类型 |
| 14 | `onlyMainType` | Boolean | 仅主类型 |
| 15 | `ids` | `Collection<Integer>` | 仅主类型 |
| 16 | `alarmTypeNames` | `Collection<String>` | 仅主类型 |
| 17 | `alarmTypeCodes` | `Collection<Long>` | 仅主类型 |
| 18 | `parentCodes` | `Collection<Integer>` | 仅主类型 |
| 19 | `alarmClassifications` | `Collection<Integer>` | 仅主类型 |

<a id="opensdkamrbusinessstatusparam"></a>
<a id="param-opensdkamrbusinessstatusparam"></a>
## OpenSdkAmrBusinessStatusParam

基线类：`robot.glory.tas.module.status.param.AmrBusinessStatusParam`

| 项目 | 内容 |
| --- | --- |
| 字段总数 | 22 |
| 继承来源 | `BaseParam`, `AmrBusinessStatusParam` |

| # | 字段名 | 类型 | 说明 |
| --- | --- | --- | --- |
| 1 | `likeFlag` | Boolean |  |
| 2 | `lockFlag` | Boolean |  |
| 3 | `rowNum` | Integer |  |
| 4 | `page` | [OpenSdkPageParameterDTO](dto.md#dto-opensdkpageparameterdto) |  |
| 5 | `langType` | String |  |
| 6 | `checkSort` | Boolean |  |
| 7 | `amrCode` | String | 车号，一个车可能会有多条记录，如CTU，后续RCS才支持多个锁，先按一把锁实现 |
| 8 | `amrTypeCode` | String |  |
| 9 | `currentMapCode` | String |  |
| 10 | `executeStatus` | String | 执行状态，空闲、锁定中,后续看情况增加取货中、送货中等状态 |
| 11 | `lockSource` | String |  |
| 12 | `subLockSource` | String |  |
| 13 | `slotCategory` | String |  |
| 14 | `slotCode` | String |  |
| 15 | `dataLabel` | String | 自定义数据标签 |
| 16 | `amrCodes` | `Collection<String>` |  |
| 17 | `amrTypeCodes` | `Collection<String>` |  |
| 18 | `notInAmrCodes` | `Collection<String>` |  |
| 19 | `executeStatusList` | `Collection<String>` |  |
| 20 | `lockSources` | `Collection<String>` |  |
| 21 | `subLockSources` | `Collection<String>` |  |
| 22 | `slotCodes` | `Collection<String>` |  |

<a id="opensdkamrparam"></a>
<a id="param-opensdkamrparam"></a>
## OpenSdkAmrParam

基线类：`robot.glory.cms.param.AmrParam`

| 项目 | 内容 |
| --- | --- |
| 字段总数 | 23 |
| 继承来源 | `BaseParam`, `AmrParam` |

| # | 字段名 | 类型 | 说明 |
| --- | --- | --- | --- |
| 1 | `likeFlag` | Boolean |  |
| 2 | `lockFlag` | Boolean |  |
| 3 | `rowNum` | Integer |  |
| 4 | `page` | [OpenSdkPageParameterDTO](dto.md#dto-opensdkpageparameterdto) |  |
| 5 | `langType` | String |  |
| 6 | `checkSort` | Boolean |  |
| 7 | `amrCode` | String | 编号 |
| 8 | `amrName` | String | 名称 |
| 9 | `mapCode` | String | 所属地图 |
| 10 | `currentMapCode` | String | 当前所在地图 |
| 11 | `checkedSlamMapCode` | String | 当前所在地图 |
| 12 | `amrMainVersion` | String | 主控版本 |
| 13 | `typeCode` | String | 类型 |
| 14 | `orgCode` | String | 组织 |
| 15 | `navType` | String | 导航类型 |
| 16 | `amrCodes` | `Collection<String>` | 导航类型 |
| 17 | `amrNames` | `Collection<String>` | 导航类型 |
| 18 | `mapCodes` | `Collection<String>` | 导航类型 |
| 19 | `currentMapCodes` | `Collection<String>` | 导航类型 |
| 20 | `typeCodes` | `Collection<String>` | 导航类型 |
| 21 | `orgCodes` | `Collection<String>` | 导航类型 |
| 22 | `navTypes` | `Collection<String>` | 导航类型 |
| 23 | `limit` | Integer | 导航类型 |

<a id="opensdkamrstatusparam"></a>
<a id="param-opensdkamrstatusparam"></a>
## OpenSdkAmrStatusParam

基线类：`robot.glory.cms.param.AmrStatusParam`

| 项目 | 内容 |
| --- | --- |
| 字段总数 | 14 |
| 继承来源 | `BaseParam`, `AmrStatusParam` |

| # | 字段名 | 类型 | 说明 |
| --- | --- | --- | --- |
| 1 | `likeFlag` | Boolean |  |
| 2 | `lockFlag` | Boolean |  |
| 3 | `rowNum` | Integer |  |
| 4 | `page` | [OpenSdkPageParameterDTO](dto.md#dto-opensdkpageparameterdto) |  |
| 5 | `langType` | String |  |
| 6 | `checkSort` | Boolean |  |
| 7 | `amrStatusCode` | String | 状态值 |
| 8 | `amrStatusName` | String | 状态名称 |
| 9 | `amrStatusTypeCode` | String | 状态类型 1-小车状态 2-任务状态 3-无线充电状态 |
| 10 | `abnormalFlag` | Integer | 0-正常 1-异常 |
| 11 | `amrStatusCodes` | `Collection<String>` |  |
| 12 | `amrStatusNames` | `Collection<String>` |  |
| 13 | `amrStatusTypeCodes` | `Collection<String>` |  |
| 14 | `ids` | `Collection<Integer>` |  |

<a id="opensdkamrtypeparam"></a>
<a id="param-opensdkamrtypeparam"></a>
## OpenSdkAmrTypeParam

基线类：`robot.glory.cms.param.AmrTypeParam`

| 项目 | 内容 |
| --- | --- |
| 字段总数 | 17 |
| 继承来源 | `BaseParam`, `AmrTypeParam` |

| # | 字段名 | 类型 | 说明 |
| --- | --- | --- | --- |
| 1 | `likeFlag` | Boolean |  |
| 2 | `lockFlag` | Boolean |  |
| 3 | `rowNum` | Integer |  |
| 4 | `page` | [OpenSdkPageParameterDTO](dto.md#dto-opensdkpageparameterdto) |  |
| 5 | `langType` | String |  |
| 6 | `checkSort` | Boolean |  |
| 7 | `amrTypeCode` | String | 类型编号 |
| 8 | `amrTypeName` | String | 类型名称 |
| 9 | `enableFlag` | Integer | 是否启用 |
| 10 | `orgCode` | String | 组织编号 |
| 11 | `amrTypeCodes` | `Collection<String>` |  |
| 12 | `amrTypeNames` | `Collection<String>` |  |
| 13 | `amrCategory` | String | 车类 |
| 14 | `orgCodes` | `Collection<String>` |  |
| 15 | `amrCategorys` | `Collection<String>` |  |
| 16 | `isUnion` | String | 合车后车型 |
| 17 | `transformAmrType` | boolean |  |

<a id="opensdkareaparam"></a>
<a id="param-opensdkareaparam"></a>
## OpenSdkAreaParam

基线类：`robot.glory.cms.param.AreaParam`

| 项目 | 内容 |
| --- | --- |
| 字段总数 | 18 |
| 继承来源 | `BaseParam`, `AreaParam` |

| # | 字段名 | 类型 | 说明 |
| --- | --- | --- | --- |
| 1 | `likeFlag` | Boolean |  |
| 2 | `lockFlag` | Boolean |  |
| 3 | `rowNum` | Integer |  |
| 4 | `page` | [OpenSdkPageParameterDTO](dto.md#dto-opensdkpageparameterdto) |  |
| 5 | `langType` | String |  |
| 6 | `checkSort` | Boolean |  |
| 7 | `areaCode` | String | 区域编号 |
| 8 | `areaName` | String | 区域名称 |
| 9 | `zoneCode` | String | 区域名称 |
| 10 | `orgCode` | String | 组织编号 |
| 11 | `areaCodes` | `Collection<String>` | 组织编号 |
| 12 | `areaNames` | `Collection<String>` | 组织编号 |
| 13 | `mapCode` | String | 地图编号 |
| 14 | `areaCategory` | String | 区域类型 |
| 15 | `areaCategorys` | `Collection<String>` | 区域类型 |
| 16 | `orgCodes` | `Collection<String>` | 区域类型 |
| 17 | `zoneCodes` | `Collection<String>` | 区域类型 |
| 18 | `state` | String | 启用禁用状态：1-启用，0-禁用 |

<a id="opensdkbanishparam"></a>
<a id="param-opensdkbanishparam"></a>
## OpenSdkBanishParam

基线类：`java.io.Serializable`

| 项目 | 内容 |
| --- | --- |
| 字段总数 | 13 |
| 自身字段 | 13 个 |

| # | 字段名 | 类型 | 说明 |
| --- | --- | --- | --- |
| 1 | `headerParam` | OpenSdkHeaderParam | HTTP头部参数 |
| 2 | `zoneCode` | String |  |
| 3 | `zoneCodes` | `List<String>` | 区域集合,内部接口使用 |
| 4 | `invoke` | String |  |
| 5 | `pause` | String |  |
| 6 | `report` | String |  |
| 7 | `controlMode` | String |  |
| 8 | `targetZoneCode` | String |  |
| 9 | `targetZoneCodes` | `List<String>` | 区域集合,内部接口使用 |
| 10 | `expireTime` | OffsetDateTime | 驱离执行超时时间点，秒精度 |
| 11 | `delayModes` | `List<String>` |  |
| 12 | `delayTime` | String |  |
| 13 | `extra` | [Extra](#opensdkbanishparam-extra) | 自定义扩展字段 |

<a id="opensdkbanishparam-extra"></a>
### OpenSdkBanishParam.Extra

| # | 字段名 | 类型 | 说明 |
| --- | --- | --- | --- |
| 1 | `posUpLeft` | EvacuationArea.PosUpLeft | 解锁不需要, 左上 |
| 2 | `posDownRight` | EvacuationArea.PosDownRight | 解锁不需要, 右下 |
| 3 | `values` | Map&lt;String, Object&gt; | 扩展字段值，通过MAP方式传入。 |

<a id="opensdkbaseparam"></a>
## OpenSdkBaseParam

基线类：`robot.glory.tas.frame.msg.v3.api.param.BaseParam`

| 项目 | 内容 |
| --- | --- |
| 字段总数 | 6 |
| 继承来源 | `BaseParam` |

| # | 字段名 | 类型 | 说明 |
| --- | --- | --- | --- |
| 1 | `likeFlag` | Boolean |  |
| 2 | `lockFlag` | Boolean |  |
| 3 | `rowNum` | Integer |  |
| 4 | `page` | [OpenSdkPageParameterDTO](dto.md#dto-opensdkpageparameterdto) |  |
| 5 | `langType` | String |  |
| 6 | `checkSort` | Boolean |  |

<a id="opensdkbeeperitemparam"></a>
<a id="param-opensdkbeeperitemparam"></a>
## OpenSdkBeeperItemParam

基线类：`robot.glory.cms.param.BeeperItemParam`

| 项目 | 内容 |
| --- | --- |
| 字段总数 | 9 |
| 继承来源 | `BaseParam`, `BeeperItemParam` |

| # | 字段名 | 类型 | 说明 |
| --- | --- | --- | --- |
| 1 | `likeFlag` | Boolean |  |
| 2 | `lockFlag` | Boolean |  |
| 3 | `rowNum` | Integer |  |
| 4 | `page` | [OpenSdkPageParameterDTO](dto.md#dto-opensdkpageparameterdto) |  |
| 5 | `langType` | String |  |
| 6 | `checkSort` | Boolean |  |
| 7 | `beeperCode` | String | 呼叫器编号 |
| 8 | `index` | String | 按钮虚拟编号--主键 |
| 9 | `beeperCodes` | `Collection<String>` |  |

<a id="opensdkbeeperparam"></a>
<a id="param-opensdkbeeperparam"></a>
## OpenSdkBeeperParam

基线类：`robot.glory.cms.param.BeeperParam`

| 项目 | 内容 |
| --- | --- |
| 字段总数 | 19 |
| 继承来源 | `BaseParam`, `BeeperParam` |

| # | 字段名 | 类型 | 说明 |
| --- | --- | --- | --- |
| 1 | `likeFlag` | Boolean |  |
| 2 | `lockFlag` | Boolean |  |
| 3 | `rowNum` | Integer |  |
| 4 | `page` | [OpenSdkPageParameterDTO](dto.md#dto-opensdkpageparameterdto) |  |
| 5 | `langType` | String |  |
| 6 | `checkSort` | Boolean |  |
| 7 | `beeperCode` | String | 编号 |
| 8 | `beeperName` | String | 名称 |
| 9 | `beeperType` | String | 呼叫器类型\* |
| 10 | `thirdType` | String | 呼叫器类型\* |
| 11 | `ip` | String | 呼叫器类型\* |
| 12 | `wcsCode` | String | wcs编号 |
| 13 | `beeperCodes` | `Collection<String>` | wcs编号 |
| 14 | `mapCode` | String | wcs编号 |
| 15 | `mode` | String | wcs编号 mod or Add |
| 16 | `wcsCodes` | `Collection<String>` | wcs编号 |
| 17 | `orgCode` | String | wcs编号 组织编号 |
| 18 | `orgCodes` | `Collection<String>` | wcs编号 |
| 19 | `limit` | Integer | wcs编号 |

<a id="opensdkbindbinparam"></a>
## OpenSdkBindBinParam

基线类：`robot.glory.tas.frame.msg.v3.api.param.BindBinParam`

| 项目 | 内容 |
| --- | --- |
| 字段总数 | 13 |
| 自身字段 | 7 个 |
| 继承来源 | `BaseParam` |

| # | 字段名 | 字段类型 | 解释 |
| --- | --- | --- | --- |
| 1 | ctnrCode | String | 容器编号 |
| 2 | ctnrTyp | String | 容器类型（叉车\CTU项目增加） |
| 3 | stgBinCode | String | 库位编号 |
| 4 | binName | String | 客仓编号 |
| 5 | positionCode | String | 位置编号（已废弃） |
| 6 | characterValue | String | 特征值 |
| 7 | indBind | String | 是否绑定（"1"：绑定，"0"：解绑） |
| 8 | reqCode | String | 请求编号（同一请求重复提交使用同一编号，必填） |
| 9 | reqTime | String | 请求时间戳（格式: yyyy-MM-dd HH:mm:ss） |
| 10 | clientCode | String | 客户端编号 |
| 11 | tokenCode | String | 令牌编号 |
| 12 | needReqCode | String | 是否传请求号（1表示不需要传） |

<a id="opensdkbindmatparam"></a>
## OpenSdkBindMatParam

基线类：`robot.glory.tas.frame.msg.v3.api.param.BindMatParam`

| 项目 | 内容 |
| --- | --- |
| 字段总数 | 8 |
| 自身字段 | 3 个 |
| 继承来源 | `BaseParam` |

| # | 字段名 | 字段类型 | 解释 |
| --- | --- | --- | --- |
| 1 | podCode | String | 货架/容器编号 |
| 2 | materialLot | String | 物料批次（通过物料批次查找货架） |
| 3 | indBind | String | 是否绑定（"1"：绑定，"0"：解绑） |
| 4 | reqCode | String | 请求编号（同一请求重复提交使用同一编号，必填） |
| 5 | reqTime | String | 请求时间戳（格式: yyyy-MM-dd HH:mm:ss） |
| 6 | clientCode | String | 客户端编号 |
| 7 | tokenCode | String | 令牌编号 |
| 8 | needReqCode | String | 是否传请求号（1表示不需要传） |

<a id="opensdkbindsiteparam"></a>
## OpenSdkBindSiteParam

基线类：`robot.glory.tas.frame.msg.v3.api.param.BindSiteParam`

| 项目 | 内容 |
| --- | --- |
| 字段总数 | 10 |
| 自身字段 | 5 个 |
| 继承来源 | `BaseParam` |

| # | 字段名 | 字段类型 | 解释 |
| --- | --- | --- | --- |
| 1 | podCode | String | 货架/容器编号 |
| 2 | positionCode | String | 位置编号 |
| 3 | podDir | String | 货架方向（180/0/90/-90/1/360） |
| 4 | characterValue | String | 特征值 |
| 5 | indBind | String | 是否绑定（"1"：绑定，"0"：解绑） |
| 6 | reqCode | String | 请求编号（同一请求重复提交使用同一编号，必填） |
| 7 | reqTime | String | 请求时间戳（格式: yyyy-MM-dd HH:mm:ss） |
| 8 | clientCode | String | 客户端编号 |
| 9 | tokenCode | String | 令牌编号 |
| 10 | needReqCode | String | 是否传请求号（1表示不需要传） |

<a id="opensdkbinlockparam"></a>
<a id="param-opensdkbinlockparam"></a>
## OpenSdkBinLockParam

基线类：`robot.glory.tas.frame.model.fixresource.slot.msg.dto.param.BinLockParam`

| 项目 | 内容 |
| --- | --- |
| 字段总数 | 2 |
| 自身字段 | 2 个 |

| # | 字段名 | 类型 | 说明 |
| --- | --- | --- | --- |
| 1 | `headerParam` | OpenSdkHeaderParam | HTTP头部参数 |
| 2 | `data` | List&lt;[StgBinInfo](#opensdkbinlockparam-stgbininfo)&gt; | 仓位数据 |

<a id="opensdkbinlockparam-stgbininfo"></a>
### OpenSdkBinLockParam.StgBinInfo

| # | 字段名 | 类型 | 说明 |
| --- | --- | --- | --- |
| 1 | `stgBinCode` | String | 仓位编号 |
| 2 | `action` | String | 操作类型：1.冻结仓位；0.解冻仓位 |

<a id="opensdkbinlockparamv3"></a>
## OpenSdkBinLockParamV3

基线类：`robot.glory.tas.frame.msg.v3.api.param.BinLockParamV3`

| 项目 | 内容 |
| --- | --- |
| 字段总数 | 6 |
| 自身字段 | 1 个 |
| 继承来源 | `BaseParam` |

| # | 字段名 | 字段类型 | 解释 |
| --- | --- | --- | --- |
| 1 | data | List&lt;[StgBinInfo](#opensdkbinlockparam-stgbininfo)&gt; | 库位信息列表 |
| 2 | reqCode | String | 请求编号（同一请求重复提交使用同一编号，必填） |
| 3 | reqTime | String | 请求时间戳（格式: yyyy-MM-dd HH:mm:ss） |
| 4 | clientCode | String | 客户端编号 |
| 5 | tokenCode | String | 令牌编号 |
| 6 | needReqCode | String | 是否传请求号（1表示不需要传） |

<a id="opensdkbinlockparamv3-stgbininfo"></a>
### OpenSdkBinLockParamV3.StgBinInfo

| # | 字段名 | 类型 | 说明 |
| --- | --- | --- | --- |
| 1 | `stgBinCode` | String |  |
| 2 | `action` | String |  |

<a id="opensdkbinparam"></a>
<a id="param-opensdkbinparam"></a>
## OpenSdkBinParam

基线类：`robot.glory.cms.param.BinParam`

| 项目 | 内容 |
| --- | --- |
| 字段总数 | 41 |
| 继承来源 | `BaseParam`, `BinParam` |

| # | 字段名 | 类型 | 说明 |
| --- | --- | --- | --- |
| 1 | `likeFlag` | Boolean |  |
| 2 | `lockFlag` | Boolean |  |
| 3 | `rowNum` | Integer |  |
| 4 | `page` | [OpenSdkPageParameterDTO](dto.md#dto-opensdkpageparameterdto) |  |
| 5 | `langType` | String |  |
| 6 | `checkSort` | Boolean |  |
| 7 | `binCode` | String | 编号 |
| 8 | `binName` | String | 别名 |
| 9 | `binTypeCode` | String | 仓位类型 |
| 10 | `cooX` | Float | X坐标 |
| 11 | `cooY` | Float | Y坐标 |
| 12 | `mrtaSelect` | Integer | 算法挑选\* |
| 13 | `binTypeCodes` | `Collection<String>` | 仓位类型列表 |
| 14 | `binCodes` | `Collection<String>` | 仓位编号列表 |
| 15 | `binNames` | `Collection<String>` | 别名列表 |
| 16 | `storageCode` | String | 载具编号 |
| 17 | `storageType` | String | 载具类型 |
| 18 | `orgCode` | String | 组织编号 |
| 19 | `mapCode` | String | 电子地图编号 |
| 20 | `binCategory` | String | 电子地图编号 |
| 21 | `checkStatus` | String | 检测状态\* |
| 22 | `channelCode` | String | 通道号\* |
| 23 | `rowCount` | Integer | 行号 |
| 24 | `colCount` | Integer | 列号 |
| 25 | `level` | Integer | 层数\内层-2还是外层-1 |
| 26 | `atLeastRowCount` | Integer | 大于等于行号 |
| 27 | `greaterExceptionPutNum` | Integer | 异常重放次数大于\* |
| 28 | `storageCodes` | `Collection<String>` | 异常重放次数大于\* |
| 29 | `mapCodes` | `Collection<String>` | 异常重放次数大于\* |
| 30 | `orgCodes` | `Collection<String>` | 异常重放次数大于\* |
| 31 | `channelCodes` | `Collection<String>` | 异常重放次数大于\* |
| 32 | `binCategories` | `Collection<String>` | 异常重放次数大于\* |
| 33 | `cooXs` | `Collection<Float>` | X坐标集合 |
| 34 | `cooYs` | `Collection<Float>` | X坐标集合 |
| 35 | `upLeftCooX` | Float | 左上角X坐标 |
| 36 | `upLeftCooY` | Float | 左上角Y坐标 |
| 37 | `downRightCooX` | Float | 右下角X坐标 |
| 38 | `downRightCooY` | Float | 右下角Y坐标 |
| 39 | `dockingFlag` | Integer | 是否可用于(接驳,CTU,叉车业务场景)搬运对象 |
| 40 | `enableFlag` | Integer | 是否可用 1是可用， 0为不可用（用户） |
| 41 | `codeNameDifferent` | Boolean | 编号和名称不相同 |

<a id="opensdkbinrelationparam"></a>
<a id="param-opensdkbinrelationparam"></a>
## OpenSdkBinRelationParam

基线类：`robot.glory.cms.param.BinRelationParam`

| 项目 | 内容 |
| --- | --- |
| 字段总数 | 10 |
| 继承来源 | `BaseParam`, `BinRelationParam` |

| # | 字段名 | 类型 | 说明 |
| --- | --- | --- | --- |
| 1 | `likeFlag` | Boolean |  |
| 2 | `lockFlag` | Boolean |  |
| 3 | `rowNum` | Integer |  |
| 4 | `page` | [OpenSdkPageParameterDTO](dto.md#dto-opensdkpageparameterdto) |  |
| 5 | `langType` | String |  |
| 6 | `checkSort` | Boolean |  |
| 7 | `rootBinCode` | String |  |
| 8 | `binCode` | String |  |
| 9 | `parentBinCode` | String |  |
| 10 | `binCodeList` | `Collection<String>` |  |

<a id="opensdkbinstatusparam"></a>
<a id="param-opensdkbinstatusparam"></a>
## OpenSdkBinStatusParam

基线类：`robot.glory.tas.module.status.param.BinStatusParam`

| 项目 | 内容 |
| --- | --- |
| 字段总数 | 48 |
| 继承来源 | `BaseParam`, `BinStatusParam` |

| # | 字段名 | 类型 | 说明 |
| --- | --- | --- | --- |
| 1 | `likeFlag` | Boolean |  |
| 2 | `lockFlag` | Boolean |  |
| 3 | `rowNum` | Integer |  |
| 4 | `page` | [OpenSdkPageParameterDTO](dto.md#dto-opensdkpageparameterdto) |  |
| 5 | `langType` | String |  |
| 6 | `checkSort` | Boolean |  |
| 7 | `binCode` | String | 仓位CODE |
| 8 | `binName` | String | 仓位名称 |
| 9 | `carrierCode` | String | 搬运对象编号 |
| 10 | `carrierDir` | String | 当前记录的货架方向 |
| 11 | `carrierType` | String | 搬运对象类型 载具搬运对象 OR 普通搬运对象 |
| 12 | `carrierCategory` | String | 搬运对象子类型 货架、料箱、托盘、车、包裹等 |
| 13 | `temporaryCarrier` | Integer | 是否临时搬运对象 |
| 14 | `dataLabel` | String | 自定义数据标签 |
| 15 | `inCapacity` | Integer | 可入库容量 |
| 16 | `outCapacity` | Integer | 可出库容量 |
| 17 | `lockedOutCapacity` | Integer | 出库锁定容量 |
| 18 | `lockedInCapacity` | Integer | 入库锁定容量 |
| 19 | `indLock` | Integer | 锁定标记(0未锁定) |
| 20 | `lockSource` | String | 锁定源, 任务生成时锁定, 使用任务单号 |
| 21 | `subLockSource` | String | 锁定的子任务编呈 |
| 22 | `storageCode` | String | 所属载具编号 |
| 23 | `binCategory` | String | 仓位所属载具类型 |
| 24 | `updateTime` | OffsetDateTime | 更新日期 |
| 25 | `createUser` | String |  |
| 26 | `updateUser` | String |  |
| 27 | `mapCode` | String |  |
| 28 | `areaCode` | String |  |
| 29 | `dockingFlag` | Integer | 业务处理可使用的仓位(对应cms_bin中dockingFlag) |
| 30 | `rowCount` | Integer |  |
| 31 | `channelCode` | String | 通道编号 |
| 32 | `mrtaSelect` | Integer | 缓存仓位标识 |
| 33 | `enableFlag` | Integer |  |
| 34 | `noCarrierCode` | Boolean | 无载具号 |
| 35 | `noLockSource` | Boolean | 无锁定源 |
| 36 | `emptyFullStatus` | Integer | 空满仓状态 0-查询空仓 (carrierCode 为空), 1-查询满仓 (carrierCode 不为空) |
| 37 | `binCodes` | `Collection<String>` | *************Collection*************\*\*\*\*\*\* |
| 38 | `binNames` | `Collection<String>` | *************Collection*************\*\*\*\*\*\* |
| 39 | `mapCodes` | `Collection<String>` | *************Collection*************\*\*\*\*\*\* |
| 40 | `areaCodes` | `Collection<String>` | *************Collection*************\*\*\*\*\*\* |
| 41 | `carrierCodes` | `Collection<String>` | *************Collection*************\*\*\*\*\*\* |
| 42 | `lockSources` | `Collection<String>` | *************Collection*************\*\*\*\*\*\* |
| 43 | `storageCodes` | `Collection<String>` | *************Collection*************\*\*\*\*\*\* |
| 44 | `carrierTypes` | `Collection<String>` | *************Collection*************\*\*\*\*\*\* |
| 45 | `binCategories` | `Collection<String>` | 仓位所属载具类型 |
| 46 | `carrierCategorys` | `Collection<String>` | *************Collection*************\*\*\*\*\*\* |
| 47 | `channelCodes` | `Collection<String>` | *************Collection*************\*\*\*\*\*\* |
| 48 | `rowCounts` | `Collection<Integer>` | *************Collection*************\*\*\*\*\*\* |

<a id="opensdkbintypeparam"></a>
<a id="param-opensdkbintypeparam"></a>
## OpenSdkBinTypeParam

基线类：`robot.glory.cms.param.BinTypeParam`

| 项目 | 内容 |
| --- | --- |
| 字段总数 | 15 |
| 继承来源 | `BaseParam`, `BinTypeParam` |

| # | 字段名 | 类型 | 说明 |
| --- | --- | --- | --- |
| 1 | `likeFlag` | Boolean |  |
| 2 | `lockFlag` | Boolean |  |
| 3 | `rowNum` | Integer |  |
| 4 | `page` | [OpenSdkPageParameterDTO](dto.md#dto-opensdkpageparameterdto) |  |
| 5 | `langType` | String |  |
| 6 | `checkSort` | Boolean |  |
| 7 | `binTypeCode` | String | 仓位类型编号 |
| 8 | `binTypeName` | String | 仓位类型名称 |
| 9 | `orgCode` | String | 组织编号\* |
| 10 | `orgCodes` | `Collection<String>` | 组织编号\* |
| 11 | `binTypeCodes` | `Collection<String>` | 仓位类型编号列表 |
| 12 | `binTypeNames` | `Collection<String>` | 仓位类型名称列表 |
| 13 | `flexible` | String | 仓位类型名称列表 |
| 14 | `zoneCode` | String | 仓位类型名称列表 |
| 15 | `zoneCodes` | `Collection<String>` | 仓位类型名称列表 |

<a id="opensdkblockadeparam"></a>
<a id="param-opensdkblockadeparam"></a>
## OpenSdkBlockadeParam

基线类：`java.io.Serializable`

| 项目 | 内容 |
| --- | --- |
| 字段总数 | 12 |
| 自身字段 | 12 个 |

| # | 字段名 | 类型 | 说明 |
| --- | --- | --- | --- |
| 1 | `headerParam` | OpenSdkHeaderParam | HTTP头部参数 |
| 2 | `zoneCode` | String |  |
| 3 | `zoneCodes` | `List<String>` | 区域集合,内部使用 |
| 4 | `mapCode` | String |  |
| 5 | `invoke` | String |  |
| 6 | `pause` | String |  |
| 7 | `report` | String | 完成封锁区域并暂停区域内车后是否上报上层业务系统：1-上报 0-不上报（默认） |
| 8 | `safeBlock` | String |  |
| 9 | `remark` | String |  |
| 10 | `disableSite` | String |  |
| 11 | `enableSite` | String |  |
| 12 | `extra` | [Extra](#opensdkbanishparam-extra) | 自定义扩展字段 |

<a id="opensdkblockadeparam-extra"></a>
### OpenSdkBlockadeParam.Extra

| # | 字段名 | 类型 | 说明 |
| --- | --- | --- | --- |
| 1 | `posUpLeft` | OpenSdkEvacuationArea.PosUpLeft | 解锁不需要, 左上 |
| 2 | `posDownRight` | OpenSdkEvacuationArea.PosDownRight | 解锁不需要, 右下 |
| 3 | `values` | Map&lt;String, Object&gt; | 扩展字段值，通过MAP方式传入。 |

<a id="opensdkblockareaparam"></a>
## OpenSdkBlockAreaParam

基线类：`robot.glory.tas.frame.msg.v3.api.param.BlockAreaParam`

| 项目 | 内容 |
| --- | --- |
| 字段总数 | 11 |
| 自身字段 | 6 个 |
| 继承来源 | `BaseParam` |

| # | 字段名 | 字段类型 | 解释 |
| --- | --- | --- | --- |
| 1 | matterArea | String | 区域编号 |
| 2 | indBind | String | 是否封锁（"1"：封锁，"0"：解封） |
| 3 | pause | String | 调度到目标点之后是否暂停小车（1-是，0-否，默认0） |
| 4 | controlMod | String | 调度模式（-1:原区域锁定模式，0:调度到区域外，1:调度到区域外暂驻区，2:调度到指定区域） |
| 5 | targetArea | String | 目标区域（当controlMod=2时需要传该值） |
| 6 | noticeThird | String | 是否上报第三方（0-不上报，1-上报） |
| 7 | reqCode | String | 请求编号（同一请求重复提交使用同一编号，必填） |
| 8 | reqTime | String | 请求时间戳（格式: yyyy-MM-dd HH:mm:ss） |
| 9 | clientCode | String | 客户端编号 |
| 10 | tokenCode | String | 令牌编号 |
| 11 | needReqCode | String | 是否传请求号（1表示不需要传） |

<a id="opensdkcancelparam"></a>
<a id="param-opensdkcancelparam"></a>
## OpenSdkCancelParam

基线类：`java.io.Serializable`

| 项目 | 内容 |
| --- | --- |
| 字段总数 | 10 |
| 自身字段 | 10 个 |

| # | 字段名 | 类型 | 说明 |
| --- | --- | --- | --- |
| 1 | `headerParam` | OpenSdkHeaderParam | HTTP头部参数 |
| 2 | `robotTaskCode` | String | 任务流程键编号，全局维一 |
| 3 | `cancelType` | String | 任务取消类型<br>取消（原软取消）<br>CANCEL<br>人工介入（原硬取消）<br>DROP |
| 4 | `carrierCode` | String | 回库的载具编号 |
| 5 | `robotCode` | String | 小车编号 |
| 6 | `reason` | String | 取消原因 |
| 7 | `returnTaskType` | String | 软取消的回库任务类型，任务取消类型是软取消时必填。<br>潜伏、叉车、CTU系统初始化了PF-TASK-CANCEL-RETURN流程，如无特殊需要，使用该流程即可。<br>如有特殊需求，也可自行配置其他的软取消回库流程。 |
| 8 | `targetRoute` | [OpenSdkTargetRoute](info.md#info-opensdktargetroute) | 执行任务的下一个目标位置。 |
| 9 | `extra` | [OpenSdkExtra](info.md#info-opensdkextra) | 自定义扩展字段 |
| 10 | `returnTaskCarrierList` | List&lt;[ReturnTaskCarrier](#opensdkcancelparam-returntaskcarrier)&gt; | 记录已经成功生成回库任务的 回库任务链编号 和 载具编号 |

<a id="opensdkcancelparam-returntaskcarrier"></a>
### OpenSdkCancelParam.ReturnTaskCarrier

| # | 字段名 | 类型 | 说明 |
| --- | --- | --- | --- |
| 1 | `returnTaskChainCode` | String | 生成的回库任务的任务链编号 |
| 2 | `carrierCode` | String | 载具编号 |

<a id="opensdkcanceltaskparam"></a>
## OpenSdkCancelTaskParam

基线类：`robot.glory.tas.frame.msg.v3.api.param.CancelTaskParam`

| 项目 | 内容 |
| --- | --- |
| 字段总数 | 12 |
| 自身字段 | 4 个 |
| 继承来源 | `BaseParam`, `OpenSdkAbstractParam` |

| # | 字段名 | 字段类型 | 解释 |
| --- | --- | --- | --- |
| 1 | taskCode | String | 任务单号（上一个接口返回的任务单号，继续执行时与用户呼叫编号两者填一个） |
| 2 | agvCode | String | AGV编号（机器人ID号，一般由调度系统指定，1-99999999） |
| 3 | forceCancel | String | 强制取消标志位（"1"：软取消，"0"或不填：强制取消/立即打断并原地放下） |
| 4 | matterArea | String | 区域编号 |
| 5 | interfaceName | String | 接口名称 |
| 6 | mapCode | String | 地图编号 |
| 7 | mapShortName | String | 地图简称 |
| 8 | reqCode | String | 请求编号（同一请求重复提交使用同一编号，必填） |
| 9 | reqTime | String | 请求时间戳（格式: yyyy-MM-dd HH:mm:ss） |
| 10 | clientCode | String | 客户端编号 |
| 11 | tokenCode | String | 令牌编号 |
| 12 | needReqCode | String | 是否传请求号（1表示不需要传） |

<a id="opensdkcarrierbindparam"></a>
## OpenSdkCarrierBindParam

<a id="param-opensdkcarrierbindparam"></a>

基线类：`java.io.Serializable`

| 项目 | 内容 |
| --- | --- |
| 字段总数 | 5 |
| 自身字段 | 5 个 |

| # | 字段名 | 类型 | 说明 |
| --- | --- | --- | --- |
| 1 | `headerParam` | OpenSdkHeaderParam | HTTP头部参数 |
| 2 | `carrierCode` | String | 载具编号 |
| 3 | `siteCode` | String | 站点编号 |
| 4 | `carrierDir` | Integer | 载具方向 |
| 5 | `extra` | [OpenSdkExtra](info.md#info-opensdkextra) | 自定义扩展字段 |

<a id="opensdkcarrierlockparam"></a>
<a id="param-opensdkcarrierlockparam"></a>
## OpenSdkCarrierLockParam

基线类：`java.io.Serializable`

| 项目 | 内容 |
| --- | --- |
| 字段总数 | 4 |
| 自身字段 | 4 个 |

| # | 字段名 | 类型 | 说明 |
| --- | --- | --- | --- |
| 1 | `headerParam` | OpenSdkHeaderParam | HTTP头部参数 |
| 2 | `carrierCode` | String | 载具编号 |
| 3 | `invoke` | String | 载具禁用启用的变更<br>LOCK: 禁用<br>UNLOCK: 启用 |
| 4 | `extra` | [OpenSdkExtra](info.md#info-opensdkextra) | 自定义扩展字段 |

<a id="opensdkcarrierparam"></a>
<a id="param-opensdkcarrierparam"></a>
## OpenSdkCarrierParam

基线类：`robot.glory.cms.param.CarrierParam`

| 项目 | 内容 |
| --- | --- |
| 字段总数 | 23 |
| 继承来源 | `BaseParam`, `CarrierParam` |

| # | 字段名 | 类型 | 说明 |
| --- | --- | --- | --- |
| 1 | `likeFlag` | Boolean |  |
| 2 | `lockFlag` | Boolean |  |
| 3 | `rowNum` | Integer |  |
| 4 | `page` | [OpenSdkPageParameterDTO](dto.md#dto-opensdkpageparameterdto) |  |
| 5 | `langType` | String |  |
| 6 | `checkSort` | Boolean |  |
| 7 | `carrierCode` | String | 编号 |
| 8 | `carrierName` | String | 载具名称 |
| 9 | `carrierTypeCode` | String | 载具类型编号 |
| 10 | `carrierTypeCodes` | `Collection<String>` | 载具类型编号列表 |
| 11 | `carrierCategory` | String | 载具种类 |
| 12 | `mapCode` | String | 电子地图编号 |
| 13 | `initAreaCode` | String | 库区编号 |
| 14 | `initAreaCodes` | `Collection<String>` | 库区编号列表 |
| 15 | `enableFlag` | Integer | 是否可用 1是可用， 0为不可用（用户） |
| 16 | `orgCode` | String | 组织编号\* |
| 17 | `orgCodes` | `Collection<String>` | 组织编号\* |
| 18 | `carrierCategorys` | `Collection<String>` | 载具种类列表 |
| 19 | `carrierCodes` | `Collection<String>` | 编号列表 |
| 20 | `carrierNames` | `Collection<String>` | 名称列表 |
| 21 | `limit` | Integer | 名称列表 |
| 22 | `dockingFlag` | Integer | 是否可接驳\* |
| 23 | `onlyPod` | boolean | 是否只查货架，获取仓位列表使用，表明是查询货架还是存储架\* |

<a id="opensdkcarrierqueryparam"></a>
<a id="param-opensdkcarrierqueryparam"></a>
## OpenSdkCarrierQueryParam

基线类：`robot.glory.tas.frame.model.item.msg.gbt.query.dto.param.CarrierQueryParam`

| 项目 | 内容 |
| --- | --- |
| 字段总数 | 2 |

| # | 字段名 | 类型 | 说明 |
| --- | --- | --- | --- |
| 1 | `headerParam` | OpenSdkHeaderParam | HTTP头部参数 |
| 2 | `carrierCode` | String | 载具编号 |

<a id="opensdkcarrierstatusparam"></a>
<a id="param-opensdkcarrierstatusparam"></a>
## OpenSdkCarrierStatusParam

基线类：`robot.glory.tas.module.status.param.CarrierStatusParam`

| 项目 | 内容 |
| --- | --- |
| 字段总数 | 35 |
| 继承来源 | `BaseParam`, `CarrierStatusParam` |

| # | 字段名 | 类型 | 说明 |
| --- | --- | --- | --- |
| 1 | `likeFlag` | Boolean |  |
| 2 | `lockFlag` | Boolean |  |
| 3 | `rowNum` | Integer |  |
| 4 | `page` | [OpenSdkPageParameterDTO](dto.md#dto-opensdkpageparameterdto) |  |
| 5 | `langType` | String |  |
| 6 | `checkSort` | Boolean |  |
| 7 | `carrierCode` | String | 货架编号 |
| 8 | `carrierName` | String | 货架名称 |
| 9 | `carrierTypeCode` | String | 原字段 \* |
| 10 | `carrierType` | String | 原字段 \* |
| 11 | `carrierCategory` | String | 搬运对象子类型 货架、料箱、托盘、车、包裹等 |
| 12 | `lockSource` | String | 货架锁定源 |
| 13 | `executeStatus` | String | 执行状态：空闲\|已分配任务\|已举升\|在途\|占用状态 |
| 14 | `efStatus` | Integer | 空满状态 |
| 15 | `interrupt` | Integer | 空满状态 |
| 16 | `liftStatus` | Integer | 是否被举升状态， 1:是， 0：否 |
| 17 | `preSlotCode` | String | 上一个存储单元编号 |
| 18 | `preSlotCategory` | String | 上一个存储单元类型 |
| 19 | `slotCode` | String | 当前存储单元编号 |
| 20 | `slotCategory` | String | 存储单元类型 BIN or SITE |
| 21 | `subLockSource` | String | 子任务锁定源 |
| 22 | `rcsLockSource` | String | 子任务锁定源 |
| 23 | `updateTime` | OffsetDateTime | 子任务锁定源 |
| 24 | `createUser` | String | 子任务锁定源 |
| 25 | `updateUser` | String | 子任务锁定源 |
| 26 | `mapCode` | String | 子任务锁定源 |
| 27 | `dataLabel` | String | 自定义数据标签 |
| 28 | `carrierCategoryList` | `List<String>` | 自定义数据标签 |
| 29 | `carrierCodes` | `Collection<String>` | *************Collection*************\*\*\*\*\*\* |
| 30 | `carrierNames` | `Collection<String>` | *************Collection*************\*\*\*\*\*\* |
| 31 | `carrierTypes` | `Collection<String>` | *************Collection*************\*\*\*\*\*\* |
| 32 | `mapCodes` | `Collection<String>` | *************Collection*************\*\*\*\*\*\* |
| 33 | `executeStatusList` | `Collection<String>` | *************Collection*************\*\*\*\*\*\* |
| 34 | `slotCodes` | `Collection<String>` | *************Collection*************\*\*\*\*\*\* |
| 35 | `lockSources` | `Collection<String>` | *************Collection*************\*\*\*\*\*\* |

<a id="opensdkcarriertaskparam"></a>
<a id="param-opensdkcarriertaskparam"></a>
## OpenSdkCarrierTaskParam

基线类：`robot.glory.tas.module.task.param.CarrierTaskParam`

| 项目 | 内容 |
| --- | --- |
| 字段总数 | 21 |
| 继承来源 | `BaseParam`, `CarrierTaskParam` |

| # | 字段名 | 类型 | 说明 |
| --- | --- | --- | --- |
| 1 | `likeFlag` | Boolean |  |
| 2 | `lockFlag` | Boolean |  |
| 3 | `rowNum` | Integer |  |
| 4 | `page` | [OpenSdkPageParameterDTO](dto.md#dto-opensdkpageparameterdto) |  |
| 5 | `langType` | String |  |
| 6 | `checkSort` | Boolean |  |
| 7 | `carrierTaskCode` | String | 载具任务编号，UUID |
| 8 | `carrierCode` | String | 搬运的搬运对象，可以是载具，也可以是货物(CAR\包裹) |
| 9 | `carrierType` | String | 搬运对象类型(载具 或者 普通) |
| 10 | `carrierCategory` | String | 如果是载具, 子类型为(货架、托盘、料箱)，如果为普通，子类型为(CAR，包裹) |
| 11 | `carrierEndDir` | String | 搬运对象终点搬运方向 |
| 12 | `taskChainCode` | String | 任务链编号, 对应流程实例编号 |
| 13 | `taskChainType` | String | 任务链类型，对应流程定义编号 |
| 14 | `businessKey` | String | 业务编号，对应流程实例的业务键，与流程实例编号一一对应 |
| 15 | `endMapCode` | String | 终点地图编号 |
| 16 | `endSlotCode` | String | 终点站点编号 |
| 17 | `endSlotCategory` | String | 终点槽类型(slot or bin) |
| 18 | `notEndMapCodes` | `List<String>` | 终点地图编号 |
| 19 | `updateTime` | OffsetDateTime |  |
| 20 | `createUser` | String |  |
| 21 | `updateUser` | String |  |

<a id="opensdkcarriertypeinfoparam"></a>
<a id="param-opensdkcarriertypeinfoparam"></a>
## OpenSdkCarrierTypeInfoParam

基线类：`robot.glory.cms.param.CarrierTypeInfoParam`

| 项目 | 内容 |
| --- | --- |
| 字段总数 | 14 |
| 继承来源 | `BaseParam`, `CarrierTypeInfoParam` |

| # | 字段名 | 类型 | 说明 |
| --- | --- | --- | --- |
| 1 | `likeFlag` | Boolean |  |
| 2 | `lockFlag` | Boolean |  |
| 3 | `rowNum` | Integer |  |
| 4 | `page` | [OpenSdkPageParameterDTO](dto.md#dto-opensdkpageparameterdto) |  |
| 5 | `langType` | String |  |
| 6 | `checkSort` | Boolean |  |
| 7 | `id` | String | ID |
| 8 | `carrierTypeInfoName` | String | 载具结构名称 |
| 9 | `carrierCategory` | String | 载具种类 |
| 10 | `carrierCategorys` | `Collection<String>` | 载具种类列表 |
| 11 | `ids` | `Collection<String>` | ID列表 |
| 12 | `carrierTypeInfoNames` | `Collection<String>` | 载具结构名称列表 |
| 13 | `orgCode` | String | 组织编号\* |
| 14 | `orgCodes` | `Collection<String>` | 组织编号\* |

<a id="opensdkcarriertypeparam"></a>
<a id="param-opensdkcarriertypeparam"></a>
## OpenSdkCarrierTypeParam

基线类：`robot.glory.cms.param.CarrierTypeParam`

| 项目 | 内容 |
| --- | --- |
| 字段总数 | 18 |
| 继承来源 | `BaseParam`, `CarrierTypeParam` |

| # | 字段名 | 类型 | 说明 |
| --- | --- | --- | --- |
| 1 | `likeFlag` | Boolean |  |
| 2 | `lockFlag` | Boolean |  |
| 3 | `rowNum` | Integer |  |
| 4 | `page` | [OpenSdkPageParameterDTO](dto.md#dto-opensdkpageparameterdto) |  |
| 5 | `langType` | String |  |
| 6 | `checkSort` | Boolean |  |
| 7 | `carrierTypeCode` | String | 编号 |
| 8 | `carrierTypeName` | String | 名称 |
| 9 | `carrierTypeCodes` | `Collection<String>` | 编号列表 |
| 10 | `carrierTypeNames` | `Collection<String>` | 名称列表 |
| 11 | `carrierTypeInfoId` | String | 载具结构编号 |
| 12 | `carrierTypeInfoIds` | `Collection<String>` | 载具结构编号列表 |
| 13 | `carrierCategory` | String | 载具种类 |
| 14 | `carrierCategorys` | `Collection<String>` | 载具种类列表 |
| 15 | `orgCode` | String | 组织编号 |
| 16 | `orgCodes` | `Collection<String>` | 组织编号 |
| 17 | `zoneCode` | String | 组织编号 |
| 18 | `zoneCodes` | `Collection<String>` | 组织编号 |

<a id="opensdkcarrierunbindparam"></a>
<a id="param-opensdkcarrierunbindparam"></a>
## OpenSdkCarrierUnBindParam

基线类：`java.io.Serializable`

| 项目 | 内容 |
| --- | --- |
| 字段总数 | 4 |
| 自身字段 | 4 个 |

| # | 字段名 | 类型 | 说明 |
| --- | --- | --- | --- |
| 1 | `headerParam` | OpenSdkHeaderParam | HTTP头部参数 |
| 2 | `carrierCode` | String | 载具编号 |
| 3 | `siteCode` | String | 站点编号 |
| 4 | `extra` | [OpenSdkExtra](info.md#info-opensdkextra) | 自定义扩展字段 |

<a id="opensdkchannelparam"></a>
<a id="param-opensdkchannelparam"></a>
## OpenSdkChannelParam

基线类：`robot.glory.cms.param.ChannelParam`

| 项目 | 内容 |
| --- | --- |
| 字段总数 | 17 |
| 继承来源 | `BaseParam`, `ChannelParam` |

| # | 字段名 | 类型 | 说明 |
| --- | --- | --- | --- |
| 1 | `likeFlag` | Boolean |  |
| 2 | `lockFlag` | Boolean |  |
| 3 | `rowNum` | Integer |  |
| 4 | `page` | [OpenSdkPageParameterDTO](dto.md#dto-opensdkpageparameterdto) |  |
| 5 | `langType` | String |  |
| 6 | `checkSort` | Boolean |  |
| 7 | `code` | String | 编号 |
| 8 | `name` | String | 名称 |
| 9 | `orgCode` | String | 组织编号 |
| 10 | `mapCode` | String | 所属地图 |
| 11 | `maxDistance` | Integer |  |
| 12 | `channelMode` | String |  |
| 13 | `autoGenArea` | Boolean | 推荐通道使用：是否生成车数管控区(兼容440,440默认生成车数管控区) |
| 14 | `amrCategoryDetail` | String | 推荐通道使用：车数管控区的AMR类型车数配置 |
| 15 | `maxAmrNum` | String | 推荐通道使用：区域总车数 |
| 16 | `codes` | `Collection<String>` | 推荐通道使用：区域总车数 |
| 17 | `orgCodes` | `Collection<String>` | 推荐通道使用：区域总车数 |

<a id="opensdkchargestrategyparam"></a>
<a id="param-opensdkchargestrategyparam"></a>
## OpenSdkChargeStrategyParam

基线类：`robot.glory.cms.param.ChargeStrategyParam`

| 项目 | 内容 |
| --- | --- |
| 字段总数 | 22 |
| 继承来源 | `BaseParam`, `ChargeStrategyParam` |

| # | 字段名 | 类型 | 说明 |
| --- | --- | --- | --- |
| 1 | `likeFlag` | Boolean |  |
| 2 | `lockFlag` | Boolean |  |
| 3 | `rowNum` | Integer |  |
| 4 | `page` | [OpenSdkPageParameterDTO](dto.md#dto-opensdkpageparameterdto) |  |
| 5 | `langType` | String |  |
| 6 | `checkSort` | Boolean |  |
| 7 | `strategyCode` | String | 编号 |
| 8 | `mapCode` | String | 地图编号 |
| 9 | `orgCode` | String | 组织编号 |
| 10 | `enableFlag` | Integer | 是否启用(1:启用, 0:禁用) |
| 11 | `strategyType` | String | 策略类型 |
| 12 | `chargeMapCode` | String | 充电地图编号 |
| 13 | `priority` | Integer | 挑选优先级 |
| 14 | `startTime` | String | 开始时间 |
| 15 | `endTime` | String | 结束时间 |
| 16 | `strategyCodes` | `Collection<String>` |  |
| 17 | `mapCodes` | `Collection<String>` |  |
| 18 | `chargeMapCodes` | `Collection<String>` |  |
| 19 | `strategyTypes` | `Collection<String>` |  |
| 20 | `ids` | `Collection<String>` |  |
| 21 | `orgCodes` | `Collection<String>` |  |
| 22 | `limit` | Integer |  |

<a id="opensdkclearroadwayparam"></a>
## OpenSdkClearRoadWayParam

基线类：`robot.glory.tas.frame.msg.v3.api.param.ClearRoadWayParam`

| 项目 | 内容 |
| --- | --- |
| 字段总数 | 6 |
| 自身字段 | 1 个 |
| 继承来源 | `BaseParam` |

| # | 字段名 | 类型 | 说明 |
| --- | --- | --- | --- |
| 1 | `roadWayCode` | String | 巷道编号 |
| 2 | reqCode | String | 请求编号（同一请求重复提交使用同一编号，必填） |
| 3 | reqTime | String | 请求时间戳（格式: yyyy-MM-dd HH:mm:ss） |
| 4 | clientCode | String | 客户端编号 |
| 5 | tokenCode | String | 令牌编号 |
| 6 | needReqCode | String | 是否传请求号（1表示不需要传） |

<a id="opensdkclearstackparam"></a>
<a id="param-opensdkclearstackparam"></a>
## OpenSdkClearStackParam

基线类：`robot.glory.tas.frame.model.fixresource.slot.msg.dto.param.ClearStackParam`

| 项目 | 内容 |
| --- | --- |
| 字段总数 | 2 |

| # | 字段名 | 类型 | 说明 |
| --- | --- | --- | --- |
| 1 | `headerParam` | OpenSdkHeaderParam | HTTP头部参数 |
| 2 | `stackCodes` | String | 巷道编号 |

<a id="opensdkcontinueparam"></a>
<a id="param-opensdkcontinueparam"></a>
## OpenSdkContinueParam

基线类：`java.io.Serializable`

| 项目 | 内容 |
| --- | --- |
| 字段总数 | 6 |
| 自身字段 | 6 个 |

| # | 字段名 | 类型 | 说明 |
| --- | --- | --- | --- |
| 1 | `headerParam` | OpenSdkHeaderParam | HTTP头部参数 |
| 2 | `robotTaskCode` | String | 任务流程键编号，全局维一 |
| 3 | `triggerType` | String | 触发类型：<br>SITE 站点编号触发<br>CARRIER 载具编号触发<br>ROBOT 车号触发<br>TASK 任务链编号触发 |
| 4 | `triggerCode` | String | 与triggerType对应的触发编号 |
| 5 | `targetRoute` | [OpenSdkTargetRoute](info.md#info-opensdktargetroute) | 执行任务的下一个目标位置 |
| 6 | `extra` | [OpenSdkExtra](info.md#info-opensdkextra) | 自定义扩展字段 |

<a id="opensdkcontinuetaskparam"></a>
## OpenSdkContinueTaskParam

基线类：`robot.glory.tas.frame.msg.v3.api.param.ContinueTaskParam`

| 项目 | 内容 |
| --- | --- |
| 字段总数 | 11 |
| 自身字段 | 6 个 |
| 继承来源 | `BaseParam` |

| # | 字段名 | 字段类型 | 解释 |
| --- | --- | --- | --- |
| 1 | wbCode | String | 工位编号（新接口中使用，兼容旧接口） |
| 2 | podCode | String | 货架/容器编号 |
| 3 | agvCode | String | AGV编号（机器人ID号，一般由调度系统指定） |
| 4 | taskCode | String | 任务单号 |
| 5 | taskSeq | String | 子任务执行顺序 |
| 6 | nextPositionCode | [OpenSdkPositionCode](#param-opensdkpositioncode) | 下一个位置信息 |
| 7 | reqCode | String | 请求编号（同一请求重复提交使用同一编号，必填） |
| 8 | reqTime | String | 请求时间戳（格式: yyyy-MM-dd HH:mm:ss） |
| 9 | clientCode | String | 客户端编号 |
| 10 | tokenCode | String | 令牌编号 |
| 11 | needReqCode | String | 是否传请求号（1表示不需要传） |

<a id="opensdkcrossmaptaskparam"></a>
<a id="param-opensdkcrossmaptaskparam"></a>
## OpenSdkCrossMapTaskParam

基线类：`robot.glory.tas.module.task.param.CrossMapTaskParam`

| 项目 | 内容 |
| --- | --- |
| 字段总数 | 27 |
| 继承来源 | `BaseParam`, `CrossMapTaskParam` |

| # | 字段名 | 类型 | 说明 |
| --- | --- | --- | --- |
| 1 | `likeFlag` | Boolean |  |
| 2 | `lockFlag` | Boolean |  |
| 3 | `rowNum` | Integer |  |
| 4 | `page` | [OpenSdkPageParameterDTO](dto.md#dto-opensdkpageparameterdto) |  |
| 5 | `langType` | String |  |
| 6 | `checkSort` | Boolean |  |
| 7 | `crossMapTaskCode` | String | 跨地图任务编号 |
| 8 | `mapLinkType` | String | 跨地图类型 |
| 9 | `mapLinkCode` | String | 跨地图编号 |
| 10 | `carrierCode` | String | 载具编号 |
| 11 | `startFloor` | Integer | 起始楼层(门) |
| 12 | `endFloor` | Integer | 目标楼层(门) |
| 13 | `startMapCode` | String | 起始地图编号 |
| 14 | `endMapCode` | String | 目标地图编号 |
| 15 | `startWaitSiteCode` | String | 起始等待点 |
| 16 | `endWaitSiteCode` | String | 目标等待点 |
| 17 | `taskStatus` | String | 任务状态 |
| 18 | `taskChainCode` | String | 任务链编号, 对应流程实例编号 |
| 19 | `taskChainCodes` | `Collection<String>` | 任务链编号, 对应流程实例编号列表 |
| 20 | `taskChainType` | String | 任务链类型，对应流程定义编号 |
| 21 | `businessKey` | String | 业务编号，对应流程实例的业务键，与流程实例编号一一对应 |
| 22 | `notTaskChainCodes` | `Collection<String>` | 排除的子任务编号集合 |
| 23 | `taskStatusList` | `Collection<String>` | 排除的任务状态 |
| 24 | `updateTime` | OffsetDateTime | 排除的任务状态 |
| 25 | `createUser` | String | 排除的任务状态 |
| 26 | `updateUser` | String | 排除的任务状态 |
| 27 | `mapLinkCodes` | `Collection<String>` | 排除的任务状态 |

<a id="opensdkelcmapparam"></a>
<a id="param-opensdkelcmapparam"></a>
## OpenSdkElcMapParam

基线类：`robot.glory.cms.param.ElcMapParam`

| 项目 | 内容 |
| --- | --- |
| 字段总数 | 11 |
| 继承来源 | `BaseParam`, `ElcMapParam` |

| # | 字段名 | 类型 | 说明 |
| --- | --- | --- | --- |
| 1 | `likeFlag` | Boolean |  |
| 2 | `lockFlag` | Boolean |  |
| 3 | `rowNum` | Integer |  |
| 4 | `page` | [OpenSdkPageParameterDTO](dto.md#dto-opensdkpageparameterdto) |  |
| 5 | `langType` | String |  |
| 6 | `checkSort` | Boolean |  |
| 7 | `mapCode` | String | 地图编号 |
| 8 | `mapName` | String | 地图名称 |
| 9 | `orgCode` | String | 组织编号 |
| 10 | `mapCodes` | `Collection<String>` |  |
| 11 | `orgCodes` | `Collection<String>` |  |

<a id="opensdkeqpinfoparam"></a>
<a id="param-opensdkeqpinfoparam"></a>
## OpenSdkEqpInfoParam

基线类：`robot.glory.cms.param.EqpInfoParam`

| 项目 | 内容 |
| --- | --- |
| 字段总数 | 25 |
| 继承来源 | `BaseParam`, `EqpInfoParam` |

| # | 字段名 | 类型 | 说明 |
| --- | --- | --- | --- |
| 1 | `likeFlag` | Boolean |  |
| 2 | `lockFlag` | Boolean |  |
| 3 | `rowNum` | Integer |  |
| 4 | `page` | [OpenSdkPageParameterDTO](dto.md#dto-opensdkpageparameterdto) |  |
| 5 | `langType` | String |  |
| 6 | `checkSort` | Boolean |  |
| 7 | `eqpCode` | String | 外设编号 |
| 8 | `eqpName` | String | 外设名称 |
| 9 | `eqpType` | String | 外设类型(详见EqpTypeEnum) |
| 10 | `mapCode` | String | 地图编号 |
| 11 | `enableFlag` | String | 是否启用 |
| 12 | `siteCode` | String | 站点编号 |
| 13 | `wcsCode` | String | WCS编号 |
| 14 | `protocol` | String | 通信方式 |
| 15 | `binCode` | String | 外设仓位编号 |
| 16 | `eqpTypes` | `Collection<String>` | 外设类型集合 |
| 17 | `notInEqpTypes` | `Collection<String>` | 外设类型集合 |
| 18 | `eqpCodes` | `Collection<String>` | 外设类型集合 |
| 19 | `eqpNames` | `Collection<String>` | 外设类型集合 |
| 20 | `wcsCodes` | `Collection<String>` | 外设类型集合 |
| 21 | `orgCode` | String | 外设类型集合 组织编号 |
| 22 | `orgCodes` | `Collection<String>` | 外设类型集合 |
| 23 | `binCodes` | `Collection<String>` | 外设类型集合 |
| 24 | `limit` | Integer | 外设类型集合 |
| 25 | `acquireStatus` | Integer | 外设类型集合 |

<a id="opensdkeqptnotifyparam"></a>
<a id="param-opensdkeqptnotifyparam"></a>
## OpenSdkEqptNotifyParam

基线类：`robot.glory.tas.frame.model.common.dto.param.BpmnParam`

| 项目 | 内容 |
| --- | --- |
| 字段总数 | 9 |
| 自身字段 | 9 个 |

| # | 字段名 | 类型 | 说明 |
| --- | --- | --- | --- |
| 1 | `headerParam` | OpenSdkHeaderParam | HTTP头部参数 |
| 2 | `eqptCode` | String | 设备编号 |
| 3 | `taskCode` | String | 任务编号 |
| 4 | `robotTaskCode` | String | 任务编号 |
| 5 | `actionStatus` | String | 执行状态 |
| 6 | `siteCode` | String |  |
| 7 | `waitPoint` | String |  |
| 8 | `carrierInfo` | List&lt;[OpenSdkCarrierInfo](info.md#info-opensdkcarrierinfo)&gt; | 载具的信息，包含载具编号、层号。 |
| 9 | `extra` | Map&lt;String, Object&gt; | 自定义扩展字段 |

<a id="opensdkfieldextparam"></a>
<a id="param-opensdkfieldextparam"></a>
## OpenSdkFieldExtParam

基线类：`robot.glory.cms.param.FieldExtParam`

| 项目 | 内容 |
| --- | --- |
| 字段总数 | 14 |
| 继承来源 | `BaseParam`, `FieldExtParam` |

| # | 字段名 | 类型 | 说明 |
| --- | --- | --- | --- |
| 1 | `likeFlag` | Boolean |  |
| 2 | `lockFlag` | Boolean |  |
| 3 | `rowNum` | Integer |  |
| 4 | `page` | [OpenSdkPageParameterDTO](dto.md#dto-opensdkpageparameterdto) |  |
| 5 | `langType` | String |  |
| 6 | `checkSort` | Boolean |  |
| 7 | `fieldCode` | String | 扩展字段编号 |
| 8 | `fieldDisplayName` | String | 显示名称 |
| 9 | `fieldName` | String | 扩展字段名称 |
| 10 | `tableName` | String | 表名 |
| 11 | `enableFlag` | Integer | 是否启用 |
| 12 | `fieldCodes` | `Collection<String>` |  |
| 13 | `fieldNames` | `Collection<String>` |  |
| 14 | `fieldDisplayNames` | `Collection<String>` |  |

<a id="opensdkfieldextvalueparam"></a>
<a id="param-opensdkfieldextvalueparam"></a>
## OpenSdkFieldExtValueParam

基线类：`robot.glory.cms.param.FieldExtValueParam`

| 项目 | 内容 |
| --- | --- |
| 字段总数 | 14 |
| 继承来源 | `BaseParam`, `FieldExtValueParam` |

| # | 字段名 | 类型 | 说明 |
| --- | --- | --- | --- |
| 1 | `likeFlag` | Boolean |  |
| 2 | `lockFlag` | Boolean |  |
| 3 | `rowNum` | Integer |  |
| 4 | `page` | [OpenSdkPageParameterDTO](dto.md#dto-opensdkpageparameterdto) |  |
| 5 | `langType` | String |  |
| 6 | `checkSort` | Boolean |  |
| 7 | `extFieldName` | String | 扩展字段名称 |
| 8 | `extFieldValue` | String | 扩展字段值 |
| 9 | `tableName` | String | 表名 |
| 10 | `keyId` | String | 唯一键ID |
| 11 | `extFieldNames` | `Collection<String>` |  |
| 12 | `mapCode` | String |  |
| 13 | `keyIds` | `Collection<String>` | 唯一键ID列表 |
| 14 | `mapCodes` | `Collection<String>` | 唯一键ID列表 |

<a id="opensdkfindamrparam"></a>
<a id="param-opensdkfindamrparam"></a>
## OpenSdkFindAmrParam

基线类：`robot.glory.tas.frame.model.robot.param.FindAmrParam`

| 项目 | 内容 |
| --- | --- |
| 字段总数 | 15 |
| 自身字段 | 15 个 |

| # | 字段名 | 类型 | 说明 |
| --- | --- | --- | --- |
| 1 | `amrCategory` | String | AMR系列 |
| 2 | `targetRoute` | [OpenSdkTargetRoute](info.md#info-opensdktargetroute) | 目标路径 |
| 3 | `submitParam` | [OpenSdkSubmitParam](#param-opensdksubmitparam) | 生成任务国标接口参数 |
| 4 | `carrierRobotTypes` | `Set<String>` | 搬运对象对应的车型 |
| 5 | `slotRobotTypes` | `Set<String>` | 存储对象对应的车型 |
| 6 | `amrGetWay` | String | AMR编号获取方式 AmrGetWayEnum |
| 7 | `amrTypeGetWay` | String | 车型获取方式 |
| 8 | `amrTypeValue` | String | 车型值 |
| 9 | `mapCode` | String | 地图编号 |
| 10 | `robotTypes` | `Set<String>` | 输入的车型, 以逗号隔开, 拆解成list |
| 11 | `robotCodes` | `Set<String>` | 输入的AMR编号, 以逗号隔开, 拆解成list |
| 12 | `usePreAmr` | Integer | 是否直接使用前序输出车型 |
| 13 | `carrierCode` | String | 载具编号 |
| 14 | `multiAmrCategoryThrow` | Boolean | 多车型报异常, 为空时报异常。 |
| 15 | `robotTypePriorities` | Map&lt;String, Object&gt; | 车型优先级关系 |

<a id="opensdkfindliftbystrategyparam"></a>
<a id="param-opensdkfindliftbystrategyparam"></a>
## OpenSdkFindLiftByStrategyParam

基线类：`robot.glory.tas.module.strategy.param.FindLiftByStrategyParam`

| 项目 | 内容 |
| --- | --- |
| 字段总数 | 31 |
| 继承来源 | `FindLineByStrategyBaseParam`, `FindLiftByStrategyParam` |

| # | 字段名 | 类型 | 说明 |
| --- | --- | --- | --- |
| 1 | `startCooX` | Float | 起始站点X坐标 |
| 2 | `startCooY` | Float | 起始站点Y坐标 |
| 3 | `startMapCode` | String | 起始地图编号 |
| 4 | `startAreaCode` | String | 起始区域编号 |
| 5 | `startSlotCode` | String | 起始存储对象编号 |
| 6 | `startSlotCategory` | String | 起始存储对象种类 |
| 7 | `carrierType` | String | 起点搬运对象。 |
| 8 | `endMapCode` | String | 目标地图编号 |
| 9 | `endAreaCode` | String | 目标区域编号 |
| 10 | `endSlotCode` | String | 目标存储对象编号 |
| 11 | `endSlotCategory` | String | 目标存储对象种类 |
| 12 | `endCooX` | Float | 终点站点X坐标 |
| 13 | `endCooY` | Float | 终点站点Y坐标 |
| 14 | `carrierCode` | String | 载具编号 |
| 15 | `amrIn` | String | AMR是否上电梯 |
| 16 | `sqlFilter` | String | SQL的where语句过滤。 |
| 17 | `orderBy` | String | 根据策略排序 |
| 18 | `strategy` | String | 策略--枚举 |
| 19 | `strategyValue` | String | 策略值 |
| 20 | `rowNum` | Integer | 行数 |
| 21 | `lock` | Integer | 是否锁定状态 |
| 22 | `filter` | Map&lt;String, String&gt; | 其他的过滤条件 |
| 23 | `targetFloorLiftCodes` | `List<String>` | 可从起始楼层到达目标楼层的电梯编号 |
| 24 | `liftCodes` | Map&lt;String, String&gt; | 起点区域关联的电梯编号集合 |
| 25 | `endLiftCodes` | Map&lt;String, String&gt; | 终点区域关联的电梯编号集合 |
| 26 | `notLiftCodes` | `Set<String>` | 已经命中的电梯编号 |
| 27 | `semiManual` | String | 是否半人工电梯 |
| 28 | `semiManualType` | String | 半人工电梯类型 |
| 29 | `crossType` | String | 接驳类型 |
| 30 | `robotTypeList` | `List<String>` | 车型列表 |
| 31 | `robots` | `List<String>` | 机器人个体列表 |

<a id="opensdkgentaskparam"></a>
## OpenSdkGenTaskParam

基线类：`robot.glory.tas.frame.msg.v3.api.param.GenTaskParam`

| 项目 | 内容 |
| --- | --- |
| 字段总数 | 23 |
| 自身字段 | 18 个 |
| 继承来源 | `BaseParam` |

| # | 字段名 | 字段类型 | 解释 |
| --- | --- | --- | --- |
| 1 | taskTyp | String | 任务类型 |
| 2 | ctnrTyp | String | 容器类型 |
| 3 | ctnrCode | String | 容器编号 |
| 4 | ctnrNum | String | 取放容器数量（1-99） |
| 5 | taskMode | String | 任务模式（0-普通move，1-出库move，2-入库move，3-移库move） |
| 6 | wbCode | String | 工位编号（只需到达一个工位时使用） |
| 7 | positionCodePath | List&lt;[OpenSdkPositionCode](#param-opensdkpositioncode)&gt; | 位置信息路径（AGV需要到达的多个位置） |
| 8 | podCode | String | 货架/容器编号 |
| 9 | podDir | String | 货架方向（180/0/90/-90/360） |
| 10 | podTyp | String | 货架类型（通过货架类型查找货架） |
| 11 | srcMaterialLot | String | 起始点物料批次（通过物料批次查找货架） |
| 12 | materialLot | String | 物料批次（通过物料批次查找货架） |
| 13 | priority | String | 优先级（1-120） |
| 14 | agvCode | String | AGV编号（继续执行时与用户呼叫编号两者填一个） |
| 15 | agvTyp | String | 车型 |
| 16 | taskCode | String | 任务单号（上一个接口返回的任务单号） |
| 17 | groupId | String | 组ID（CTU按组出库） |
| 18 | data | Object | 自定义字段 |
| 19 | reqCode | String | 请求编号（同一请求重复提交使用同一编号，必填） |
| 20 | reqTime | String | 请求时间戳（格式: yyyy-MM-dd HH:mm:ss） |
| 21 | clientCode | String | 客户端编号 |
| 22 | tokenCode | String | 令牌编号 |
| 23 | needReqCode | String | 是否传请求号（1表示不需要传） |

<a id="opensdkgroupparam"></a>
<a id="param-opensdkgroupparam"></a>
## OpenSdkGroupParam

基线类：`java.io.Serializable`

| 项目 | 内容 |
| --- | --- |
| 字段总数 | 7 |
| 自身字段 | 7 个 |

| # | 字段名 | 类型 | 说明 |
| --- | --- | --- | --- |
| 1 | `headerParam` | OpenSdkHeaderParam | HTTP头部参数 |
| 2 | `groupCode` | String | 组编号 |
| 3 | `strategy` | String | 执行策略。可扩展枚举值。<br>按组顺序出库<br>GROUP_SEQ<br>按组分配任务 (WCS 工作站批量任务专用)<br>GROUP_ASSIGN<br>理货(WMS理货任务专用)<br>GROUP_MAT_ADJUST |
| 4 | `strategyValue` | String | GROUP_SEQ枚举时采用如下策略，必填：<br>顺序出库类型<br>0:按组分配<br>1：组间及组内都有序<br>2：组间有序，组内无序<br>3：组间无序，组内有序<br>GROUP_MAT_ADJUST采用如下策略，必填：<br>2：组间有序，组内无序<br>4：组间无序，组内无序，按组到达。 |
| 5 | `groupSeq` | Long | 组顺序(数字)，从1到9999999999 |
| 6 | `targetRoute` | [OpenSdkTargetRoute](info.md#info-opensdktargetroute) | 执行任务的目标位置 |
| 7 | `data` | List&lt;[Data](info.md#opensdkevacuationarea-data)&gt; | 任务组详细任务信息 |

<a id="opensdkgroupparam-data"></a>
### OpenSdkGroupParam.Data

| # | 字段名 | 类型 | 说明 |
| --- | --- | --- | --- |
| 1 | `robotTaskCode` | String | 外部任务唯一编号,如果为空，系统生成任务号并返回。 |
| 2 | `sequence` | Long | 顺序编号 |
| 3 | `extra` | [OpenSdkExtra](info.md#info-opensdkextra) | 自定义扩展字段 |

<a id="opensdkhomingparam"></a>
<a id="param-opensdkhomingparam"></a>
## OpenSdkHomingParam

基线类：`robot.glory.tas.frame.model.robot.msg.gbt.zone.dto.param.HomingParam`

| 项目 | 内容 |
| --- | --- |
| 字段总数 | 7 |
| 继承来源 | `HomingParam` |

| # | 字段名 | 类型 | 说明 |
| --- | --- | --- | --- |
| 1 | `headerParam` | HeaderParam | HTTP头部参数 |
| 2 | `zoneCode` | String |  |
| 3 | `zoneCodes` | `List<String>` | 区域集合,内部调用 |
| 4 | `mapCode` | String |  |
| 5 | `autoShutdown` | String |  |
| 6 | `bootTime` | OffsetDateTime | 预设开机时间点，分钟精度 |
| 7 | `expireTime` | OffsetDateTime | 归巢执行超时时间点，秒精度 |

<a id="opensdklabelparam"></a>
<a id="param-opensdklabelparam"></a>
## OpenSdkLabelParam

基线类：`robot.glory.cms.module.label.param.LabelParam`

| 项目 | 内容 |
| --- | --- |
| 字段总数 | 20 |
| 继承来源 | `BaseParam`, `LabelParam` |

| # | 字段名 | 类型 | 说明 |
| --- | --- | --- | --- |
| 1 | `likeFlag` | Boolean |  |
| 2 | `lockFlag` | Boolean |  |
| 3 | `rowNum` | Integer |  |
| 4 | `page` | [OpenSdkPageParameterDTO](dto.md#dto-opensdkpageparameterdto) |  |
| 5 | `langType` | String |  |
| 6 | `checkSort` | Boolean |  |
| 7 | `labelCode` | String | 标签编号 |
| 8 | `labelName` | String | 标签名称 |
| 9 | `labelType` | String | 标签类别 |
| 10 | `parentCode` | String | 父节点编号 |
| 11 | `seq` | Integer | 排序 |
| 12 | `layer` | Integer | 层级，第一层为大类，第二层为分组 |
| 13 | `heat` | Integer | 热度 |
| 14 | `createTime` | OffsetDateTime | 创建时间 |
| 15 | `createUser` | String | 创建人 |
| 16 | `updateTime` | OffsetDateTime | 更新时间 |
| 17 | `updateUser` | String | 更新人 |
| 18 | `labelCodes` | `Collection<String>` | 标签编号 |
| 19 | `labelNames` | `Collection<String>` | 标签名称 |
| 20 | `labelTypes` | `Collection<String>` | 标签类别 |

<a id="opensdklabelrelationparam"></a>
<a id="param-opensdklabelrelationparam"></a>
## OpenSdkLabelRelationParam

基线类：`robot.glory.cms.module.label.param.LabelRelationParam`

| 项目 | 内容 |
| --- | --- |
| 字段总数 | 19 |
| 继承来源 | `BaseParam`, `LabelRelationParam` |

| # | 字段名 | 类型 | 说明 |
| --- | --- | --- | --- |
| 1 | `likeFlag` | Boolean |  |
| 2 | `lockFlag` | Boolean |  |
| 3 | `rowNum` | Integer |  |
| 4 | `page` | [OpenSdkPageParameterDTO](dto.md#dto-opensdkpageparameterdto) |  |
| 5 | `langType` | String |  |
| 6 | `checkSort` | Boolean |  |
| 7 | `labelRelationCode` | String | 标签关系编号 |
| 8 | `labelCode` | String | 标签编号 |
| 9 | `labelType` | String | 标签类型 |
| 10 | `relationType` | String | 关联类型 |
| 11 | `resourceCode` | String | 资源编号 |
| 12 | `createUser` | String | 创建人 |
| 13 | `createTime` | OffsetDateTime | 创建时间 |
| 14 | `updateUser` | String | 更新人 |
| 15 | `updateTime` | OffsetDateTime | 更新时间 |
| 16 | `labelRelationCodes` | `Collection<String>` | 标签关系编号 |
| 17 | `labelCodes` | `Collection<String>` | 标签编号 |
| 18 | `relationTypes` | `Collection<String>` | 标签类型 |
| 19 | `resourceCodes` | `Collection<String>` | 资源编号 |

<a id="opensdkliftfloorparam"></a>
<a id="param-opensdkliftfloorparam"></a>
## OpenSdkLiftFloorParam

基线类：`robot.glory.cms.param.LiftFloorParam`

| 项目 | 内容 |
| --- | --- |
| 字段总数 | 13 |
| 继承来源 | `BaseParam`, `LiftFloorParam` |

| # | 字段名 | 类型 | 说明 |
| --- | --- | --- | --- |
| 1 | `likeFlag` | Boolean |  |
| 2 | `lockFlag` | Boolean |  |
| 3 | `rowNum` | Integer |  |
| 4 | `page` | [OpenSdkPageParameterDTO](dto.md#dto-opensdkpageparameterdto) |  |
| 5 | `langType` | String |  |
| 6 | `checkSort` | Boolean |  |
| 7 | `liftCode` | String | 电梯编号 |
| 8 | `floor` | Integer | 楼层 |
| 9 | `liftCodes` | `Collection<String>` |  |
| 10 | `areaCode` | String |  |
| 11 | `areaCodes` | `Collection<String>` |  |
| 12 | `mapCode` | String |  |
| 13 | `limit` | Integer |  |

<a id="opensdkliftfloorstatusparam"></a>
<a id="param-opensdkliftfloorstatusparam"></a>
## OpenSdkLiftFloorStatusParam

基线类：`robot.glory.tas.module.status.param.LiftFloorStatusParam`

| 项目 | 内容 |
| --- | --- |
| 字段总数 | 15 |
| 继承来源 | `BaseParam`, `LiftFloorStatusParam` |

| # | 字段名 | 类型 | 说明 |
| --- | --- | --- | --- |
| 1 | `likeFlag` | Boolean |  |
| 2 | `lockFlag` | Boolean |  |
| 3 | `rowNum` | Integer |  |
| 4 | `page` | [OpenSdkPageParameterDTO](dto.md#dto-opensdkpageparameterdto) |  |
| 5 | `langType` | String |  |
| 6 | `checkSort` | Boolean |  |
| 7 | `id` | Integer | ID |
| 8 | `liftCode` | String | 电梯编号 |
| 9 | `liftName` | String | 电梯名称 |
| 10 | `floor` | Integer | 楼层 |
| 11 | `mapCode` | String | 楼层 |
| 12 | `liftCodes` | `List<String>` | 楼层 |
| 13 | `liftNames` | `List<String>` | 楼层 |
| 14 | `openDirection` | String | 开门方向 0-前门 1-后门 |
| 15 | `semiManual` | String | 半人工楼层 |

<a id="opensdkliftparam"></a>
<a id="param-opensdkliftparam"></a>
## OpenSdkLiftParam

基线类：`robot.glory.cms.param.LiftParam`

| 项目 | 内容 |
| --- | --- |
| 字段总数 | 14 |
| 继承来源 | `BaseParam`, `LiftParam` |

| # | 字段名 | 类型 | 说明 |
| --- | --- | --- | --- |
| 1 | `likeFlag` | Boolean |  |
| 2 | `lockFlag` | Boolean |  |
| 3 | `rowNum` | Integer |  |
| 4 | `page` | [OpenSdkPageParameterDTO](dto.md#dto-opensdkpageparameterdto) |  |
| 5 | `langType` | String |  |
| 6 | `checkSort` | Boolean |  |
| 7 | `liftCode` | String | 电梯编号 |
| 8 | `liftName` | String | 电梯名称 |
| 9 | `liftType` | String | 电梯类型 |
| 10 | `wcsCode` | String | WCS编号 |
| 11 | `mapCode` | String | 地图编号 |
| 12 | `liftCodes` | `Collection<String>` | 地图编号 |
| 13 | `wcsCodes` | `Collection<String>` | 地图编号 |
| 14 | `limit` | Integer | 地图编号 |

<a id="opensdkliftwaitsiteparam"></a>
<a id="param-opensdkliftwaitsiteparam"></a>
## OpenSdkLiftWaitSiteParam

基线类：`robot.glory.cms.param.LiftWaitSiteParam`

| 项目 | 内容 |
| --- | --- |
| 字段总数 | 14 |
| 继承来源 | `BaseParam`, `LiftWaitSiteParam` |

| # | 字段名 | 类型 | 说明 |
| --- | --- | --- | --- |
| 1 | `likeFlag` | Boolean |  |
| 2 | `lockFlag` | Boolean |  |
| 3 | `rowNum` | Integer |  |
| 4 | `page` | [OpenSdkPageParameterDTO](dto.md#dto-opensdkpageparameterdto) |  |
| 5 | `langType` | String |  |
| 6 | `checkSort` | Boolean |  |
| 7 | `liftCode` | String | 电梯编号 |
| 8 | `floor` | Integer | 楼层 |
| 9 | `waitSiteType` | String | 等待点类型 |
| 10 | `waitSiteCode` | String | 等待点编号 |
| 11 | `enableFlag` | Integer | 是否启用 |
| 12 | `liftCodes` | `Collection<String>` | 是否启用 |
| 13 | `waitSiteTypes` | `Collection<String>` | 是否启用 |
| 14 | `floors` | `Collection<Integer>` | 是否启用 |

<a id="opensdkmatlabelbindparam"></a>
<a id="param-opensdkmatlabelbindparam"></a>
## OpenSdkMatLabelBindParam

基线类：`java.io.Serializable`

| 项目 | 内容 |
| --- | --- |
| 字段总数 | 4 |
| 自身字段 | 4 个 |

| # | 字段名 | 类型 | 说明 |
| --- | --- | --- | --- |
| 1 | `headerParam` | OpenSdkHeaderParam | HTTP头部参数 |
| 2 | `carrierCode` | String | 载具编号 |
| 3 | `matLabel` | String | 物料标签 |
| 4 | `extra` | [OpenSdkExtra](info.md#info-opensdkextra) | 自定义扩展字段 |

<a id="opensdkmatlabelunbindparam"></a>
<a id="param-opensdkmatlabelunbindparam"></a>
## OpenSdkMatLabelUnBindParam

基线类：`java.io.Serializable`

| 项目 | 内容 |
| --- | --- |
| 字段总数 | 4 |
| 自身字段 | 4 个 |

| # | 字段名 | 类型 | 说明 |
| --- | --- | --- | --- |
| 1 | `headerParam` | OpenSdkHeaderParam | HTTP头部参数 |
| 2 | `carrierCode` | String | 载具编号 |
| 3 | `matLabel` | String | 物料标签 |
| 4 | `extra` | [OpenSdkExtra](info.md#info-opensdkextra) | 自定义扩展字段 |

<a id="opensdkmsgrcvparam"></a>
<a id="param-opensdkmsgrcvparam"></a>
## OpenSdkMsgRcvParam

基线类：`robot.glory.cms.common.BaseParam`

| 项目 | 内容 |
| --- | --- |
| 字段总数 | 47 |
| 自身字段 | 41 个 |
| 继承来源 | `BaseParam` |

| # | 字段名 | 类型 | 说明 |
| --- | --- | --- | --- |
| 1 | `reqCode` | String | 请求编号 |
| 2 | `rcptStatus` | String | 消息回执状态(1:已回执, 0:未回执) |
| 3 | `msgType` | String | 消息类型 |
| 4 | `subTaskCode` | String | 任务ID号 |
| 5 | `preSubTaskCode` | String | 前置任务 |
| 6 | `preSubTaskType` | String | 前置任务类型(打断或切换) PreSubTaskTypeEnum |
| 7 | `tryTime` | Integer | 尝试次数 |
| 8 | `dataLabel` | String | 备用字段 |
| 9 | `handleServer` | String | 处理服务（记录哪台服务器处理该消息） |
| 10 | `carrierCode` | String | 货架编号 |
| 11 | `msgFrom` | String | 从哪个RCS或调用方过来, 存IP |
| 12 | `preErrorReqCode` | String | 消息不能处理的前一个消息的请求编号 |
| 13 | `reqType` | String | 请求类型 |
| 14 | `reqMsg` | String |  |
| 15 | `retMsg` | String |  |
| 16 | `subTaskCodeNotLike` | String | 无任务 |
| 17 | `endSlotCode` | String | 任务终点 |
| 18 | `slotCategory` | String | 终点种类 |
| 19 | `resourceType` | String | 资源类型 |
| 20 | `resourceCode` | String | 资源编号 |
| 21 | `taskTime` | String |  |
| 22 | `startTime` | String | 开始时间 |
| 23 | `endTime` | String | 结束时间 |
| 24 | `startUpdateTime` | String | 更新开始时间 |
| 25 | `endUpdateTime` | String | 更新结束时间 |
| 26 | `reqCodes` | `Collection<String>` |  |
| 27 | `subTaskCodes` | `Collection<String>` |  |
| 28 | `notSubTaskCodes` | `Collection<String>` | 排除的子任务编号集合 |
| 29 | `rcptStatusList` | `Collection<String>` | 排除的子任务编号集合 |
| 30 | `reqTypes` | `Collection<String>` | 排除的子任务编号集合 |
| 31 | `notReqTypes` | `Collection<String>` | 排除的子任务编号集合 |
| 32 | `msgFroms` | `Collection<String>` | 排除的子任务编号集合 |
| 33 | `notReqCodes` | `Collection<String>` | 排除的子任务编号集合 |
| 34 | `resourceTypes` | `Collection<String>` | 排除的子任务编号集合 |
| 35 | `resourceCodes` | `Collection<String>` | 排除的子任务编号集合 |
| 36 | `carrierCodes` | `Collection<String>` | 排除的子任务编号集合 |
| 37 | `endSlotCodes` | `Collection<String>` | 排除的子任务编号集合 |
| 38 | `createUser` | String | 排除的子任务编号集合 |
| 39 | `updateUser` | String | 排除的子任务编号集合 |
| 40 | `needHistory` | Boolean | 是否历史数据 |
| 41 | `needUnion` | Boolean | 是否连表查询 |
| 42 | `likeFlag` | Boolean |  |
| 43 | `lockFlag` | Boolean |  |
| 44 | `rowNum` | Integer |  |
| 45 | `page` | [OpenSdkPageParameterDTO](dto.md#dto-opensdkpageparameterdto) |  |
| 46 | `langType` | String |  |
| 47 | `checkSort` | Boolean |  |

<a id="opensdkmsgrcvthirdparam"></a>
<a id="param-opensdkmsgrcvthirdparam"></a>
## OpenSdkMsgRcvThirdParam

基线类：`robot.glory.cms.common.BaseParam`

| 项目 | 内容 |
| --- | --- |
| 字段总数 | 34 |
| 自身字段 | 28 个 |
| 继承来源 | `BaseParam` |

| # | 字段名 | 类型 | 说明 |
| --- | --- | --- | --- |
| 1 | `reqCode` | String |  |
| 2 | `rcptStatus` | String |  |
| 3 | `reqMsg` | String |  |
| 4 | `msgType` | String |  |
| 5 | `taskCode` | String |  |
| 6 | `subTaskCode` | String |  |
| 7 | `msgFrom` | String |  |
| 8 | `reqType` | String |  |
| 9 | `fromType` | String |  |
| 10 | `retMsg` | String |  |
| 11 | `handleServer` | String |  |
| 12 | `resourceType` | String | 资源类型 |
| 13 | `resourceCode` | String | 资源编号 |
| 14 | `createUser` | String | 资源编号 |
| 15 | `updateUser` | String | 资源编号 |
| 16 | `startTime` | String | 开始时间 |
| 17 | `endTime` | String | 结束时间 |
| 18 | `reqCodes` | `Collection<String>` |  |
| 19 | `taskCodes` | `Collection<String>` |  |
| 20 | `subTaskCodes` | `Collection<String>` |  |
| 21 | `rcptStatusList` | `Collection<String>` |  |
| 22 | `reqTypes` | `Collection<String>` |  |
| 23 | `msgFroms` | `Collection<String>` |  |
| 24 | `resourceTypes` | `Collection<String>` |  |
| 25 | `resourceCodes` | `Collection<String>` |  |
| 26 | `notTaskCodes` | `Collection<String>` | taskCode不在任务链集合中的信息 |
| 27 | `needHistory` | Boolean | 是否历史数据 |
| 28 | `needUnion` | Boolean | 是否连表查询 |
| 29 | `likeFlag` | Boolean |  |
| 30 | `lockFlag` | Boolean |  |
| 31 | `rowNum` | Integer |  |
| 32 | `page` | [OpenSdkPageParameterDTO](dto.md#dto-opensdkpageparameterdto) |  |
| 33 | `langType` | String |  |
| 34 | `checkSort` | Boolean |  |

<a id="opensdkmsgsendparam"></a>
<a id="param-opensdkmsgsendparam"></a>
## OpenSdkMsgSendParam

基线类：`robot.glory.cms.common.BaseParam`

| 项目 | 内容 |
| --- | --- |
| 字段总数 | 34 |
| 自身字段 | 28 个 |
| 继承来源 | `BaseParam` |

| # | 字段名 | 类型 | 说明 |
| --- | --- | --- | --- |
| 1 | `reqCode` | String |  |
| 2 | `reqType` | String |  |
| 3 | `sendStatus` | String |  |
| 4 | `rcptStatus` | String |  |
| 5 | `msgFrom` | String |  |
| 6 | `msgType` | String |  |
| 7 | `startTime` | String | 开始时间 |
| 8 | `endTime` | String | 结束时间 |
| 9 | `resourceType` | String | 资源类型 |
| 10 | `resourceCode` | String | 资源编号 |
| 11 | `subTaskCodeNotLike` | String | 无任务 |
| 12 | `notSubTaskCodes` | `Collection<String>` | 资源编号 |
| 13 | `reqCodes` | `Collection<String>` | 资源编号 |
| 14 | `subTaskCodes` | `Collection<String>` | 资源编号 |
| 15 | `rcptStatusList` | `Collection<String>` | 资源编号 |
| 16 | `sendStatusList` | `Collection<String>` | 资源编号 |
| 17 | `reqTypes` | `Collection<String>` | 资源编号 |
| 18 | `msgFroms` | `Collection<String>` | 资源编号 |
| 19 | `msgTypes` | `Collection<String>` | 资源编号 |
| 20 | `resourceTypes` | `Collection<String>` | 资源编号 |
| 21 | `resourceCodes` | `Collection<String>` | 资源编号 |
| 22 | `createUser` | String | 资源编号 |
| 23 | `updateUser` | String | 资源编号 |
| 24 | `subTaskCode` | String | 资源编号 |
| 25 | `sendMsg` | String | 资源编号 |
| 26 | `retMsg` | String | 资源编号 |
| 27 | `needHistory` | Boolean | 是否历史数据 |
| 28 | `needUnion` | Boolean | 是否连表查询 |
| 29 | `likeFlag` | Boolean |  |
| 30 | `lockFlag` | Boolean |  |
| 31 | `rowNum` | Integer |  |
| 32 | `page` | [OpenSdkPageParameterDTO](dto.md#dto-opensdkpageparameterdto) |  |
| 33 | `langType` | String |  |
| 34 | `checkSort` | Boolean |  |

<a id="opensdkmsgsendthirdparam"></a>
<a id="param-opensdkmsgsendthirdparam"></a>
## OpenSdkMsgSendThirdParam

基线类：`robot.glory.cms.common.BaseParam`

| 项目 | 内容 |
| --- | --- |
| 字段总数 | 36 |
| 自身字段 | 30 个 |
| 继承来源 | `BaseParam` |

| # | 字段名 | 类型 | 说明 |
| --- | --- | --- | --- |
| 1 | `reqCode` | String |  |
| 2 | `reqType` | String |  |
| 3 | `sendStatus` | String |  |
| 4 | `rcptStatus` | String |  |
| 5 | `msgTo` | String |  |
| 6 | `sendMsg` | String |  |
| 7 | `retMsg` | String |  |
| 8 | `taskCode` | String |  |
| 9 | `subTaskCode` | String |  |
| 10 | `methodName` | String |  |
| 11 | `startTime` | String | 开始时间 |
| 12 | `endTime` | String | 结束时间 |
| 13 | `startUpdateTime` | String | 修改开始时间 |
| 14 | `endUpdateTime` | String | 修改结束时间 |
| 15 | `resourceType` | String | 资源类型 |
| 16 | `resourceCode` | String | 资源编号 |
| 17 | `reqCodes` | `Collection<String>` | 资源编号 |
| 18 | `taskCodes` | `Collection<String>` | 资源编号 |
| 19 | `subTaskCodes` | `Collection<String>` | 资源编号 |
| 20 | `rcptStatusList` | `Collection<String>` | 资源编号 |
| 21 | `sendStatusList` | `Collection<String>` | 资源编号 |
| 22 | `reqTypes` | `Collection<String>` | 资源编号 |
| 23 | `msgTos` | `Collection<String>` | 资源编号 |
| 24 | `methodNames` | `Collection<String>` | 资源编号 |
| 25 | `resourceTypes` | `Collection<String>` | 资源编号 |
| 26 | `resourceCodes` | `Collection<String>` | 资源编号 |
| 27 | `notTaskCodes` | `Collection<String>` | taskCode不在任务链集合中的信息 |
| 28 | `needHistory` | Boolean | 是否历史数据 |
| 29 | `needUnion` | Boolean | 是否连表查询 |
| 30 | `isCancelMsg` | Integer | 资源编号 |
| 31 | `likeFlag` | Boolean |  |
| 32 | `lockFlag` | Boolean |  |
| 33 | `rowNum` | Integer |  |
| 34 | `page` | [OpenSdkPageParameterDTO](dto.md#dto-opensdkpageparameterdto) |  |
| 35 | `langType` | String |  |
| 36 | `checkSort` | Boolean |  |

<a id="opensdkoperaterobotparamv3"></a>
<a id="param-opensdkoperaterobotparamv3"></a>
## OpenSdkOperateRobotParamV3

基线类：`robot.glory.tas.frame.msg.v3.api.param.OperateRobotParamV3`

| 项目 | 内容 |
| --- | --- |
| 字段总数 | 8 |
| 自身字段 | 3 个 |
| 继承来源 | `BaseParam` |

| # | 字段名 | 类型 | 说明 |
| --- | --- | --- | --- |
| 1 | `robotCount` | String | 机器人个数 |
| 2 | `mapShortName` | String | 地图简称 |
| 3 | `robots` | `List<String>` | 机器人列表 |
| 4 | reqCode | String | 请求编号（同一请求重复提交使用同一编号，必填） |
| 5 | reqTime | String | 请求时间戳（格式: yyyy-MM-dd HH:mm:ss） |
| 6 | clientCode | String | 客户端编号 |
| 7 | tokenCode | String | 令牌编号 |
| 8 | needReqCode | String | 是否传请求号（1表示不需要传） |

<a id="opensdkpauseparam"></a>
<a id="param-opensdkpauseparam"></a>
## OpenSdkPauseParam

基线类：`java.io.Serializable`

| 项目 | 内容 |
| --- | --- |
| 字段总数 | 7 |
| 自身字段 | 7 个 |

| # | 字段名 | 类型 | 说明 |
| --- | --- | --- | --- |
| 1 | `headerParam` | OpenSdkHeaderParam | HTTP头部参数 |
| 2 | `zoneCode` | String |  |
| 3 | `zoneCodes` | `List<String>` | 区域编号集合 |
| 4 | `amrTypes` | `List<String>` | 车型编号集合 |
| 5 | `mapCode` | String |  |
| 6 | `invoke` | String |  |
| 7 | `extra` | [Extra](#opensdkbanishparam-extra) | 自定义扩展字段 |

<a id="opensdkpauseparam-extra"></a>
### OpenSdkPauseParam.Extra

| # | 字段名 | 类型 | 说明 |
| --- | --- | --- | --- |
| 1 | `posUpLeft` | OpenSdkEvacuationArea.PosUpLeft | 解锁不需要, 左上 |
| 2 | `posDownRight` | OpenSdkEvacuationArea.PosDownRight | 解锁不需要, 右下 |
| 3 | `values` | Map&lt;String, Object&gt; | 扩展字段值，通过MAP方式传入。 |

<a id="opensdkpositioncode"></a>
<a id="param-opensdkpositioncode"></a>
## OpenSdkPositionCode

基线类：`robot.glory.tas.frame.msg.v3.api.param.PositionCode`

| 项目 | 内容 |
| --- | --- |
| 字段总数 | 2 |
| 继承来源 | `PositionCode` |

| # | 字段名 | 类型 | 说明 |
| --- | --- | --- | --- |
| 1 | `positionCode` | String |  |
| 2 | `type` | String |  |

<a id="opensdkpretaskparam"></a>
<a id="param-opensdkpretaskparam"></a>
## OpenSdkPreTaskParam

基线类：`java.io.Serializable`

| 项目 | 内容 |
| --- | --- |
| 字段总数 | 15 |
| 自身字段 | 15 个 |

| # | 字段名 | 类型 | 说明 |
| --- | --- | --- | --- |
| 1 | `NEXT_TASK_TIME_CLEAR` | int |  |
| 2 | `headerParam` | OpenSdkHeaderParam | HTTP头部参数 |
| 3 | `robotTaskCode` | String | 对应后续真实的任务编号 |
| 4 | `siteCode` | String | 站点编号/站点别名 |
| 5 | `waitSiteCode` | String | 站点编号/站点别名<br>siteCode没有值时，取waitSiteCode |
| 6 | `nextTaskTime` | Integer | 预调度时间，表示真实任务预计多久后生成<br>范围：-1~3600，单位：秒<br>-1 表示清空点位上所有预调度任务<br>robotTaskCode为空，点位真实任务下发不会结束当前的预调度任务，预调度仍会保持至时间结束；robotTaskCode不为空，下发该任务号的任务会提前结束当前预调度 |
| 7 | `robotType` | String | 机器人车型, 多个车型以逗号隔开 |
| 8 | `carrierType` | String | 载具类型 |
| 9 | `priority` | Integer | 任务执行的优先顺序，数值越大，优先级越高。<br>但机器人调度系统会根据任务繁忙程度，机器人的工作状态，以及其他优先级修正条件，进行综合判定后，实时动态调整任务实际的优先级数值。<br>范围：1~120 |
| 10 | `taskCount` | Integer | 预调度任务数，默认1 |
| 11 | `capacityCount` | Integer | 一辆车最小空储格数.，表明有多少个任务，默认1 |
| 12 | `amrDir` | String | 预调度目标角度 |
| 13 | `shareType` | Integer | 拼车编号，取值范围[-1~100]<br>值为空，则使用点位上的拼车编号<br>值为-1，则表示预调度任务没有拼车编号，可以和其他的预调度任务拼车 |
| 14 | `extra` | [OpenSdkExtra](info.md#info-opensdkextra) | 自定义扩展字段 |
| 15 | `msgBody` | String | 报文信息 |

<a id="opensdkpretaskparamv3"></a>
## OpenSdkPreTaskParamV3

基线类：`robot.glory.tas.frame.msg.v3.api.param.PreTaskParamV3`

| 项目 | 内容 |
| --- | --- |
| 字段总数 | 14 |
| 自身字段 | 9 个 |
| 继承来源 | `BaseParam` |

| # | 字段名 | 字段类型 | 解释 |
| --- | --- | --- | --- |
| 1 | positionCode | String | 站点别名/位置编号 |
| 2 | nextTask | String | 预调度任务时间（-1到3600秒） |
| 3 | agvTyp | String | 车型 |
| 4 | waitTime | String | 等待时间 |
| 5 | priority | String | 优先级（1-120） |
| 6 | useableLayers | String | 空仓位数（用于工作站入库分配全空CTU） |
| 7 | cacheCount | String | 缓存料箱数（根据空仓位数计算需要预调度的车数） |
| 8 | update | String | 更新预调度任务（0-新增，1-更新前预调度任务时间） |
| 9 | preTaskQty | String | 预调度任务数（update=1时需要传，1-50） |
| 10 | reqCode | String | 请求编号（同一请求重复提交使用同一编号，必填） |
| 11 | reqTime | String | 请求时间戳（格式: yyyy-MM-dd HH:mm:ss） |
| 12 | clientCode | String | 客户端编号 |
| 13 | tokenCode | String | 令牌编号 |
| 14 | needReqCode | String | 是否传请求号（1表示不需要传） |

<a id="opensdkpriorityparam"></a>
<a id="param-opensdkpriorityparam"></a>
## OpenSdkPriorityParam

基线类：`java.io.Serializable`

| 项目 | 内容 |
| --- | --- |
| 字段总数 | 6 |
| 自身字段 | 6 个 |

| # | 字段名 | 类型 | 说明 |
| --- | --- | --- | --- |
| 1 | `headerParam` | OpenSdkHeaderParam | HTTP头部参数 |
| 2 | `robotTaskCode` | String | 任务流程键编号，全局维一 |
| 3 | `initPriority` | Integer | 任务执行的初始优先顺序，数值越大，优先级越高。但机器人调度系统会根据任务繁忙程度，机器人的工作状态，以及其他优先级修正条件，进行综合判定后，实时动态调整任务实际的优先级数值。范围：1~120 |
| 4 | `deadline` | OffsetDateTime | 任务截止时间，任务优先级修正条件之一。截止时间之前需要任务执行完成。格式：秒精度2022-06-14T18:48:14.4643807 |
| 5 | `expectedStartTime` | OffsetDateTime | 任务预期开始时间，该字段用于下发任务时需要将任务插入之前时间点去执行，也就是后续任务执行需要优先触发该任务。<br>与当前时间间隔越久优先级越高<br>预期开始时间不能小于任务截止时间 |
| 6 | `extra` | [OpenSdkExtra](info.md#info-opensdkextra) | 自定义扩展字段 |

<a id="opensdkqueryagvstatusparamv3"></a>
<a id="param-opensdkqueryagvstatusparamv3"></a>
## OpenSdkQueryAgvStatusParamV3

基线类：`robot.glory.tas.frame.msg.v3.api.param.QueryAgvStatusParamV3`

| 项目 | 内容 |
| --- | --- |
| 字段总数 | 6 |
| 自身字段 | 1 个 |
| 继承来源 | `BaseParam` |

| # | 字段名 | 类型 | 说明 |
| --- | --- | --- | --- |
| 1 | `mapCode` | String | 地图编号 |
| 2 | reqCode | String | 请求编号（同一请求重复提交使用同一编号，必填） |
| 3 | reqTime | String | 请求时间戳（格式: yyyy-MM-dd HH:mm:ss） |
| 4 | clientCode | String | 客户端编号 |
| 5 | tokenCode | String | 令牌编号 |
| 6 | needReqCode | String | 是否传请求号（1表示不需要传） |

<a id="opensdkquerypodberthparamv3"></a>
## OpenSdkQueryPodBerthParamV3

基线类：`robot.glory.tas.frame.msg.v3.api.param.QueryPodBerthParamV3`

| 项目 | 内容 |
| --- | --- |
| 字段总数 | 10 |
| 自身字段 | 5 个 |
| 继承来源 | `BaseParam` |

| # | 字段名 | 字段类型 | 解释 |
| --- | --- | --- | --- |
| 1 | mapShortName | String | 地图简称 |
| 2 | materialLot | String | 物料批次（通过物料批次查找货架） |
| 3 | podCode | String | 货架编号 |
| 4 | positionCode | String | 位置编号 |
| 5 | areaCode | String | 区域编号（MES传的区域编号对应策略编号） |
| 6 | reqCode | String | 请求编号（同一请求重复提交使用同一编号，必填） |
| 7 | reqTime | String | 请求时间戳（格式: yyyy-MM-dd HH:mm:ss） |
| 8 | clientCode | String | 客户端编号 |
| 9 | tokenCode | String | 令牌编号 |
| 10 | needReqCode | String | 是否传请求号（1表示不需要传） |

<a id="opensdkquerytaskstatusparamv3"></a>
<a id="param-opensdkquerytaskstatusparamv3"></a>
## OpenSdkQueryTaskStatusParamV3

基线类：`robot.glory.tas.frame.msg.v3.api.param.QueryTaskStatusParamV3`

| 项目 | 内容 |
| --- | --- |
| 字段总数 | 7 |
| 自身字段 | 2 个 |
| 继承来源 | `BaseParam` |

| # | 字段名 | 类型 | 说明 |
| --- | --- | --- | --- |
| 1 | `taskCodes` | `List<String>` | 任务编号列表 |
| 2 | `agvCode` | String |  |
| 3 | reqCode | String | 请求编号（同一请求重复提交使用同一编号，必填） |
| 4 | reqTime | String | 请求时间戳（格式: yyyy-MM-dd HH:mm:ss） |
| 5 | clientCode | String | 客户端编号 |
| 6 | tokenCode | String | 令牌编号 |
| 7 | needReqCode | String | 是否传请求号（1表示不需要传） |

<a id="opensdkrackparam"></a>
<a id="param-opensdkrackparam"></a>
## OpenSdkRackParam

基线类：`robot.glory.cms.param.RackParam`

| 项目 | 内容 |
| --- | --- |
| 字段总数 | 23 |
| 继承来源 | `BaseParam`, `RackParam` |

| # | 字段名 | 类型 | 说明 |
| --- | --- | --- | --- |
| 1 | `likeFlag` | Boolean |  |
| 2 | `lockFlag` | Boolean |  |
| 3 | `rowNum` | Integer |  |
| 4 | `page` | [OpenSdkPageParameterDTO](dto.md#dto-opensdkpageparameterdto) |  |
| 5 | `langType` | String |  |
| 6 | `checkSort` | Boolean |  |
| 7 | `rackCode` | String | 编号 |
| 8 | `mapCode` | String | 电子地图编号 |
| 9 | `rackCategory` | String | 存储架类别 |
| 10 | `rackCodes` | `Collection<String>` | 编号列表 |
| 11 | `mapCodes` | `Collection<String>` | 地图列表 |
| 12 | `rackCategorys` | `Collection<String>` | 存储架类别列表 |
| 13 | `siteCode` | String | 中心站点编号 |
| 14 | `siteCodes` | `Collection<String>` | 中心站点编号 |
| 15 | `channelCode` | String | 通道编号 |
| 16 | `orgCode` | String | 组织编号\* |
| 17 | `orgCodes` | `Collection<String>` | 组织编号\* |
| 18 | `channelCodes` | `Collection<String>` | 组织编号\* |
| 19 | `limit` | Integer | 组织编号\* |
| 20 | `startX` | Float | 组织编号\* |
| 21 | `startY` | Float | 组织编号\* |
| 22 | `endX` | Float | 组织编号\* |
| 23 | `endY` | Float | 组织编号\* |

<a id="opensdkresourceapplyparam"></a>
<a id="param-opensdkresourceapplyparam"></a>
## OpenSdkResourceApplyParam

基线类：`robot.glory.cms.common.BaseParam`

| 项目 | 内容 |
| --- | --- |
| 字段总数 | 31 |
| 自身字段 | 25 个 |
| 继承来源 | `BaseParam` |

| # | 字段名 | 类型 | 说明 |
| --- | --- | --- | --- |
| 1 | `resourceApplyCode` | String |  |
| 2 | `taskChainCode` | String |  |
| 3 | `subTaskCode` | String |  |
| 4 | `applyType` | String | 申请类型 |
| 5 | `applyStrategy` | String |  |
| 6 | `applyParam` | String |  |
| 7 | `paramSerial` | String |  |
| 8 | `applyValue` | Long |  |
| 9 | `applyStatus` | String |  |
| 10 | `applyCount` | Integer |  |
| 11 | `triggerMessage` | String |  |
| 12 | `dataLabel` | String |  |
| 13 | `errorMsg` | String |  |
| 14 | `handleServer` | String |  |
| 15 | `resourceApplyCodes` | `Collection<String>` |  |
| 16 | `taskChainCodes` | `Collection<String>` |  |
| 17 | `subTaskCodes` | `Collection<String>` | 排除的子任务编号集合 |
| 18 | `triggerMessages` | `Collection<String>` | 排除的子任务编号集合 |
| 19 | `applyStatusList` | `Collection<String>` | 排除的子任务编号集合 |
| 20 | `startTime` | String | 开始时间 |
| 21 | `endTime` | String | 结束时间 |
| 22 | `endUpdateTime` | String | 更新结束时间 |
| 23 | `updateTime` | OffsetDateTime | 更新日期 |
| 24 | `createUser` | String |  |
| 25 | `updateUser` | String |  |
| 26 | `likeFlag` | Boolean |  |
| 27 | `lockFlag` | Boolean |  |
| 28 | `rowNum` | Integer |  |
| 29 | `page` | [OpenSdkPageParameterDTO](dto.md#dto-opensdkpageparameterdto) |  |
| 30 | `langType` | String |  |
| 31 | `checkSort` | Boolean |  |

<a id="opensdkresourcerelationparam"></a>
<a id="param-opensdkresourcerelationparam"></a>
## OpenSdkResourceRelationParam

基线类：`robot.glory.cms.param.ResourceRelationParam`

| 项目 | 内容 |
| --- | --- |
| 字段总数 | 16 |
| 继承来源 | `BaseParam`, `ResourceRelationParam` |

| # | 字段名 | 类型 | 说明 |
| --- | --- | --- | --- |
| 1 | `likeFlag` | Boolean |  |
| 2 | `lockFlag` | Boolean |  |
| 3 | `rowNum` | Integer |  |
| 4 | `page` | [OpenSdkPageParameterDTO](dto.md#dto-opensdkpageparameterdto) |  |
| 5 | `langType` | String |  |
| 6 | `checkSort` | Boolean |  |
| 7 | `relationType` | String | 关系类型 |
| 8 | `mapCode` | String | 地图编号\* |
| 9 | `relationTypes` | `Collection<String>` | 关系类型列表 |
| 10 | `fromResourceType` | String | 起始资源类型 |
| 11 | `fromResourceCode` | String | 起始资源编号 |
| 12 | `toResourceType` | String | 目标资源类型 |
| 13 | `toResourceCode` | String | 目标资源编号 |
| 14 | `fromResourceCodes` | `Collection<String>` | 目标资源编号 |
| 15 | `toResourceCodes` | `Collection<String>` | 目标资源编号 |
| 16 | `limit` | Integer | 目标资源编号 |

<a id="opensdkresourcereleaseparam"></a>
<a id="param-opensdkresourcereleaseparam"></a>
## OpenSdkResourceReleaseParam

基线类: `robot.glory.tas.module.status.param.ResourceReleaseParam`

| 项目 | 内容 |
| --- | --- |
| 字段总数 | 16 |
| 继承来源 | `BaseParam`, `ResourceReleaseParam` |

| # | 字段名 | 类型 | 说明 |
| --- | --- | --- | --- |
| 1 | `likeFlag` | Boolean |  |
| 2 | `lockFlag` | Boolean |  |
| 3 | `rowNum` | Integer |  |
| 4 | `page` | [OpenSdkPageParameterDTO](dto.md#dto-opensdkpageparameterdto) |  |
| 5 | `langType` | String |  |
| 6 | `checkSort` | Boolean |  |
| 7 | `resourceReleaseCode` | String | 资源释放编号 |
| 8 | `taskChainCode` | String | 任务链编号 |
| 9 | `subTaskCode` | String | 子任务编号 |
| 10 | `resourceType` | String | 资源类型 |
| 11 | `resourceCode` | String | 资源编号 |
| 12 | `elKey` | String | EL表达式 |
| 13 | `elParam` | Integer | 表达式参数 |
| 14 | `updateTime` | OffsetDateTime | 更新日期 |
| 15 | `createUser` | String | 创建用户 |
| 16 | `updateUser` | String | 更新用户 |

<a id="opensdkrobotqueryparam"></a>
<a id="param-opensdkrobotqueryparam"></a>
## OpenSdkRobotQueryParam

基线类：`robot.glory.tas.frame.model.robot.msg.gbt.query.dto.param.RobotQueryParam`

| 项目 | 内容 |
| --- | --- |
| 字段总数 | 2 |

| # | 字段名 | 类型 | 说明 |
| --- | --- | --- | --- |
| 1 | `headerParam` | OpenSdkHeaderParam | HTTP头部参数 |
| 2 | `singleRobotCode` | String | AMR编号 |

<a id="opensdkrouteinfoparam"></a>
<a id="param-opensdkrouteinfoparam"></a>
## OpenSdkRouteInfoParam

基线类：`robot.glory.cms.param.RouteInfoParam`

| 项目 | 内容 |
| --- | --- |
| 字段总数 | 19 |
| 继承来源 | `BaseParam`, `RouteInfoParam` |

| # | 字段名 | 类型 | 说明 |
| --- | --- | --- | --- |
| 1 | `likeFlag` | Boolean |  |
| 2 | `lockFlag` | Boolean |  |
| 3 | `rowNum` | Integer |  |
| 4 | `page` | [OpenSdkPageParameterDTO](dto.md#dto-opensdkpageparameterdto) |  |
| 5 | `langType` | String |  |
| 6 | `checkSort` | Boolean |  |
| 7 | `routeCode` | String | 线路编号 |
| 8 | `startRouteType` | String | 起始点类型(SITE:站点, ZONE：区域) |
| 9 | `startRouteCode` | String | 起始点编号 |
| 10 | `endRouteType` | String | 目标点类型(SITE:站点, ZONE：区域) |
| 11 | `endRouteCode` | String | 目标点编号 |
| 12 | `routeLabel` | String | 标签 |
| 13 | `routeName` | String | 名称 |
| 14 | `routeLabels` | `Collection<String>` |  |
| 15 | `routeNames` | `Collection<String>` |  |
| 16 | `startRouteCodes` | `Collection<String>` |  |
| 17 | `endRouteCodes` | `Collection<String>` |  |
| 18 | `mapCode` | String |  |
| 19 | `limit` | Integer |  |

<a id="opensdkserverparam"></a>
<a id="param-opensdkserverparam"></a>
## OpenSdkServerParam

基线类：`robot.glory.cms.param.ServerParam`

| 项目 | 内容 |
| --- | --- |
| 字段总数 | 16 |
| 继承来源 | `BaseParam`, `ServerParam` |

| # | 字段名 | 类型 | 说明 |
| --- | --- | --- | --- |
| 1 | `likeFlag` | Boolean |  |
| 2 | `lockFlag` | Boolean |  |
| 3 | `rowNum` | Integer |  |
| 4 | `page` | [OpenSdkPageParameterDTO](dto.md#dto-opensdkpageparameterdto) |  |
| 5 | `langType` | String |  |
| 6 | `checkSort` | Boolean |  |
| 7 | `serverCode` | String | 编号 |
| 8 | `serverName` | String | 名称 |
| 9 | `typeCode` | String | 类型编号 |
| 10 | `ip` | String | ip |
| 11 | `port` | Integer |  |
| 12 | `orgCode` | String | 组织编号 |
| 13 | `serverCodes` | `Collection<String>` |  |
| 14 | `typeCodes` | `Collection<String>` |  |
| 15 | `mapCode` | String | 关联地图编号 |
| 16 | `limit` | Integer |  |

<a id="opensdksitelockparam"></a>
<a id="param-opensdksitelockparam"></a>
## OpenSdkSiteLockParam

基线类：`java.io.Serializable`

| 项目 | 内容 |
| --- | --- |
| 字段总数 | 4 |
| 自身字段 | 4 个 |

| # | 字段名 | 类型 | 说明 |
| --- | --- | --- | --- |
| 1 | `headerParam` | OpenSdkHeaderParam | HTTP头部参数 |
| 2 | `siteCode` | String |  |
| 3 | `invoke` | String |  |
| 4 | `extra` | [OpenSdkExtra](info.md#info-opensdkextra) | 自定义扩展字段 |

<a id="opensdksitelockparamv3"></a>
## OpenSdkSiteLockParamV3

基线类：`robot.glory.tas.frame.msg.v3.api.param.SiteLockParamV3`

| 项目 | 内容 |
| --- | --- |
| 字段总数 | 7 |
| 自身字段 | 2 个 |
| 继承来源 | `BaseParam` |

| # | 字段名 | 字段类型 | 解释 |
| --- | --- | --- | --- |
| 1 | positionCode | String | 站点别名/位置编号 |
| 2 | indBind | String | 是否绑定（"1"：绑定，"0"：解绑） |
| 3 | reqCode | String | 请求编号（同一请求重复提交使用同一编号，必填） |
| 4 | reqTime | String | 请求时间戳（格式: yyyy-MM-dd HH:mm:ss） |
| 5 | clientCode | String | 客户端编号 |
| 6 | tokenCode | String | 令牌编号 |
| 7 | needReqCode | String | 是否传请求号（1表示不需要传） |

<a id="opensdksiteparam"></a>
<a id="param-opensdksiteparam"></a>
## OpenSdkSiteParam

基线类：`robot.glory.cms.param.SiteParam`

| 项目 | 内容 |
| --- | --- |
| 字段总数 | 32 |
| 继承来源 | `BaseParam`, `SiteParam` |

| # | 字段名 | 类型 | 说明 |
| --- | --- | --- | --- |
| 1 | `likeFlag` | Boolean |  |
| 2 | `lockFlag` | Boolean |  |
| 3 | `rowNum` | Integer |  |
| 4 | `page` | [OpenSdkPageParameterDTO](dto.md#dto-opensdkpageparameterdto) |  |
| 5 | `langType` | String |  |
| 6 | `checkSort` | Boolean |  |
| 7 | `uuid` | String | UUID |
| 8 | `siteCode` | String | 站点编号 |
| 9 | `siteName` | String | 别名(呼叫站点) |
| 10 | `cooX` | Float | X坐标 |
| 11 | `cooY` | Float | Y坐标 |
| 12 | `mapCode` | String | 电子地图编号 |
| 13 | `orgCode` | String | 组织编号 |
| 14 | `orgCodes` | `Collection<String>` | 组织编号 |
| 15 | `uuids` | `Collection<String>` | UUID集合 |
| 16 | `siteCodes` | `Collection<String>` | 站点编号集合 |
| 17 | `siteNames` | `Collection<String>` | 站点名称集合 |
| 18 | `mapCodes` | `Collection<String>` | 地图编号列表 |
| 19 | `areaCode` | String | 区域编号 |
| 20 | `areaCodes` | `Collection<String>` | 区域编号列表 |
| 21 | `siteType` | String | 站点类型 |
| 22 | `siteTypes` | `Collection<String>` | 站点类型(地图元素类型)集合 |
| 23 | `taskChainType` | String | 任务类型 |
| 24 | `replenishCarrier` | String | 是否自动补充载具 0:否；1：是 |
| 25 | `targetRouteParam` | String | 自动补充载具来源 |
| 26 | `carrierDir` | String | 方向 |
| 27 | `upLeftCooX` | Integer | 左上角X坐标 |
| 28 | `upLeftCooY` | Integer | 左上角Y坐标 |
| 29 | `downRightCooX` | Integer | 右下角X坐标 |
| 30 | `downRightCooY` | Integer | 右下角Y坐标 |
| 31 | `codeNameDifferent` | Boolean | 编号和名称不相同 |
| 32 | `haveHolder` | Integer | 是否有支架 |

<a id="opensdksitestatusparam"></a>
<a id="param-opensdksitestatusparam"></a>
## OpenSdkSiteStatusParam

基线类：`robot.glory.tas.module.status.param.SiteStatusParam`

| 项目 | 内容 |
| --- | --- |
| 字段总数 | 41 |
| 继承来源 | `BaseParam`, `SiteStatusParam` |

| # | 字段名 | 类型 | 说明 |
| --- | --- | --- | --- |
| 1 | `likeFlag` | Boolean |  |
| 2 | `lockFlag` | Boolean |  |
| 3 | `rowNum` | Integer |  |
| 4 | `page` | [OpenSdkPageParameterDTO](dto.md#dto-opensdkpageparameterdto) |  |
| 5 | `langType` | String |  |
| 6 | `checkSort` | Boolean |  |
| 7 | `uuid` | String | UUID |
| 8 | `siteCode` | String | 地图数据编号(地图编号+X坐标+Y坐标)1 |
| 9 | `siteName` | String | 站点名称 |
| 10 | `carrierCode` | String | 搬运对象编号 |
| 11 | `carrierDir` | String | 当前记录的货架方向 |
| 12 | `carrierType` | String | 搬运对象类型 载具搬运对象 OR 普通搬运对象 |
| 13 | `carrierCategory` | String | 搬运对象子类型 货架、料箱、托盘、车、包裹等 |
| 14 | `temporaryCarrier` | Integer | 是否临时搬运对象 |
| 15 | `dataLabel` | String | 自定义数据标签 |
| 16 | `inCapacity` | Integer | 可入库容量 |
| 17 | `outCapacity` | Integer | 可出库容量 |
| 18 | `lockedOutCapacity` | Integer | 出库锁定容量 |
| 19 | `lockedInCapacity` | Integer | 入库锁定容量 |
| 20 | `indLock` | Integer | 锁定标记(0未锁定) |
| 21 | `lockSource` | String | 锁定源, 任务生成时锁定, 使用任务单号 |
| 22 | `subLockSource` | String | 锁定的子任务编呈 |
| 23 | `updateTime` | OffsetDateTime | 更新日期 |
| 24 | `createUser` | String |  |
| 25 | `updateUser` | String |  |
| 26 | `mapCode` | String |  |
| 27 | `stackCode` | String | 巷道编号 |
| 28 | `areaCode` | String | 区域编号 |
| 29 | `siteType` | String | 站点类型 |
| 30 | `hasCarrier` | String | 区分有货架的站点还是全部站点 |
| 31 | `noCarrierCode` | Boolean | 无载具号 |
| 32 | `noLockSource` | Boolean | 无锁定源 |
| 33 | `uuids` | `Collection<String>` | *************Collection*************\*\*\*\*\*\* |
| 34 | `siteCodes` | `Collection<String>` | *************Collection*************\*\*\*\*\*\* |
| 35 | `siteNames` | `Collection<String>` | *************Collection*************\*\*\*\*\*\* |
| 36 | `areaCodes` | `Collection<String>` | *************Collection*************\*\*\*\*\*\* |
| 37 | `mapCodes` | `Collection<String>` | *************Collection*************\*\*\*\*\*\* |
| 38 | `carrierCodes` | `Collection<String>` | *************Collection*************\*\*\*\*\*\* |
| 39 | `carrierTypes` | `Collection<String>` | *************Collection*************\*\*\*\*\*\* |
| 40 | `carrierCategorys` | `Collection<String>` | *************Collection*************\*\*\*\*\*\* |
| 41 | `lockSources` | `Collection<String>` | *************Collection*************\*\*\*\*\*\* |

<a id="opensdkslammapparam"></a>
<a id="param-opensdkslammapparam"></a>
## OpenSdkSlamMapParam

基线类：`robot.glory.cms.param.SlamMapParam`

| 项目 | 内容 |
| --- | --- |
| 字段总数 | 17 |
| 继承来源 | `BaseParam`, `SlamMapParam` |

| # | 字段名 | 类型 | 说明 |
| --- | --- | --- | --- |
| 1 | `likeFlag` | Boolean |  |
| 2 | `lockFlag` | Boolean |  |
| 3 | `rowNum` | Integer |  |
| 4 | `page` | [OpenSdkPageParameterDTO](dto.md#dto-opensdkpageparameterdto) |  |
| 5 | `langType` | String |  |
| 6 | `checkSort` | Boolean |  |
| 7 | `id` | String | id |
| 8 | `navType` | String |  |
| 9 | `slamMapCode` | String |  |
| 10 | `slamMapName` | String | 名称 |
| 11 | `ids` | `Collection<Integer>` |  |
| 12 | `elcMapCode` | String | 地图编号 |
| 13 | `mapCodes` | `Collection<String>` |  |
| 14 | `slamMapVersion` | Integer | 版本号 |
| 15 | `limit` | Integer |  |
| 16 | `subFileName` | String |  |
| 17 | `slamMapVersionReal` | Integer |  |

<a id="opensdkslotbindparam"></a>
<a id="param-opensdkslotbindparam"></a>
## OpenSdkSlotBindParam

基线类：`robot.glory.tas.frame.model.fixresource.slot.dto.param.SlotBindParam`

| 项目 | 内容 |
| --- | --- |
| 字段总数 | 17 |
| 自身字段 | 17 个 |

| # | 字段名 | 类型 | 说明 |
| --- | --- | --- | --- |
| 1 | `headerParam` | OpenSdkHeaderParam | HTTP头部参数 |
| 2 | `slotCategory` | String |  |
| 3 | `slotCode` | String |  |
| 4 | `carrierCategory` | String |  |
| 5 | `carrierType` | String |  |
| 6 | `carrierCode` | String |  |
| 7 | `carrierDir` | Integer |  |
| 8 | `carrierHeight` | Integer |  |
| 9 | `temporary` | Integer |  |
| 10 | `colCount` | Integer |  |
| 11 | `stackLabel` | String |  |
| 12 | `invoke` | String |  |
| 13 | `extra` | [OpenSdkExtra](info.md#info-opensdkextra) | 自定义扩展字段 |
| 14 | `areaCode` | String | 站点所属区域编号，绑定解绑通知上层时使用该字段 |
| 15 | `checkCarrierTask` | String | 是否校验载具有任务 |
| 16 | `upperCarriers` | List&lt;[OpenSdkSlotBindCarrier](info.md#info-opensdkslotbindcarrier)&gt; | 只做解绑的时候通知第三方 |
| 17 | `slotName` | String | 站点/仓位名称 |

<a id="opensdkslotlayerparam"></a>
<a id="param-opensdkslotlayerparam"></a>
## OpenSdkSlotLayerParam

基线类：`robot.glory.tas.module.status.param.SlotLayerParam`

| 项目 | 内容 |
| --- | --- |
| 字段总数 | 44 |
| 继承来源 | `BaseParam`, `SlotLayerParam` |

| # | 字段名 | 类型 | 说明 |
| --- | --- | --- | --- |
| 1 | `likeFlag` | Boolean |  |
| 2 | `lockFlag` | Boolean |  |
| 3 | `rowNum` | Integer |  |
| 4 | `page` | [OpenSdkPageParameterDTO](dto.md#dto-opensdkpageparameterdto) |  |
| 5 | `langType` | String |  |
| 6 | `checkSort` | Boolean |  |
| 7 | `slotLayerCode` | String | 存储层次编号 |
| 8 | `slotCode` | String | 存储对象编号 |
| 9 | `colCount` | Integer | 行数 |
| 10 | `slotCategory` | String | 存储对象类型 |
| 11 | `cooZ` | Float | Z轴高度 |
| 12 | `inOutLock` | String | 标识出库或入库锁定 |
| 13 | `lockSource` | String | 锁定源, 任务生成时锁定, 使用任务单号 |
| 14 | `subLockSource` | String | 锁定的子任务编号 |
| 15 | `executeStatus` | String | 执行状态：空闲\|已分配任务\|已举升\|在途\|占用状态 |
| 16 | `parentCarrierCode` | String | 父搬运对象编号 |
| 17 | `parentSlotLayerCode` | String | 父编号 |
| 18 | `carrierCode` | String | 搬运对象编号 |
| 19 | `carrierDir` | String | 当前记录的货架方向 |
| 20 | `carrierType` | String | 搬运对象类型 载具搬运对象 OR 普通搬运对象 |
| 21 | `carrierCategory` | String | 搬运对象子类型 货架、料箱、托盘、车、包裹等 |
| 22 | `temporaryCarrier` | Integer | 是否临时搬运对象 |
| 23 | `efStatus` | Integer | 空满状态 |
| 24 | `liftStatus` | Integer | 是否被举升状态(AGV上)， 1:是， 0：否 |
| 25 | `dataLabel` | String | 自定义数据标签 |
| 26 | `updateTime` | OffsetDateTime | 更新日期 |
| 27 | `createUser` | String | 空满状态 |
| 28 | `updateUser` | String | 空满状态 |
| 29 | `notSubLockSource` | String | 锁定的子任务编呈 |
| 30 | `notSlotCode` | String | 存储对象编号 |
| 31 | `notCarrierCode` | String | 不是该搬运对象编号 |
| 32 | `noSubLock` | Boolean | 没有子任务锁 |
| 33 | `upperColCount` | Integer | 大于等于此行数 |
| 34 | `stackCode` | String | 巷道编号 |
| 35 | `mapCode` | String | 地图编号 |
| 36 | `inOutLocks` | `Collection<String>` | 标识出库或入库锁定列表 |
| 37 | `slotCodes` | `Collection<String>` | 存储对象编号列表 |
| 38 | `carrierCodes` | `Collection<String>` | 存储对象编号列表 |
| 39 | `lockSources` | `Collection<String>` | 存储对象编号列表 |
| 40 | `subLockSources` | `Collection<String>` | 存储对象编号列表 |
| 41 | `carrierTypes` | `Collection<String>` | 存储对象编号列表 |
| 42 | `carrierCategorys` | `Collection<String>` | 存储对象编号列表 |
| 43 | `executeStatusList` | `Collection<String>` | 存储对象编号列表 |
| 44 | `slotLayerCodes` | `Collection<String>` | 存储对象编号列表 |

<a id="opensdkstackdetailparam"></a>
<a id="param-opensdkstackdetailparam"></a>
## OpenSdkStackDetailParam

基线类：`robot.glory.cms.param.StackDetailParam`

| 项目 | 内容 |
| --- | --- |
| 字段总数 | 13 |
| 继承来源 | `BaseParam`, `StackDetailParam` |

| # | 字段名 | 类型 | 说明 |
| --- | --- | --- | --- |
| 1 | `likeFlag` | Boolean |  |
| 2 | `lockFlag` | Boolean |  |
| 3 | `rowNum` | Integer |  |
| 4 | `page` | [OpenSdkPageParameterDTO](dto.md#dto-opensdkpageparameterdto) |  |
| 5 | `langType` | String |  |
| 6 | `checkSort` | Boolean |  |
| 7 | `siteCode` | String | 站点编号 |
| 8 | `stackCode` | String | 巷道编号 |
| 9 | `siteType` | String | 站点类型(巷道头、巷道缓存区、巷道尾) |
| 10 | `siteCodes` | `Collection<String>` | 站点编号集合 |
| 11 | `stackCodes` | `Collection<String>` | 站点编号集合 |
| 12 | `mapCode` | String | 地图编号 |
| 13 | `limit` | Integer | 地图编号 |

<a id="opensdkstacklinestatusparam"></a>
<a id="param-opensdkstacklinestatusparam"></a>
## OpenSdkStackLineStatusParam

基线类：`robot.glory.tas.module.status.param.StackLineStatusParam`

| 项目 | 内容 |
| --- | --- |
| 字段总数 | 20 |
| 继承来源 | `BaseParam`, `StackLineStatusParam` |

| # | 字段名 | 类型 | 说明 |
| --- | --- | --- | --- |
| 1 | `likeFlag` | Boolean |  |
| 2 | `lockFlag` | Boolean |  |
| 3 | `rowNum` | Integer |  |
| 4 | `page` | [OpenSdkPageParameterDTO](dto.md#dto-opensdkpageparameterdto) |  |
| 5 | `langType` | String |  |
| 6 | `checkSort` | Boolean |  |
| 7 | `siteCode` | String | 地图数据编号 |
| 8 | `lockSource` | String | 锁定源 |
| 9 | `inOutLock` | String | 标识出库或入库锁定 |
| 10 | `stackCode` | String | 巷道编号 |
| 11 | `stackName` | String | 巷道名称 |
| 12 | `bufferSeq` | Integer | 序列 |
| 13 | `hasCarrier` | Integer | 是否有货架 |
| 14 | `mapCode` | String |  |
| 15 | `labelValue` | String | 特征值 |
| 16 | `stackCodes` | `Collection<String>` | *************Collection*************\*\*\*\*\*\* |
| 17 | `siteCodes` | `Collection<String>` | *************Collection*************\*\*\*\*\*\* |
| 18 | `lockSources` | `Collection<String>` | *************Collection*************\*\*\*\*\*\* |
| 19 | `labelValues` | `Collection<String>` | *************Collection*************\*\*\*\*\*\* |
| 20 | `sort` | String | *************Collection*************\*\*\*\*\*\* |

<a id="opensdkstackparam"></a>
<a id="param-opensdkstackparam"></a>
## OpenSdkStackParam

基线类：`robot.glory.cms.param.StackParam`

| 项目 | 内容 |
| --- | --- |
| 字段总数 | 21 |
| 继承来源 | `BaseParam`, `StackParam` |

| # | 字段名 | 类型 | 说明 |
| --- | --- | --- | --- |
| 1 | `likeFlag` | Boolean |  |
| 2 | `lockFlag` | Boolean |  |
| 3 | `rowNum` | Integer |  |
| 4 | `page` | [OpenSdkPageParameterDTO](dto.md#dto-opensdkpageparameterdto) |  |
| 5 | `langType` | String |  |
| 6 | `checkSort` | Boolean |  |
| 7 | `stackCode` | String | 巷道编号 |
| 8 | `stackName` | String | 巷道别称 |
| 9 | `stackCodes` | `Collection<String>` | 巷道编号集合 |
| 10 | `stackNames` | `Collection<String>` | 巷道编号集合 |
| 11 | `mapCode` | String | 地图编号 |
| 12 | `siteCode` | String | 站点编号 |
| 13 | `siteCodes` | `List<String>` | 站点编号 |
| 14 | `labelValue` | String | 巷道特征值 |
| 15 | `labelValues` | `Collection<String>` | 特征值集合 |
| 16 | `inOutType` | String | 进出方式 |
| 17 | `orgCode` | String | 组织编号\* |
| 18 | `orgCodes` | `Collection<String>` | 组织编号\* |
| 19 | `areaCode` | String | 区域编号 |
| 20 | `manual` | Integer | 区域编号 |
| 21 | `areaCodes` | `Collection<String>` | 区域编号 |

<a id="opensdkstackstatusparam"></a>
<a id="param-opensdkstackstatusparam"></a>
## OpenSdkStackStatusParam

基线类：`robot.glory.tas.module.status.param.StackStatusParam`

| 项目 | 内容 |
| --- | --- |
| 字段总数 | 21 |
| 继承来源 | `BaseParam`, `StackStatusParam` |

| # | 字段名 | 类型 | 说明 |
| --- | --- | --- | --- |
| 1 | `likeFlag` | Boolean |  |
| 2 | `lockFlag` | Boolean |  |
| 3 | `rowNum` | Integer |  |
| 4 | `page` | [OpenSdkPageParameterDTO](dto.md#dto-opensdkpageparameterdto) |  |
| 5 | `langType` | String |  |
| 6 | `checkSort` | Boolean |  |
| 7 | `stackCode` | String | 巷道编号 |
| 8 | `stackName` | String | 巷道名称 |
| 9 | `inCapacity` | Integer | 可入库容量 |
| 10 | `outCapacity` | Integer | 可出库容量 |
| 11 | `lockedOutCapacity` | Integer | 出库锁定容量 |
| 12 | `lockedInCapacity` | Integer | 入库锁定容量 |
| 13 | `labelValue` | String | 巷道特征值 |
| 14 | `updateTime` | OffsetDateTime | 更新日期 |
| 15 | `createUser` | String |  |
| 16 | `updateUser` | String |  |
| 17 | `mapCode` | String |  |
| 18 | `stackCodes` | `Collection<String>` | *************Collection*************\*\*\*\*\*\* |
| 19 | `stackNames` | `Collection<String>` | *************Collection*************\*\*\*\*\*\* |
| 20 | `mapCodes` | `Collection<String>` | *************Collection*************\*\*\*\*\*\* |
| 21 | `labelValues` | `Collection<String>` | *************Collection*************\*\*\*\*\*\* |

<a id="opensdkstationplanparam"></a>
## OpenSdkStationPlanParam

基线类：`robot.glory.cms.common.BaseParam`

| 项目 | 内容 |
| --- | --- |
| 字段总数 | 18 |
| 自身字段 | 12 个 |
| 继承来源 | `BaseParam` |

| # | 字段名 | 类型 | 说明 |
| --- | --- | --- | --- |
| 1 | `code` | String |  |
| 2 | `name` | String |  |
| 3 | `mapCode` | String | 地图编号 |
| 4 | `cooList` | List&lt;[Coordinate](#opensdkstationplanparam-coordinate)&gt; | 待设置的点位列表 |
| 5 | `status` | Integer | 当前状态 |
| 6 | `startWorkTime` | String |  |
| 7 | `endWorkTime` | String |  |
| 8 | `timeZone` | String | 时区 |
| 9 | `planType` | String | 方案类型 |
| 10 | `codes` | `Collection<String>` | 方案类型 |
| 11 | `mapCodes` | `Collection<String>` | 方案类型 |
| 12 | `codeList` | `List<String>` | 变更方案状态或删除方案时使用 |
| 13 | `likeFlag` | Boolean |  |
| 14 | `lockFlag` | Boolean |  |
| 15 | `rowNum` | Integer |  |
| 16 | `page` | [OpenSdkPageParameterDTO](dto.md#dto-opensdkpageparameterdto) |  |
| 17 | `langType` | String |  |
| 18 | `checkSort` | Boolean |  |

<a id="opensdkstationplanparam-coordinate"></a>
### OpenSdkStationPlanParam.Coordinate

| # | 字段名 | 类型 | 说明 |
| --- | --- | --- | --- |
| 1 | `cooX` | Float | X坐标 |
| 2 | `cooY` | Float | Y坐标 |

<a id="opensdksubmitparam"></a>
<a id="param-opensdksubmitparam"></a>
## OpenSdkSubmitParam

基线类：`robot.glory.tas.frame.model.task.dto.param.SubmitParam`

| 项目 | 内容 |
| --- | --- |
| 字段总数 | 15 |
| 自身字段 | 15 个 |

| # | 字段名 | 类型 | 说明 |
| --- | --- | --- | --- |
| 1 | `headerParam` | OpenSdkHeaderParam | HTTP头部参数 |
| 2 | `taskType` | String | 任务类型<br>在物流机器人调度系统配置，封装了与业务系统无关的内部调度逻辑。<br>可扩展的枚举值。<br>预制枚举值（任务编排编号）：<br>PF-LMR-COMMON<br>搬运，一至数个执行步骤。 |
| 3 | `targetRoute` | `List<OpenSdkTargetRoute>` | 执行步骤集合。<br>本次任务机器人需要执行的关键路径，如货架起点A至出库工作台B |
| 4 | `initPriority` | Integer | 任务执行的初始优先顺序，数值越大，优先级越高。但机器人调度系统会根据任务繁忙程度，机器人的工作状态，以及其他优先级修正条件，进行综合判定后，实时动态调整任务实际的优先级数值。范围：1~120 |
| 5 | `liftCode` | String | 电梯编号 |
| 6 | `deadline` | OffsetDateTime | 任务截止时间，任务优先级修正条件之一。截止时间之前需要任务执行完成, 超过时间后，系统会将任务单做出超时提示。格式：2021-04-04T12:23:55Z。 |
| 7 | `expectedStartTime` | OffsetDateTime | 任务预期开始时间，该字段用于下发任务时需要将任务插入之前时间点去执行，也就是后续任务分配需要优先执行该任务。<br>格式：2021-04-04T12:23:55Z。<br>与当前时间间隔越久优先级越高<br>预期开始时间不能小于任务截止时间。 |
| 8 | `robotType` | String | 要求调度系统仅在当前指定的范围内选择机器人执行该任务。<br>可能出现任务与机器人类型不匹配的异常，需要业务系统确保任务与机器人类型的匹配。<br>如果不指定，则调度系统会在所有可用机器人的范围内寻找最优方案。<br>固定枚举值：<br>GROUPS<br>机器人资源组编号<br>ROBOTS<br>机器人编号 |
| 9 | `robotCode` | `List<String>` | 与robotType匹配的资源类型唯一标识<br>4.3.5版本支持多个车号,与RCS确认,车号最多支持10个 |
| 10 | `extra` | [OpenSdkExtra](info.md#info-opensdkextra) | 自定义扩展字段 |
| 11 | `groupCode` | String | 组编号 |
| 12 | `interrupt` | int | 能否打断，<br>1:可打断<br>该货架中途有其他任务时，打断当前任务。<br>0:不可打断<br>该货架中途有其他任务时，不能打断当前任务。默认不可打断。 |
| 13 | `robotTaskCode` | String | 外部任务唯一编号,如果为空，系统生成任务号并返回。 |
| 14 | `startStack` | String | 是否算法挑选巷道: <br>1: 是<br>0: 否 |
| 15 | `sourceType` | String | 来源类型:<br>预制枚举值:<br>CUSTOM: 用户通过接口生成<br>SOFT_CANCEL: 软取消生成<br>WATER_LEVEL: 水位 |

<a id="opensdksubtaskparam"></a>
<a id="param-opensdksubtaskparam"></a>
## OpenSdkSubTaskParam

基线类：`robot.glory.cms.common.BaseParam`

| 项目 | 内容 |
| --- | --- |
| 字段总数 | 116 |
| 自身字段 | 110 个 |
| 继承来源 | `BaseParam` |

| # | 字段名 | 类型 | 说明 |
| --- | --- | --- | --- |
| 1 | `amrCategory` | String | AMR系列 |
| 2 | `seqTask` | Integer | 是否顺序出库，1:是， 0:否 |
| 3 | `startStackCode` | String | 起点巷道编号 |
| 4 | `endStackCode` | String | 终点巷道编号 |
| 5 | `assign` | Integer | 是否已认领 |
| 6 | `nodeId` | String | 哪个节点生成的子任务 |
| 7 | `nodeName` | String | 节点名称 |
| 8 | `temporaryItem` | Integer | 是否临时搬运对象 |
| 9 | `groupSeq` | String | 按组顺序出库 |
| 10 | `amrStatus` | String | 小车执行状态, 任务开始, 走出储位, 任务完成 |
| 11 | `subTaskCode` | String | 子任务编号，对应流程实例的节点任务编号 |
| 12 | `taskNodeType` | String | 任务节点类型，对应流程实例的节点任务类型，如搬运任务节点，设备任务节点，外设任务节点。 |
| 13 | `subTaskType` | String | 搬运任务类型，对应CMS12个任务模板任务组节点，以及10个设备任务类型 |
| 14 | `taskChainCode` | String | 任务链编号, 对应流程实例编号 |
| 15 | `taskChainType` | String | 任务链类型，对应流程定义编号 |
| 16 | `businessKey` | String | 业务编号，对应流程实例的业务键，与流程实例编号一一对应 |
| 17 | `subTaskGroupCode` | String | 任务组编号，一个任务组，如按组顺序出库 |
| 18 | `parentTaskCode` | String | 顺序出库父编号 |
| 19 | `sequenceId` | Long | 顺序出库序列 |
| 20 | `taskStatus` | String | 任务状态(1:已创建，2:已发送， 5：已取消， 9：已完成) |
| 21 | `applyStatus` | String | 申请状态 |
| 22 | `interrupt` | Integer | 任务能够被打断， 能被打断的任务， 接收到打断消息后， 载具不用背到目标点，任务直接完成。 |
| 23 | `interruptSubTaskCode` | String | 打断该任务的任务编号 |
| 24 | `startSiteType` | String | 存储区、电梯、称重、工作站等) |
| 25 | `endSiteType` | String | 存储区、电梯、称重、工作站) |
| 26 | `endSiteCode` | String | 表达式) |
| 27 | `amrType` | String | 车型 |
| 28 | `amrCode` | String | AMR编号，任务开始时记录设备编号 |
| 29 | `orgCode` | String | 组织编号 |
| 30 | `mapCode` | String | 该节点任务的起点地图编号 |
| 31 | `endMapCode` | String | 该节点任务的终点地图编号 |
| 32 | `priority` | Integer | 任务优先级 |
| 33 | `subTaskGenParam` | String | 子任务生成参数 |
| 34 | `subTaskMsg` | String | 任务执行消息(已解析，待下发给RCS或WCS) |
| 35 | `restartX` | Double | 重发任务的x坐标 |
| 36 | `restartY` | Double | 重发任务的y坐标 |
| 37 | `cancelSubTaskCode` | String | 取消的任务编号，换车时使用 |
| 38 | `switchSubTaskCode` | String | 切换终点的子任务编号 |
| 39 | `cancelType` | String | 取消类型区分 cancelTypeEnum |
| 40 | `cancelFlag` | String | 取消标志 cancelFlagEnum |
| 41 | `customField` | String | 自定义字段, 存JSON格式 |
| 42 | `notify` | String | 是否通知业务系统 |
| 43 | `notifyEvents` | String | 通知事件(任务开始、走出储位、任务完成、任务取消、滚动开始时，进入排队区时) |
| 44 | `notifySystems` | String | 通知的业务系统，可选择多个 |
| 45 | `taskGroupCode` | String | 任务组编号，一个任务组，如按组分配 |
| 46 | `carrierCode` | String | 搬运的搬运对象，可以是载具，也可以是货物(CAR\包裹) |
| 47 | `carrierType` | String | 搬运对象类型(载具 或者 普通) |
| 48 | `carrierCategory` | String | 如果是载具, 子类型为(货架、托盘、料箱)，如果为普通，子类型为(CAR，包裹) |
| 49 | `carrierStartDir` | String | 搬运对象起点搬运方向 |
| 50 | `carrierEndDir` | String | 搬运对象终点搬运方向 |
| 51 | `temporaryCarrier` | Integer | 是否临时搬运对象 |
| 52 | `seqId` | Long | 顺序出库序列 |
| 53 | `rootPiCode` | String | 根流程实例编号 |
| 54 | `startSlotCode` | String | 起始站点编号 |
| 55 | `startSlotCategory` | String | 起始槽类型(slot or bin) |
| 56 | `rootPdCode` | String | 根流程定义编号 |
| 57 | `endSlotCode` | String | 终点站点编号 |
| 58 | `endSlotCategory` | String | 终点槽类型(slot or bin) |
| 59 | `sourceEndSlotCode` | String | 原始终点站点编号 |
| 60 | `sourceEndSlotCategory` | String | 原始终点站点类型(slot or bin) |
| 61 | `amrStartDir` | String | 任务起始点方向 |
| 62 | `amrEndDir` | String | 任务终点方向 |
| 63 | `startSlotCodes` | `List<String>` | 起始站点列表 |
| 64 | `endSlotCodes` | `List<String>` | 终点站点列表 |
| 65 | `notifyFlag` | Integer | 是否通知业务系统 |
| 66 | `notifyEventCode` | String | 通知事件(任务开始、走出储位、任务完成、任务取消、滚动开始时，进入排队区时) 格式:(start,outbin,end) |
| 67 | `labelValue` | String | 标签 |
| 68 | `createUser` | String | 终点站点列表 |
| 69 | `updateUser` | String | 终点站点列表 |
| 70 | `amrAction` | String | 设备作动（如是否同时滚动，是否空满交换） |
| 71 | `sourceMsg` | String | 设备动作的原始报文体，可在设备任务节点中修改 |
| 72 | `roundDegree` | String | 旋转度数 |
| 73 | `rollerIndex` | String | 辊筒编号 |
| 74 | `liftPod` | Integer | 是否举货架（仓储报文） |
| 75 | `remark` | String | 子任务的自动备注信息 |
| 76 | `trustRcsCarrierPos` | Integer | 是否信任rcs起点 |
| 77 | `specialFlag` | String | 子任务是否是因为没储位不下发 还是排队数满了未下发 |
| 78 | `notInTaskStatus` | `List<String>` | 不在任务状态 |
| 79 | `startTime` | String | 开始时间 |
| 80 | `endTime` | String | 结束时间 |
| 81 | `startUpdateTime` | String | 开始更新时间 |
| 82 | `endUpdateTime` | String | 结束更新时间 |
| 83 | `subTaskCodes` | `Collection<String>` | *************Collection*************\*\*\*\*\*\* |
| 84 | `interruptSubTaskCodes` | `Collection<String>` | *************Collection*************\*\*\*\*\*\* |
| 85 | `taskChainCodes` | `Collection<String>` | *************Collection*************\*\*\*\*\*\* |
| 86 | `businessKeys` | `Collection<String>` | *************Collection*************\*\*\*\*\*\* |
| 87 | `carrierCodes` | `Collection<String>` | *************Collection*************\*\*\*\*\*\* |
| 88 | `carrierTypeList` | `Collection<String>` | *************Collection*************\*\*\*\*\*\* |
| 89 | `carrierCategoryList` | `Collection<String>` | *************Collection*************\*\*\*\*\*\* |
| 90 | `amrCodes` | `Collection<String>` | *************Collection*************\*\*\*\*\*\* |
| 91 | `taskStatusList` | `Collection<String>` | *************Collection*************\*\*\*\*\*\* |
| 92 | `taskChainTypes` | `Collection<String>` | *************Collection*************\*\*\*\*\*\* |
| 93 | `applyStatusList` | `Collection<String>` | *************Collection*************\*\*\*\*\*\* |
| 94 | `mapCodeList` | `Collection<String>` | *************Collection*************\*\*\*\*\*\* |
| 95 | `endMapCodeList` | `Collection<String>` | *************Collection*************\*\*\*\*\*\* |
| 96 | `amrTypeList` | `Collection<String>` | *************Collection*************\*\*\*\*\*\* |
| 97 | `amrCategoryList` | `Collection<String>` | *************Collection*************\*\*\*\*\*\* |
| 98 | `startSlotCategoryList` | `Collection<String>` | *************Collection*************\*\*\*\*\*\* |
| 99 | `endSlotCategoryList` | `Collection<String>` | *************Collection*************\*\*\*\*\*\* |
| 100 | `startStackCodeList` | `Collection<String>` | *************Collection*************\*\*\*\*\*\* |
| 101 | `endStackCodeList` | `Collection<String>` | *************Collection*************\*\*\*\*\*\* |
| 102 | `sourceEndSlotCodeList` | `Collection<String>` | *************Collection*************\*\*\*\*\*\* |
| 103 | `sourceEndSlotCategoryList` | `Collection<String>` | *************Collection*************\*\*\*\*\*\* |
| 104 | `switchSubTaskCodeList` | `Collection<String>` | *************Collection*************\*\*\*\*\*\* |
| 105 | `needHistory` | Boolean | 是否取历史数据 |
| 106 | `needUnion` | Boolean | 是否连表查询 |
| 107 | `noAmrCode` | Boolean |  |
| 108 | `cobot` | String | 合车任务，AMR编号 |
| 109 | `startSlotName` | String | 起点站点名称 |
| 110 | `endSlotName` | String | 终点站点名称 |
| 111 | `likeFlag` | Boolean |  |
| 112 | `lockFlag` | Boolean |  |
| 113 | `rowNum` | Integer |  |
| 114 | `page` | [OpenSdkPageParameterDTO](dto.md#dto-opensdkpageparameterdto) |  |
| 115 | `langType` | String |  |
| 116 | `checkSort` | Boolean |  |

<a id="opensdksyncsiteparam"></a>
<a id="param-opensdksyncsiteparam"></a>
## OpenSdkSyncSiteParam

基线类：`robot.glory.tas.frame.msg.v3.api.param.SyncSiteParam`

| 项目 | 内容 |
| --- | --- |
| 字段总数 | 8 |
| 自身字段 | 3 个 |

| # | 字段名 | 类型 | 说明 |
| --- | --- | --- | --- |
| 1 | `mapDataCode` | String | 地图数据(站点编号) |
| 2 | `mapShortName` | String | 地图简称(地图编号) |
| 3 | `dataTyp` | String | 地图元素类型(站点类型) |
| 4 | reqCode | String | 请求编号（同一请求重复提交使用同一编号，必填） |
| 5 | reqTime | String | 请求时间戳（格式: yyyy-MM-dd HH:mm:ss） |
| 6 | clientCode | String | 客户端编号 |
| 7 | tokenCode | String | 令牌编号 |
| 8 | needReqCode | String | 是否传请求号（1表示不需要传） |

<a id="opensdktaskchainparam"></a>
<a id="param-opensdktaskchainparam"></a>
## OpenSdkTaskChainParam

基线类：`robot.glory.tas.module.task.param.TaskChainParam`

| 项目 | 内容 |
| --- | --- |
| 字段总数 | 77 |
| 自身字段 | 71 个 |
| 继承来源 | `BaseParam` |

| # | 字段名 | 类型 | 说明 |
| --- | --- | --- | --- |
| 1 | `taskChainCode` | String | 任务链编号 |
| 2 | `businessKey` | String | 业务编号，对应流程实例的业务键，与流程实例编号一一对应 |
| 3 | `piCode` | String | 流程实例编号(process instance) (任务流程编号) |
| 4 | `taskChainType` | String | 任务链类型，对应流程定义编号(任务流程类型) |
| 5 | `processDefId` | String | 流程定义ID |
| 6 | `taskGroupCode` | String | 任务组编号，一个任务组，如按组顺序出库 |
| 7 | `groupSeq` | Long | 按组顺序出库 |
| 8 | `seqTask` | Integer | 是否顺序出库 |
| 9 | `parentTaskCode` | String | 顺序出库父编号 |
| 10 | `seqId` | Integer | 顺序出库序列 |
| 11 | `amrCode` | String | AMR编号，任务开始时记录设备编号 |
| 12 | `taskStatus` | String | 任务状态(1:已创建，2:已执行， 5：已取消， 9：已完成，10 : 已打断) |
| 13 | `maxTime` | Integer | 流程最大执行时间S (超时时长) |
| 14 | `priority` | Integer | 任务优先级 |
| 15 | `taskGenParam` | String | 任务链生成参数 |
| 16 | `mapCode` | String | 地图编号 |
| 17 | `startSlotCode` | String | 起始站点编号 |
| 18 | `endSlotCode` | String | 终点站点编号 |
| 19 | `needLink` | Boolean | 是否需要连表 |
| 20 | `carrierCode` | String | 载具编号 |
| 21 | `crossMapResources` | String | 关联电梯编号 |
| 22 | `startCreateTime` | String |  |
| 23 | `endCreateTime` | String |  |
| 24 | `startCompleteTime` | String |  |
| 25 | `endCompleteTime` | String |  |
| 26 | `notInTaskStatus` | `Collection<String>` | 不在任务状态 |
| 27 | `notTaskChainCodes` | `Collection<String>` | 不在任务状态 |
| 28 | `taskChainCodes` | `Collection<String>` | *************Collection*************\*\*\*\*\*\* |
| 29 | `taskChainTypes` | `Collection<String>` | *************Collection*************\*\*\*\*\*\* |
| 30 | `seqOuts` | `Collection<String>` | *************Collection*************\*\*\*\*\*\* |
| 31 | `seqIds` | `Collection<String>` | *************Collection*************\*\*\*\*\*\* |
| 32 | `seqTasks` | `Collection<String>` | *************Collection*************\*\*\*\*\*\* |
| 33 | `amrCodes` | `Collection<String>` | *************Collection*************\*\*\*\*\*\* |
| 34 | `taskStatusList` | `Collection<String>` | *************Collection*************\*\*\*\*\*\* |
| 35 | `taskGroupCodes` | `Collection<String>` | *************Collection*************\*\*\*\*\*\* |
| 36 | `mapCodes` | `Collection<String>` | *************Collection*************\*\*\*\*\*\* |
| 37 | `piCodes` | `Collection<String>` | *************Collection*************\*\*\*\*\*\* |
| 38 | `carrierCodes` | `Collection<String>` | *************Collection*************\*\*\*\*\*\* |
| 39 | `crossMapResourcesList` | `Collection<String>` | *************Collection*************\*\*\*\*\*\* |
| 40 | `groupSeqs` | `Collection<Long>` | 按组顺序出库 |
| 41 | `createUserList` | `Collection<String>` | 按组顺序出库 |
| 42 | `lessGroupSeq` | Long | 是否存在比当前组序号小的任务 |
| 43 | `lessSeqId` | Long | 是否存在比当前任务序号小的任务 |
| 44 | `greaterGroupSeq` | Long | 是否存在比当前组序号大1号的任务 |
| 45 | `greaterSeqId` | Long | 是否存在比当前任务序号大1号的任务 |
| 46 | `targetType` | String | 目标类型, 支持 SITE, ZONE |
| 47 | `targetCode` | String | 目标路径编号 |
| 48 | `needHistory` | Boolean | 是否历史数据 |
| 49 | `migrate` | Boolean | 是否数据迁移业务 |
| 50 | `needUnion` | Boolean | 是否连表查询 |
| 51 | `startSlotCodes` | `List<String>` | 起始站点列表 |
| 52 | `endSlotCodes` | `List<String>` | 终点站点列表 |
| 53 | `startTaskStartTime` | String |  |
| 54 | `endTaskStartTime` | String |  |
| 55 | `dataLabel` | String | 自定义数据标签 |
| 56 | `startRouteType` | String | 起始站点类型 |
| 57 | `startRouteCode` | String | 起始站点值 |
| 58 | `endRouteType` | String | 终点站点类型 |
| 59 | `endRouteCode` | String | 终点站点类型 |
| 60 | `cobot` | String | 合车任务，AMR编号 |
| 61 | `hasCobot` | String | 存在合车AMR编号字段 |
| 62 | `strategyValue` | String | GROUP_SEQ枚举时采用如下策略 |
| 63 | `cancelReason` | String | 取消参数 |
| 64 | `traceId` | String | 链路ID |
| 65 | `createUser` | String | 创建用户 |
| 66 | `startRouteName` | String | 起始站点别名 |
| 67 | `endRouteName` | String | 终点站点别名 |
| 68 | `startEqptCode` | String | 起点外设编号 |
| 69 | `endEqptCode` | String | 终点外设编号 |
| 70 | `startRouteCodeList` | `List<String>` | 终点外设编号 |
| 71 | `endRouteCodeList` | `List<String>` | 终点外设编号 |
| 72 | `likeFlag` | Boolean |  |
| 73 | `lockFlag` | Boolean |  |
| 74 | `rowNum` | Integer |  |
| 75 | `page` | [OpenSdkPageParameterDTO](dto.md#dto-opensdkpageparameterdto) |  |
| 76 | `langType` | String |  |
| 77 | `checkSort` | Boolean |  |

<a id="opensdktaskpriority"></a>
<a id="param-opensdktaskpriority"></a>
## OpenSdkTaskPriority

基线类：`robot.glory.tas.frame.msg.v3.api.param.TaskPriority`

| 项目 | 内容 |
| --- | --- |
| 字段总数 | 2 |
| 继承来源 | `TaskPriority` |

| # | 字段名 | 类型 | 说明 |
| --- | --- | --- | --- |
| 1 | `taskCode` | String |  |
| 2 | `priority` | Integer |  |

<a id="opensdktaskpriorityparam"></a>
## OpenSdkTaskPriorityParam

基线类：`robot.glory.tas.frame.msg.v3.api.param.TaskPriorityParam`

| 项目 | 内容 |
| --- | --- |
| 字段总数 | 6 |
| 自身字段 | 1 个 |
| 继承来源 | `BaseParam` |

| # | 字段名 | 类型 | 说明 |
| --- | --- | --- | --- |
| 1 | `priorities` | List&lt;[OpenSdkTaskPriority](#param-opensdktaskpriority)&gt; |  |
| 2 | reqCode | String | 请求编号（同一请求重复提交使用同一编号，必填） |
| 3 | reqTime | String | 请求时间戳（格式: yyyy-MM-dd HH:mm:ss） |
| 4 | clientCode | String | 客户端编号 |
| 5 | tokenCode | String | 令牌编号 |
| 6 | needReqCode | String | 是否传请求号（1表示不需要传） |

<a id="opensdktaskqueryparam"></a>
<a id="param-opensdktaskqueryparam"></a>
## OpenSdkTaskQueryParam

基线类：`robot.glory.tas.frame.model.task.msg.gbt.api.query.dto.param.TaskQueryParam`

| 项目 | 内容 |
| --- | --- |
| 字段总数 | 2 |

| # | 字段名 | 类型 | 说明 |
| --- | --- | --- | --- |
| 1 | `headerParam` | OpenSdkHeaderParam | HTTP头部参数 |
| 2 | `robotTaskCode` | String | 任务编号 |

<a id="opensdktypevalue"></a>
<a id="param-opensdktypevalue"></a>
## OpenSdkTypeValue

基线类：`robot.glory.tas.frame.model.fixresource.route.dto.TypeValue`

| 项目 | 内容 |
| --- | --- |
| 字段总数 | 5 |
| 继承来源 | `TypeValue` |

| # | 字段名 | 类型 | 说明 |
| --- | --- | --- | --- |
| 1 | `type` | String |  |
| 2 | `code` | String |  |
| 3 | `name` | String | 目标别名 |
| 4 | `eqptCode` | String | 外设编号 |
| 5 | `eqptName` | String | 外设名称 |
