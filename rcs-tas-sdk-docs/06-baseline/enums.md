---
title: "枚举类"
section: "基线类封装"
type: category
source: "https://192.168.6.21/web/rcs/docs/sdk/#枚举类"
items: ["OpenSdkAmrCategoryEnum", "OpenSdkAreaCategoryEnum", "OpenSdkBinCategoryEnum", "OpenSdkCancelTypeEnum", "OpenSdkCarrierCategoryEnum", "OpenSdkCarrierExecuteStatusEnum", "OpenSdkContinueTriggerTypeEnum", "OpenSdkEqptTypeEnum", "OpenSdkErrorCodeTypeEnum", "OpenSdkGlobalTermEnum", "OpenSdkHeaderEnum", "OpenSdkLangTypeEnum", "OpenSdkMsgRcptStatusEnum", "OpenSdkPositionTypeEnum", "OpenSdkResourceRelationTypeEnum", "OpenSdkResourceTypeEnum", "OpenSdkRouteLabelEnum", "OpenSdkRouteTypeEnum", "OpenSdkSiteLockEnum", "OpenSdkSiteStoreTypeEnum", "OpenSdkSiteTypeEnum", "OpenSdkSlotBindEnum", "OpenSdkSlotCategoryEnum", "OpenSdkStackInOutLockEnum", "OpenSdkSubTaskStatusEnum", "OpenSdkTargetRouteEnum", "OpenSdkTargetRouteEnum.TargetRouteType", "OpenSdkTaskChainStatusEnum", "OpenSdkTasUnifyErrorCode", "OpenSdkTasUnifyErrorCode.GBT", "OpenSdkTasUnifyErrorCode.MODULE", "OpenSdkTrafficLightOperateEnum", "OpenSdkWhetherEnum", "OpenSdkZoneBanishEnum", "OpenSdkZoneBlockadeEnum"]
tags: ["枚举类"]
---

<a id="枚举类"></a>
# 枚举类

> 分区: 基线类封装 · 条目: 35 · 原页锚点: `枚举类`

## 目录

| 条目 | 说明 |
| --- | --- |
| [`OpenSdkAmrCategoryEnum`](#opensdkamrcategoryenum) | 基线类：robot.glory.cms.constant.AmrCategoryEnum |
| [`OpenSdkAreaCategoryEnum`](#opensdkareacategoryenum) | 基线类：robot.glory.tas.module.strategy.enums.AreaCategoryEnum |
| [`OpenSdkBinCategoryEnum`](#opensdkbincategoryenum) | 基线类：robot.glory.tas.module.strategy.enums.BinCategoryEnum |
| [`OpenSdkCancelTypeEnum`](#opensdkcanceltypeenum) | 基线类：robot.glory.tas.frame.model.task.enums.CancelTypeEnum |
| [`OpenSdkCarrierCategoryEnum`](#opensdkcarriercategoryenum) | 基线类：robot.glory.tas.frame.model.item.enums.CarrierCategoryEnum |
| [`OpenSdkCarrierExecuteStatusEnum`](#opensdkcarrierexecutestatusenum) | 基线类：robot.glory.tas.module.status.enums.CarrierExecuteStatusEnum |
| [`OpenSdkContinueTriggerTypeEnum`](#opensdkcontinuetriggertypeenum) | 基线类：robot.glory.tas.frame.model.task.enums.ContinueTriggerTypeEnum |
| [`OpenSdkEqptTypeEnum`](#opensdkeqpttypeenum) | 基线类：robot.glory.tas.frame.model.eqpt.enums.EqptTypeEnum |
| [`OpenSdkErrorCodeTypeEnum`](#opensdkerrorcodetypeenum) | 基线类：robot.glory.tas.frame.model.common.enums.ErrorCodeTypeEnum |
| [`OpenSdkGlobalTermEnum`](#opensdkglobaltermenum) | 基线类：robot.glory.tas.frame.common.i18n.GlobalTermEnum |
| [`OpenSdkHeaderEnum`](#opensdkheaderenum) | 基线类：robot.glory.framework.util.param.HeaderEnum |
| [`OpenSdkLangTypeEnum`](#opensdklangtypeenum) | 基线类：robot.glory.framework.locale.enums.LangTypeEnum |
| [`OpenSdkMsgRcptStatusEnum`](#opensdkmsgrcptstatusenum) | 基线类：robot.glory.tas.common.enums.MsgRcptStatusEnum |
| [`OpenSdkPositionTypeEnum`](#opensdkpositiontypeenum) | 基线类：robot.glory.tas.frame.msg.v3.enums.PositionTypeEnum |
| [`OpenSdkResourceRelationTypeEnum`](#opensdkresourcerelationtypeenum) | 基线类：robot.glory.cms.constant.ResourceRelationTypeEnum |
| [`OpenSdkResourceTypeEnum`](#opensdkresourcetypeenum) | 基线类：robot.glory.cms.constant.ResourceTypeEnum |
| [`OpenSdkRouteLabelEnum`](#opensdkroutelabelenum) | 基线类：robot.glory.tas.module.strategy.enums.RouteLabelEnum |
| [`OpenSdkRouteTypeEnum`](#opensdkroutetypeenum) | 基线类：robot.glory.tas.module.strategy.enums.RouteTypeEnum |
| [`OpenSdkSiteLockEnum`](#opensdksitelockenum) | 基线类：robot.glory.tas.frame.model.fixresource.slot.msg.enums.SiteLockEnum |
| [`OpenSdkSiteStoreTypeEnum`](#opensdksitestoretypeenum) | 基线类：robot.glory.tas.module.strategy.enums.SiteStoreTypeEnum |
| [`OpenSdkSiteTypeEnum`](#opensdksitetypeenum) | 基线类：robot.glory.tas.module.strategy.enums.SiteTypeEnum |
| [`OpenSdkSlotBindEnum`](#opensdkslotbindenum) | 基线类：robot.glory.tas.frame.model.fixresource.slot.msg.enums.SlotBindEnum |
| [`OpenSdkSlotCategoryEnum`](#opensdkslotcategoryenum) | 基线类：robot.glory.tas.module.strategy.enums.SlotCategoryEnum |
| [`OpenSdkStackInOutLockEnum`](#opensdkstackinoutlockenum) | 基线类：robot.glory.tas.frame.model.fixresource.storage.enums.StackInOutLockEnum |
| [`OpenSdkSubTaskStatusEnum`](#opensdksubtaskstatusenum) | 枚举值4个: NO_EXIST, TASK_START, OUT_STORAGE, TASK_COMPLETE |
| [`OpenSdkTargetRouteEnum`](#opensdktargetrouteenum) | 基线类：robot.glory.tas.frame.model.task.enums.TargetRouteEnum |
| [↳ `OpenSdkTargetRouteEnum.TargetRouteType`](#opensdktargetrouteenum-targetroutetype) | 字段19个: ZONE, SITE, STORAGE, BIN, MAT_LABEL, CARRIER, STACK, STACK_LABEL … |
| [`OpenSdkTaskChainStatusEnum`](#opensdktaskchainstatusenum) | 基线类：robot.glory.tas.module.task.enums.TaskChainStatusEnum |
| [`OpenSdkTasUnifyErrorCode`](#opensdktasunifyerrorcode) | 基线类：robot.glory.tas.common.errorcode.TasUnifyErrorCode |
| [↳ `OpenSdkTasUnifyErrorCode.GBT`](#opensdktasunifyerrorcode-gbt) | 字段15个: VALID_FAIL, ERROR_UNKNOWN, TASK_NOT_START, ROBOT_GROUPS_NOT_MATCH, ROBOT_CODE_NOT_MATCH, REQU… |
| [↳ `OpenSdkTasUnifyErrorCode.MODULE`](#opensdktasunifyerrorcode-module) | 字段34个: MODULE_SYS_START, MODULE_DB, MODULE_REDIS, MODULE_RABBIT_MQ, MODULE_MQTT, MODULE_MINIO, MODUL… |
| [`OpenSdkTrafficLightOperateEnum`](#opensdktrafficlightoperateenum) | 枚举值3个: Green, Red, Yellow |
| [`OpenSdkWhetherEnum`](#opensdkwhetherenum) | 基线类：robot.glory.tas.common.enums.WhetherEnum |
| [`OpenSdkZoneBanishEnum`](#opensdkzonebanishenum) | 基线类：robot.glory.tas.frame.model.robot.msg.gbt.zone.enums.ZoneBanishEnum |
| [`OpenSdkZoneBlockadeEnum`](#opensdkzoneblockadeenum) | 基线类：robot.glory.tas.frame.model.robot.msg.gbt.zone.enums.ZoneBlockadeEnum |

<a id="opensdkamrcategoryenum"></a>
## OpenSdkAmrCategoryEnum

基线类：`robot.glory.cms.constant.AmrCategoryEnum`

| # | 字段名 | 类型 | 说明 | `code` | `typeCode` | `name` |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | `AMR_LIFT` | enum |  | `10` | `LMR` | `COMMON.AMR_TYPE_LIFT` |
| 2 | `AMR_ROLL` | enum |  | `20` | `CMR` | `COMMON.AMR_TYPE_ROLL` |
| 3 | `AMR_FORK` | enum |  | `30` | `FMR` | `COMMON.AMR_TYPE_FORK` |
| 4 | `AMR_CTU` | enum |  | `40` | `CTU` | `COMMON.AMR_TYPE_CTU` |
| 5 | `AMR_HEAVY` | enum |  | `50` | `HMR` | `COMMON.AMR_TYPE_HEAVY` |
| 6 | `AMR_TRACTION` | enum |  | `60` | `TMR` | `COMMON.AMR_TYPE_TRACTION` |
| 7 | `AMR_CGR` | enum |  | `70` | `CCR` | `COMMON.AMR_TYPE_CGR` |
| 8 | `AMR_LIFT_CON` | enum |  | `80` | `LMR-CON` | `COMMON.AMR_TYPE_LMR_SCRIPT` |

<a id="opensdkareacategoryenum"></a>
## OpenSdkAreaCategoryEnum

基线类：`robot.glory.tas.module.strategy.enums.AreaCategoryEnum`

| # | 字段名 | 类型 | 说明 | `value` | `handler` |
| --- | --- | --- | --- | --- | --- |
| 1 | `SITE_AREA` | enum | 普通区域 | `CmsConstants.AREA_CATEGORY_COMMON` | `SITE` |
| 2 | `STACK_AREA` | enum | 巷道区域 | `CmsConstants.AREA_CATEGORY_STACK` | `` |
| 3 | `BIN_AREA` | enum | 仓位区域 | `CmsConstants.AREA_CATEGORY_ZONE_CONTROL` | `BIN` |
| 4 | `CONVEYOR_AREA` | enum | 输送线区域 | `CmsConstants.AREA_CATEGORY_PIPELINE` | `` |
| 5 | `AMR_CONTROL_AREA` | enum |  | `CmsConstants.AREA_CATEGORY_AMR_CONTROL` | `` |
| 6 | `CTU_CONTROL_AREA` | enum |  | `CmsConstants.AREA_CATEGORY_CTU_CONTROL` | `` |
| 7 | `TRANSHIP_IN_AREA` | enum | 入库接驳区域 | `CmsConstants.AREA_CATEGORY_CROSS_IN_STORAGE` | `` |
| 8 | `TRANSHIP_OUT_AREA` | enum | 出库接驳区域 | `CmsConstants.AREA_CATEGORY_CROSS_OUT_STORAGE` | `` |
| 9 | `HOMING_AREA` | enum | 出库接驳区域 | `CmsConstants.AREA_CATEGORY_HOMING` | `` |

<a id="opensdkbincategoryenum"></a>
## OpenSdkBinCategoryEnum

基线类：`robot.glory.tas.module.strategy.enums.BinCategoryEnum`

| # | 字段名 | 类型 | 说明 | `value` | `handler` |
| --- | --- | --- | --- | --- | --- |
| 1 | `POD` | enum | 货架(P) | `P` | `targetRouteTypeHandlerByOperater` |
| 2 | `RACK` | enum | 存储架（R） | `R` | `targetRouteTypeHandlerByPod` |
| 3 | `AMR` | enum | AMR(A) | `A` | `targetRouteTypeHandlerBySite` |
| 4 | `EQP` | enum | 外设(E) | `E` | `` |

<a id="opensdkcanceltypeenum"></a>
## OpenSdkCancelTypeEnum

基线类：`robot.glory.tas.frame.model.task.enums.CancelTypeEnum`

| # | 字段名 | 类型 | 说明 | `value` |
| --- | --- | --- | --- | --- |
| 1 | `CANCEL` | enum | 取消或变更目的地 | `CANCEL` |
| 2 | `DROP` | enum | 取消放下, 人工介入 | `DROP` |
| 3 | `ONE_KEY_RETURN` | enum | 一键结束 | `ONE_KEY_RETURN` |

<a id="opensdkcarriercategoryenum"></a>
## OpenSdkCarrierCategoryEnum

基线类：`robot.glory.tas.frame.model.item.enums.CarrierCategoryEnum`

| # | 字段名 | 类型 | 说明 | `value` | `find` | `localeKey` | `find` |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 1 | `POD` | enum | 货架 | `POD` | `findPod` | `COMMON.CARRIER_CATEGORY_POD` |  |
| 2 | `PALLET` | enum | 托盘 | `PALLET` | `findPallet` | `COMMON.CARRIER_CATEGORY_PALLET` |  |
| 3 | `BOX` | enum | 料箱 | `BOX` | `findBox` | `COMMON.CARRIER_CATEGORY_BOX` |  |
| 4 | `MAT` | enum | 物料 | `MAT` | `findMat` | `COMMON.CARRIER_CATEGORY_MAT` |  |

<a id="opensdkcarrierexecutestatusenum"></a>
## OpenSdkCarrierExecuteStatusEnum

基线类：`robot.glory.tas.module.status.enums.CarrierExecuteStatusEnum`

| # | 字段名 | 类型 | 说明 | `value` | `name` |
| --- | --- | --- | --- | --- | --- |
| 1 | `IDLE` | enum | 执行状态 | `1` | `空闲` |
| 2 | `ASSIGN` | enum | 执行状态 | `2` | `已分配` |
| 3 | `LIFT` | enum | 执行状态 | `3` | `已举升` |
| 4 | `TRANSIT` | enum | 执行状态 | `4` | `在途` |
| 5 | `HOLDING` | enum | 执行状态 | `5` | `占用` |
| 6 | `EXCEPTION` | enum | 执行状态 | `6` | `异常` |

<a id="opensdkcontinuetriggertypeenum"></a>
## OpenSdkContinueTriggerTypeEnum

基线类：`robot.glory.tas.frame.model.task.enums.ContinueTriggerTypeEnum`

| # | 字段名 | 类型 | 说明 | `value` | `name` |
| --- | --- | --- | --- | --- | --- |
| 1 | `SITE` | enum | 站点位置编号 | `SITE` | `COMMON.SITE_CODE` |
| 2 | `CARRIER` | enum | 搬运对象编号 | `CARRIER` | `COMMON.SITE_CODE` |
| 3 | `ROBOT` | enum | AMR编号 | `ROBOT` | `COMMON.AMR_CODE` |
| 4 | `TASK` | enum | 任务编号 | `TASK` | `COMMON.TASK_CODE` |

<a id="opensdkeqpttypeenum"></a>
## OpenSdkEqptTypeEnum

基线类：`robot.glory.tas.frame.model.eqpt.enums.EqptTypeEnum`

| # | 字段名 | 类型 | 说明 | `value` | `name` |
| --- | --- | --- | --- | --- | --- |
| 1 | `LIFT` | enum | 电梯\* | `LIFT` | `电梯` |
| 2 | `TRAFFIC_LIGHT` | enum | 红绿灯 | `trafficLight` | `红绿灯` |
| 3 | `INTERACTIVE_CHARGE_PILE` | enum | 无线充电桩 | `wirelessChargePile` | `无线充电桩` |
| 4 | `POWER_PLANT` | enum | 换电站 | `powerPlant` | `换电站` |
| 5 | `AUTOMATIC_DOOR` | enum | 自动门 | `door` | `自动门` |
| 6 | `AIR_SHOWER` | enum | 风淋门 | `airShower` | `风淋门` |
| 7 | `TRAFFIC_AREA` | enum | 交管区 | `trafficArea` | `交管区` |
| 8 | `RELOAD_MACHINE` | enum | 工作站 | `loader` | `工作站` |
| 9 | `GUARD_LAMP` | enum | 告警灯 | `guardLamp` | `告警灯` |
| 10 | `CONVEYOR_LINE` | enum | 输送线 | `line` | `输送线` |
| 11 | `ROLLER` | enum | 滚筒 | `rotate` | `滚筒` |
| 12 | `COLLECT_DEVICE` | enum | 采集设备 | `collectDevice` | `采集设备` |
| 13 | `CAMERA` | enum | 相机 | `camera` | `相机` |
| 14 | `PALLETE` | enum | 码垛机 | `pallete` | `码垛机` |
| 15 | `CARGO` | enum | 货物检测装置 | `cargo` | `货物检测装置` |
| 16 | `DETECTOR` | enum | 状态检测器 | `detector` | `状态检测器` |
| 17 | `CHARGE_PILE` | enum | 充电桩 | `chargePile` | `充电桩` |
| 18 | `POD` | enum | 缓存架 | `pod` | `缓存架` |
| 19 | `OTHER` | enum | 其他 | `other` | `其他` |

<a id="opensdkerrorcodetypeenum"></a>
## OpenSdkErrorCodeTypeEnum

基线类：`robot.glory.tas.frame.model.common.enums.ErrorCodeTypeEnum`

| # | 字段名 | 类型 | 说明 | `value` |
| --- | --- | --- | --- | --- |
| 1 | `SUCCESS` | enum | 错误码(0-成功) | `0` |
| 2 | `PARAM` | enum | 错误码(1-参数相关的错误) | `1` |
| 3 | `NOT_FOUND` | enum | 错误码(5-未找到) | `5` |
| 4 | `RESUBMIT` | enum | 错误码(6-重复提交) | `6` |
| 5 | `FAIL` | enum | 错误码(9-失败相关的错误) | `99` |

<a id="opensdkglobaltermenum"></a>
## OpenSdkGlobalTermEnum

基线类：`robot.glory.tas.frame.common.i18n.GlobalTermEnum`

| # | 字段名 | 类型 | 说明 | `value` |
| --- | --- | --- | --- | --- |
| 1 | `WILL` | enum |  | `GLOBAL.WILL` |
| 2 | `START` | enum |  | `GLOBAL.START` |
| 3 | `DOCKING` | enum |  | `GLOBAL.DOCKING` |
| 4 | `MOVE` | enum |  | `GLOBAL.MOVE` |
| 5 | `IDLE` | enum |  | `GLOBAL.IDLE` |
| 6 | `INCONSISTENT` | enum |  | `GLOBAL.INCONSISTENT` |
| 7 | `METHOD` | enum |  | `GLOBAL.METHOD` |
| 8 | `DELIVERY` | enum |  | `GLOBAL.DELIVERY` |
| 9 | `STRATEGY` | enum |  | `GLOBAL.STRATEGY` |
| 10 | `FIND` | enum |  | `GLOBAL.FIND` |
| 11 | `ACTION` | enum |  | `GLOBAL.ACTION` |
| 12 | `STATUS` | enum |  | `GLOBAL.STATUS` |
| 13 | `NOT_HAND` | enum |  | `GLOBAL.NOT_HAND` |
| 14 | `DIR` | enum |  | `GLOBAL.DIR` |
| 15 | `CAPACITY` | enum |  | `GLOBAL.CAPACITY` |
| 16 | `HAS` | enum |  | `GLOBAL.HAS` |
| 17 | `ROBOT` | enum |  | `GLOBAL.ROBOT` |
| 18 | `START_SITE` | enum |  | `GLOBAL.START_SITE` |
| 19 | `COMPLETE` | enum |  | `GLOBAL.COMPLETE` |
| 20 | `ASSOCIATION` | enum |  | `GLOBAL.ASSOCIATION` |
| 21 | `DIF` | enum |  | `GLOBAL.DIF` |
| 22 | `PLATFORM` | enum |  | `GLOBAL.PLATFORM` |
| 23 | `NOT_SAME` | enum |  | `GLOBAL.NOT_SAME` |
| 24 | `VARIABLE` | enum |  | `GLOBAL.VARIABLE` |
| 25 | `HOLDING` | enum |  | `GLOBAL.HOLDING` |
| 26 | `SITE_VALUE` | enum |  | `GLOBAL.SITE_VALUE` |
| 27 | `ZONE` | enum |  | `GLOBAL.ZONE` |
| 28 | `CONTENT` | enum |  | `GLOBAL.CONTENT` |
| 29 | `EQPT` | enum |  | `GLOBAL.EQPT` |
| 30 | `ONLY` | enum |  | `GLOBAL.ONLY` |
| 31 | `SORT` | enum |  | `GLOBAL.SORT` |
| 32 | `CASCADE` | enum |  | `GLOBAL.CASCADE` |
| 33 | `VERSION` | enum |  | `GLOBAL.VERSION` |
| 34 | `NOT_SET` | enum |  | `GLOBAL.NOT_SET` |
| 35 | `MODE` | enum |  | `GLOBAL.MODE` |
| 36 | `NOT_OPEN` | enum |  | `GLOBAL.NOT_OPEN` |
| 37 | `NOT_EXIST` | enum |  | `GLOBAL.NOT_EXIST` |
| 38 | `ROUTE` | enum |  | `GLOBAL.ROUTE` |
| 39 | `NOTIFY` | enum |  | `GLOBAL.NOTIFY` |
| 40 | `DIFFER` | enum |  | `GLOBAL.DIFFER` |
| 41 | `REJECT` | enum |  | `GLOBAL.REJECT` |
| 42 | `POSITION` | enum |  | `GLOBAL.POSITION` |
| 43 | `NOT_BIND` | enum |  | `GLOBAL.NOT_BIND` |
| 44 | `UNLOCK` | enum |  | `GLOBAL.UNLOCK` |
| 45 | `END` | enum |  | `GLOBAL.END` |
| 46 | `NOT_FOUND` | enum |  | `GLOBAL.NOT_FOUND` |
| 47 | `ASSIGN` | enum |  | `GLOBAL.ASSIGN` |
| 48 | `REPEAT` | enum |  | `GLOBAL.REPEAT` |
| 49 | `YES` | enum |  | `GLOBAL.YES` |
| 50 | `MUST` | enum |  | `GLOBAL.MUST` |
| 51 | `SUB_LOCK_SOURCE` | enum |  | `GLOBAL.SUB_LOCK_SOURCE` |
| 52 | `ORG` | enum |  | `GLOBAL.ORG` |
| 53 | `EMPTY` | enum |  | `GLOBAL.EMPTY` |
| 54 | `SLOT` | enum |  | `GLOBAL.SLOT` |
| 55 | `NODE` | enum |  | `GLOBAL.NODE` |
| 56 | `RELATION` | enum |  | `GLOBAL.RELATION` |
| 57 | `NOT_TEMPORARY` | enum |  | `GLOBAL.NOT_TEMPORARY` |
| 58 | `KIT` | enum |  | `GLOBAL.KIT` |
| 59 | `LINK` | enum |  | `GLOBAL.LINK` |
| 60 | `ZONE_CTRL` | enum |  | `GLOBAL.ZONE_CTRL` |
| 61 | `SUBMIT` | enum |  | `GLOBAL.SUBMIT` |
| 62 | `LENGTH` | enum |  | `GLOBAL.LENGTH` |
| 63 | `NOT` | enum |  | `GLOBAL.NOT` |
| 64 | `PARAM` | enum |  | `GLOBAL.PARAM` |
| 65 | `NOT_BIND_EQPT` | enum |  | `GLOBAL.NOT_BIND_EQPT` |
| 66 | `LINE` | enum |  | `GLOBAL.LINE` |
| 67 | `NAVIGATION` | enum |  | `GLOBAL.NAVIGATION` |
| 68 | `IN` | enum |  | `GLOBAL.IN` |
| 69 | `STACK` | enum |  | `GLOBAL.STACK` |
| 70 | `CROSS_MAP` | enum |  | `GLOBAL.CROSS_MAP` |
| 71 | `BLANK` | enum |  | `GLOBAL.BLANK` |
| 72 | `CODE` | enum |  | `GLOBAL.CODE` |
| 73 | `GREATER_THEN` | enum |  | `GLOBAL.GREATER_THEN` |
| 74 | `UPPER_LIMIT` | enum |  | `GLOBAL.UPPER_LIMIT` |
| 75 | `NOT_EDIT` | enum |  | `GLOBAL.NOT_EDIT` |
| 76 | `NOT_CONFIG` | enum |  | `GLOBAL.NOT_CONFIG` |
| 77 | `APPLY` | enum |  | `GLOBAL.APPLY` |
| 78 | `ENABLE` | enum |  | `GLOBAL.ENABLE` |
| 79 | `EXECUTION` | enum |  | `GLOBAL.EXECUTION` |
| 80 | `HEAD` | enum |  | `GLOBAL.HEAD` |
| 81 | `TAIL` | enum |  | `GLOBAL.TAIL` |
| 82 | `CREATE` | enum |  | `GLOBAL.CREATE` |
| 83 | `FORMAT` | enum |  | `GLOBAL.FORMAT` |
| 84 | `SEQUENCE` | enum |  | `GLOBAL.SEQUENCE` |
| 85 | `MOVE_LOAD` | enum |  | `GLOBAL.MOVE_LOAD` |
| 86 | `THROW` | enum |  | `GLOBAL.THROW` |
| 87 | `LIFT_AMR` | enum |  | `GLOBAL.LIFT_AMR` |
| 88 | `PARSE` | enum |  | `GLOBAL.PARSE` |
| 89 | `ALREADY` | enum |  | `GLOBAL.ALREADY` |
| 90 | `RUNNING` | enum |  | `GLOBAL.RUNNING` |
| 91 | `EXPRESSION` | enum |  | `GLOBAL.EXPRESSION` |
| 92 | `COORDINATE` | enum |  | `GLOBAL.COORDINATE` |
| 93 | `NUMERIC` | enum |  | `GLOBAL.NUMERIC` |
| 94 | `NOT_IN_MULTI_SITE_ZONE` | enum |  | `GLOBAL.NOT_IN_MULTI_SITE_ZONE` |
| 95 | `LEVEL` | enum |  | `GLOBAL.LEVEL` |
| 96 | `SOURCE` | enum |  | `GLOBAL.SOURCE` |
| 97 | `DESTINATION` | enum |  | `GLOBAL.DESTINATION` |
| 98 | `EXTRA` | enum |  | `GLOBAL.EXTRA` |
| 99 | `FLOOR` | enum |  | `GLOBAL.FLOOR` |
| 100 | `BIND` | enum |  | `GLOBAL.BIND` |
| 101 | `REQUEST` | enum |  | `GLOBAL.REQUEST` |
| 102 | `OUT_CAPACITY` | enum |  | `GLOBAL.OUT_CAPACITY` |
| 103 | `SUB_TASK` | enum |  | `GLOBAL.SUB_TASK` |
| 104 | `UNBIND` | enum |  | `GLOBAL.UNBIND` |
| 105 | `DEFAULT` | enum |  | `GLOBAL.DEFAULT` |
| 106 | `ERROR` | enum |  | `GLOBAL.ERROR` |
| 107 | `INTERRUPT` | enum |  | `GLOBAL.INTERRUPT` |
| 108 | `OR_NOT` | enum |  | `GLOBAL.OR_NOT` |
| 109 | `SCREEN` | enum |  | `GLOBAL.SCREEN` |
| 110 | `AREA_CATEGORY` | enum |  | `GLOBAL.AREA_CATEGORY` |
| 111 | `EXPORT` | enum |  | `GLOBAL.EXPORT` |
| 112 | `NOT_PROCESSED` | enum |  | `GLOBAL.NOT_PROCESSED` |
| 113 | `EXCEED` | enum |  | `GLOBAL.EXCEED` |
| 114 | `COLLECT` | enum |  | `GLOBAL.COLLECT` |
| 115 | `SET` | enum |  | `GLOBAL.SET` |
| 116 | `RCS` | enum |  | `GLOBAL.RCS` |
| 117 | `AFTER_PARSE` | enum |  | `GLOBAL.AFTER_PARSE` |
| 118 | `WORK_TYPE` | enum |  | `GLOBAL.WORK_TYPE` |
| 119 | `SEQ` | enum |  | `GLOBAL.SEQ` |
| 120 | `HTTP` | enum |  | `GLOBAL.HTTP` |
| 121 | `RESULT` | enum |  | `GLOBAL.RESULT` |
| 122 | `PRIORITY` | enum |  | `GLOBAL.PRIORITY` |
| 123 | `AMR_TYPE` | enum |  | `GLOBAL.AMR_TYPE` |
| 124 | `DST_SITE` | enum |  | `GLOBAL.DST_SITE` |
| 125 | `FINISHED` | enum |  | `GLOBAL.FINISHED` |
| 126 | `AREA` | enum |  | `GLOBAL.AREA` |
| 127 | `HIGHER_THAN` | enum |  | `GLOBAL.HIGHER_THAN` |
| 128 | `TEMPORARY` | enum |  | `GLOBAL.TEMPORARY` |
| 129 | `INTEGER` | enum |  | `GLOBAL.INTEGER` |
| 130 | `NAME` | enum |  | `GLOBAL.NAME` |
| 131 | `FULL` | enum |  | `GLOBAL.FULL` |
| 132 | `EXCEPTION` | enum |  | `GLOBAL.EXCEPTION` |
| 133 | `SCRIPT` | enum |  | `GLOBAL.SCRIPT` |
| 134 | `CONTROL` | enum |  | `GLOBAL.CONTROL` |
| 135 | `NOT_MATCH` | enum |  | `GLOBAL.NOT_MATCH` |
| 136 | `COMMUNICATE` | enum |  | `GLOBAL.COMMUNICATE` |
| 137 | `DUPLICATE` | enum |  | `GLOBAL.DUPLICATE` |
| 138 | `NO` | enum |  | `GLOBAL.NO` |
| 139 | `BACK_OFF` | enum |  | `GLOBAL.BACK_OFF` |
| 140 | `SERIES` | enum |  | `GLOBAL.SERIES` |
| 141 | `SUB` | enum |  | `GLOBAL.SUB` |
| 142 | `FREE` | enum |  | `GLOBAL.FREE` |
| 143 | `TARGET_ROUTE` | enum |  | `GLOBAL.TARGET_ROUTE` |
| 144 | `RESEND` | enum |  | `GLOBAL.RESEND` |
| 145 | `STACK_AMR` | enum |  | `GLOBAL.STACK_AMR` |
| 146 | `SAME` | enum |  | `GLOBAL.SAME` |
| 147 | `HAND` | enum |  | `GLOBAL.HAND` |
| 148 | `MULTI` | enum |  | `GLOBAL.MULTI` |
| 149 | `POD` | enum |  | `GLOBAL.POD` |
| 150 | `LAYER` | enum |  | `GLOBAL.LAYER` |
| 151 | `SOFTWARE` | enum |  | `GLOBAL.SOFTWARE` |
| 152 | `PROCESS` | enum |  | `GLOBAL.PROCESS` |
| 153 | `HAS_TASK` | enum |  | `GLOBAL.HAS_TASK` |
| 154 | `FINISH` | enum |  | `GLOBAL.FINISH` |
| 155 | `SDK` | enum |  | `GLOBAL.SDK` |
| 156 | `CARRIER` | enum |  | `GLOBAL.CARRIER` |
| 157 | `GET_WAY` | enum |  | `GLOBAL.GET_WAY` |
| 158 | `BOOLEAN` | enum |  | `GLOBAL.BOOLEAN` |
| 159 | `COLUMN` | enum |  | `GLOBAL.COLUMN` |
| 160 | `ALL` | enum |  | `GLOBAL.ALL` |
| 161 | `FIFO` | enum |  | `GLOBAL.FIFO` |
| 162 | `TIME` | enum |  | `GLOBAL.TIME` |
| 163 | `LABEL` | enum |  | `GLOBAL.LABEL` |
| 164 | `TARGET` | enum |  | `GLOBAL.TARGET` |
| 165 | `ANALYZE` | enum |  | `GLOBAL.ANALYZE` |
| 166 | `INDICATE` | enum |  | `GLOBAL.INDICATE` |
| 167 | `STORAGE` | enum |  | `GLOBAL.STORAGE` |
| 168 | `SINGLE` | enum |  | `GLOBAL.SINGLE` |
| 169 | `RANGE` | enum |  | `GLOBAL.RANGE` |
| 170 | `EXTERNAL_EQPT` | enum |  | `GLOBAL.EXTERNAL_EQPT` |
| 171 | `CAN_NOT` | enum |  | `GLOBAL.CAN_NOT` |
| 172 | `CANCEL` | enum |  | `GLOBAL.CANCEL` |
| 173 | `WHETHER_OR_NOT` | enum |  | `GLOBAL.WHETHER_OR_NOT` |
| 174 | `ZONE_AMR` | enum |  | `GLOBAL.ZONE_AMR` |
| 175 | `EXPIRE` | enum |  | `GLOBAL.EXPIRE` |
| 176 | `MSG` | enum |  | `GLOBAL.MSG` |
| 177 | `CATEGORY` | enum |  | `GLOBAL.CATEGORY` |
| 178 | `HEIGHT` | enum |  | `GLOBAL.HEIGHT` |
| 179 | `OBJECT` | enum |  | `GLOBAL.OBJECT` |
| 180 | `PRE_MSG` | enum |  | `GLOBAL.PRE_MSG` |
| 181 | `ANALYZED` | enum |  | `GLOBAL.ANALYZED` |
| 182 | `USE_FOR` | enum |  | `GLOBAL.USE_FOR` |
| 183 | `GROUP_INSIDE` | enum |  | `GLOBAL.GROUP_INSIDE` |
| 184 | `INFO` | enum |  | `GLOBAL.INFO` |
| 185 | `LIST` | enum |  | `GLOBAL.LIST` |
| 186 | `NEED` | enum |  | `GLOBAL.NEED` |
| 187 | `OPERATE` | enum |  | `GLOBAL.OPERATE` |
| 188 | `OR` | enum |  | `GLOBAL.OR` |
| 189 | `BASIC` | enum |  | `GLOBAL.BASIC` |
| 190 | `NOT_CONFIG_RCS` | enum |  | `GLOBAL.NOT_CONFIG_RCS` |
| 191 | `AVAILABLE` | enum |  | `GLOBAL.AVAILABLE` |
| 192 | `CROSS` | enum |  | `GLOBAL.CROSS` |
| 193 | `MULTI_SITE` | enum |  | `GLOBAL.MULTI_SITE` |
| 194 | `LIFO` | enum |  | `GLOBAL.LIFO` |
| 195 | `FLOAT` | enum |  | `GLOBAL.FLOAT` |
| 196 | `CUSTOM` | enum |  | `GLOBAL.CUSTOM` |
| 197 | `INIT` | enum |  | `GLOBAL.INIT` |
| 198 | `LIFT` | enum |  | `GLOBAL.LIFT` |
| 199 | `ACTUATOR` | enum |  | `GLOBAL.ACTUATOR` |
| 200 | `SRC` | enum |  | `GLOBAL.SRC` |
| 201 | `COLLECTION` | enum |  | `GLOBAL.COLLECTION` |
| 202 | `CAN` | enum |  | `GLOBAL.CAN` |
| 203 | `BOX` | enum |  | `GLOBAL.BOX` |
| 204 | `ROW` | enum |  | `GLOBAL.ROW` |
| 205 | `ENUM` | enum |  | `GLOBAL.ENUM` |
| 206 | `AND` | enum |  | `GLOBAL.AND` |
| 207 | `OPPOSITE` | enum |  | `GLOBAL.OPPOSITE` |
| 208 | `DETECT` | enum |  | `GLOBAL.DETECT` |
| 209 | `SEPARATE` | enum |  | `GLOBAL.SEPARATE` |
| 210 | `LOAD` | enum |  | `GLOBAL.LOAD` |
| 211 | `AMR` | enum |  | `GLOBAL.AMR` |
| 212 | `NOT_SUPPORT` | enum |  | `GLOBAL.NOT_SUPPORT` |
| 213 | `END_SITE` | enum |  | `GLOBAL.END_SITE` |
| 214 | `DST` | enum |  | `GLOBAL.DST` |
| 215 | `STRUCTURE` | enum |  | `GLOBAL.STRUCTURE` |
| 216 | `IMPORT` | enum |  | `GLOBAL.IMPORT` |
| 217 | `BUFFER` | enum |  | `GLOBAL.BUFFER` |
| 218 | `CTU_WORKSTATION` | enum |  | `GLOBAL.CTU_WORKSTATION` |
| 219 | `RACK` | enum |  | `GLOBAL.RACK` |
| 220 | `HAS_LIFT` | enum |  | `GLOBAL.HAS_LIFT` |
| 221 | `CARRIER_VALUE` | enum |  | `GLOBAL.CARRIER_VALUE` |
| 222 | `LOCK_SOURCE` | enum |  | `GLOBAL.LOCK_SOURCE` |
| 223 | `DISABLE` | enum |  | `GLOBAL.DISABLE` |
| 224 | `NOT_APPLIED` | enum |  | `GLOBAL.NOT_APPLIED` |
| 225 | `WORKSTATION` | enum |  | `GLOBAL.WORKSTATION` |
| 226 | `MATERIAL` | enum |  | `GLOBAL.MATERIAL` |
| 227 | `ZIP` | enum |  | `GLOBAL.ZIP` |
| 228 | `SENDING` | enum |  | `GLOBAL.SENDING` |
| 229 | `BOOT_TIME` | enum |  | `GLOBAL.BOOT_TIME` |
| 230 | `VALID` | enum |  | `GLOBAL.VALID` |
| 231 | `SUCCESS` | enum |  | `GLOBAL.SUCCESS` |
| 232 | `TASK_AMR` | enum |  | `GLOBAL.TASK_AMR` |
| 233 | `SITE` | enum |  | `GLOBAL.SITE` |
| 234 | `INNER` | enum |  | `GLOBAL.INNER` |
| 235 | `SPECIAL_CHAR` | enum |  | `GLOBAL.SPECIAL_CHAR` |
| 236 | `LINE_UP` | enum |  | `GLOBAL.LINE_UP` |
| 237 | `NOT_START` | enum |  | `GLOBAL.NOT_START` |
| 238 | `TO` | enum |  | `GLOBAL.TO` |
| 239 | `CHECK` | enum |  | `GLOBAL.CHECK` |
| 240 | `RESOURCE` | enum |  | `GLOBAL.RESOURCE` |
| 241 | `AMR_SERIES` | enum |  | `GLOBAL.AMR_SERIES` |
| 242 | `COMMON` | enum |  | `GLOBAL.COMMON` |
| 243 | `CONFLICT` | enum |  | `GLOBAL.CONFLICT` |
| 244 | `TABLE` | enum |  | `GLOBAL.TABLE` |
| 245 | `NOT_DOCKING` | enum |  | `GLOBAL.NOT_DOCKING` |
| 246 | `TYPE` | enum |  | `GLOBAL.TYPE` |
| 247 | `TEMPLATE` | enum |  | `GLOBAL.TEMPLATE` |
| 248 | `INTERFACE` | enum |  | `GLOBAL.INTERFACE` |
| 249 | `TRANSPORT` | enum |  | `GLOBAL.TRANSPORT` |
| 250 | `NOT_ALL_EMPTY` | enum |  | `GLOBAL.NOT_ALL_EMPTY` |
| 251 | `ONLY_ALLOW` | enum |  | `GLOBAL.ONLY_ALLOW` |
| 252 | `DEFINITION` | enum |  | `GLOBAL.DEFINITION` |
| 253 | `PILE` | enum |  | `GLOBAL.PILE` |
| 254 | `BIN` | enum |  | `GLOBAL.BIN` |
| 255 | `LOCK` | enum |  | `GLOBAL.LOCK` |
| 256 | `OUTER` | enum |  | `GLOBAL.OUTER` |
| 257 | `IS_END` | enum |  | `GLOBAL.IS_END` |
| 258 | `NOT_TEMP` | enum |  | `GLOBAL.NOT_TEMP` |
| 259 | `FLOW_RATE` | enum |  | `GLOBAL.FLOW_RATE` |
| 260 | `INVALID` | enum |  | `GLOBAL.INVALID` |
| 261 | `SAME_WITH` | enum |  | `GLOBAL.SAME_WITH` |
| 262 | `BY` | enum |  | `GLOBAL.BY` |
| 263 | `COUNT` | enum |  | `GLOBAL.COUNT` |
| 264 | `MQTT` | enum |  | `GLOBAL.MQTT` |
| 265 | `CONVEYOR` | enum |  | `GLOBAL.CONVEYOR` |
| 266 | `FAIL` | enum |  | `GLOBAL.FAIL` |
| 267 | `EXIST` | enum |  | `GLOBAL.EXIST` |
| 268 | `SUPPORT` | enum |  | `GLOBAL.SUPPORT` |
| 269 | `NOT_IDLE` | enum |  | `GLOBAL.NOT_IDLE` |
| 270 | `VOID` | enum |  | `GLOBAL.VOID` |
| 271 | `PUBLISH` | enum |  | `GLOBAL.PUBLISH` |
| 272 | `MAP` | enum |  | `GLOBAL.MAP` |
| 273 | `GENERATE` | enum |  | `GLOBAL.GENERATE` |
| 274 | `KEEP` | enum |  | `GLOBAL.KEEP` |
| 275 | `MESSAGE` | enum |  | `GLOBAL.MESSAGE` |
| 276 | `SEND` | enum |  | `GLOBAL.SEND` |
| 277 | `EXECUTE` | enum |  | `GLOBAL.EXECUTE` |
| 278 | `TASK` | enum |  | `GLOBAL.TASK` |
| 279 | `MAX` | enum |  | `GLOBAL.MAX` |
| 280 | `CARRIER_AMR` | enum |  | `GLOBAL.CARRIER_AMR` |
| 281 | `RIGHT` | enum |  | `GLOBAL.RIGHT` |
| 282 | `REPORT` | enum |  | `GLOBAL.REPORT` |
| 283 | `FILE` | enum |  | `GLOBAL.FILE` |
| 284 | `RETURN` | enum |  | `GLOBAL.RETURN` |
| 285 | `OUT` | enum |  | `GLOBAL.OUT` |
| 286 | `DEVELOPMENT` | enum |  | `GLOBAL.DEVELOPMENT` |
| 287 | `EXPIRE_TIME` | enum |  | `GLOBAL.EXPIRE_TIME` |
| 288 | `GROUP` | enum |  | `GLOBAL.GROUP` |
| 289 | `MULTI_SITE_ZONE` | enum |  | `GLOBAL.MULTI_SITE_ZONE` |
| 290 | `CHAIN` | enum |  | `GLOBAL.CHAIN` |
| 291 | `NOT_BLANK` | enum |  | `GLOBAL.NOT_BLANK` |
| 292 | `CARRIER_SLOT_AMR` | enum |  | `GLOBAL.CARRIER_SLOT_AMR` |
| 293 | `NOT_ENABLE` | enum |  | `GLOBAL.NOT_ENABLE` |
| 294 | `GET` | enum |  | `GLOBAL.GET` |
| 295 | `WAIT` | enum |  | `GLOBAL.WAIT` |
| 296 | `SLOT_AMR` | enum |  | `GLOBAL.SLOT_AMR` |
| 297 | `CANCELED` | enum |  | `GLOBAL.CANCELED` |
| 298 | `HAVE` | enum |  | `GLOBAL.HAVE` |
| 299 | `MUST_HAVE` | enum |  | `GLOBAL.MUST_HAVE` |
| 300 | `CHANNEL` | enum |  | `GLOBAL.CHANNEL` |
| 301 | `WRONG` | enum |  | `GLOBAL.WRONG` |
| 302 | `NOT_ALL` | enum |  | `GLOBAL.NOT_ALL` |
| 303 | `RELEASE` | enum |  | `GLOBAL.RELEASE` |
| 304 | `IN_CAPACITY` | enum |  | `GLOBAL.IN_CAPACITY` |
| 305 | `MORE` | enum |  | `GLOBAL.MORE` |
| 306 | `TRAFFIC_LIGHT` | enum |  | `GLOBAL.TRAFFIC_LIGHT` |
| 307 | `FIRST` | enum |  | `GLOBAL.FIRST` |
| 308 | `IS_MISSING` | enum |  | `GLOBAL.IS_MISSING` |
| 309 | `REPLEACE` | enum |  | `GLOBAL.REPLEACE` |
| 310 | `FORWARD` | enum |  | `GLOBAL.FORWARD` |
| 311 | `BACKWARD` | enum |  | `GLOBAL.BACKWARD` |
| 312 | `DATA` | enum |  | `GLOBAL.DATA` |
| 313 | `IS` | enum |  | `GLOBAL.IS` |
| 314 | `EXTERNAL_CLIENT` | enum |  | `GLOBAL.EXTERNAL_CLIENT` |
| 315 | `FORCE` | enum |  | `GLOBAL.FORCE` |
| 316 | `FIRST_INDEX` | enum |  | `GLOBAL.FIRST_INDEX` |
| 317 | `SECOND_INDEX` | enum |  | `GLOBAL.SECOND_INDEX` |
| 318 | `EXTEND` | enum |  | `GLOBAL.EXTEND` |
| 319 | `SEGMENT` | enum |  | `GLOBAL.SEGMENT` |
| 320 | `ACQUIRE` | enum |  | `GLOBAL.ACQUIRE` |

<a id="opensdkheaderenum"></a>
## OpenSdkHeaderEnum

基线类：`robot.glory.framework.util.param.HeaderEnum`

| # | 字段名 | 类型 | 说明 | `value` |
| --- | --- | --- | --- | --- |
| 1 | Host | enum | 主机地址 | `HOST` |
| 2 | Authorization | enum | 授权认证信息 | `AUTHORIZATION` |
| 3 | APP_KEY | enum | 应用Key | `X-LR-APPKEY` |
| 4 | VERSION | enum | 版本号 | `X-LR-VERSION` |
| 5 | TRACE_ID | enum | 链路追踪ID | `X-LR-TRACE-ID` |
| 6 | REQUEST_ID | enum | 请求ID | `X-LR-REQUEST-ID` |
| 7 | CONTENT_TYPE | enum | 内容类型 | `CONTENT-TYPE` |
| 8 | CONTENT_LENGTH | enum | 内容长度 | `CONTENT-LENGTH` |
| 9 | SOURCE | enum | 请求来源 | `X-LR-SOURCE` |
| 10 | TIMESTAMP | enum | 时间戳 | `X-LR-TIMESTAMP` |
| 11 | LANG | enum | 语言标识 | `X-LR-LANG` |
| 12 | SIGN | enum | 签名 | `X-LR-SIGN` |
| 13 | NONCE | enum | 随机数 | `X-LR-NONCE` |

<a id="opensdklangtypeenum"></a>
<a id="enum-opensdklangtypeenum"></a>
## OpenSdkLangTypeEnum

基线类：`robot.glory.framework.locale.enums.LangTypeEnum`

| # | 字段名 | 类型 | 说明 | `langType` | `langText` | `langZhText` |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | `ZH_CN` | enum | 中文 | `zh-CN` | `简体中文` | `简体中文` |
| 2 | `ZH_TW` | enum | 中文 | `zh-TW` | `繁体中文` | `繁体中文` |
| 3 | `EN_US` | enum | 英文 | `en-US` | `English` | `英语` |
| 4 | `FR_FR` | enum | 法文 | `fr-FR` | `Français` | `法语` |
| 5 | `DE_DE` | enum | 德文 | `de-DE` | `Deutsch` | `德语` |
| 6 | `JA_JP` | enum | 日文 | `ja-JP` | `日本語` | `日语` |
| 7 | `ES_ES` | enum | 西班牙文 | `es-ES` | `Español` | `西班牙语` |
| 8 | `KO_KR` | enum | 韩语 | `ko-KR` | `한국어` | `韩语` |
| 9 | `IT_IT` | enum | 意大利语 | `it-IT` | `Italiano` | `意大利语` |
| 10 | `VI_VN` | enum | 越南语 | `vi-VN` | `Tiếng Việt` | `越南语` |
| 11 | `TH_TH` | enum | 泰语 | `th-TH` | `ไทย` | `泰语` |
| 12 | `ID_ID` | enum | 印度尼西亚语 | `id-ID` | `Indonesia` | `印度尼西亚语` |
| 13 | `MY_MM` | enum | 缅甸语 | `my-MM` | `မြန်မာ` | `缅甸语` |
| 14 | `MN_MN` | enum | 缅甸语 | `mn-MN` | `Монгол хэл` | `蒙古语` |
| 15 | `AR_SA` | enum | 缅甸语 | `ar-SA` | `العربية` | `沙特阿拉伯（阿拉伯语）` |
| 16 | `MS_MY` | enum | 缅甸语 | `ms-MY` | `Bahasa Melayu` | `马来西亚语` |
| 17 | `TL_PH` | enum | 缅甸语 | `tl-PH` | `Filipino` | `菲律宾语` |
| 18 | `KM_KH` | enum | 缅甸语 | `km-KH` | `ភាសាខ្មែរ` | `柬埔寨高棉语` |
| 19 | `LO_LA` | enum | 缅甸语 | `lo-LA` | `ພາສາລາວ` | `老挝语` |
| 20 | `TA_IN` | enum | 缅甸语 | `ta-IN` | `தமிழ்` | `印度泰米尔语` |
| 21 | `TE_IN` | enum | 缅甸语 | `te-IN` | `తెలుగు` | `印度泰卢固语` |
| 22 | `BN_IN` | enum | 缅甸语 | `bn-IN` | `বাংলা` | `印度西孟加拉邦孟加拉语` |
| 23 | `UR_PK` | enum | 缅甸语 | `ur-PK` | `اردو` | `巴基斯坦乌尔都语` |
| 24 | `SI_LK` | enum | 缅甸语 | `si-LK` | `සිංහල` | `斯里兰卡僧伽罗语` |
| 25 | `KK_KZ` | enum | 缅甸语 | `kk-KZ` | `Қазақ тілі` | `哈萨克斯坦哈萨克语` |
| 26 | `UZ_UZ` | enum | 缅甸语 | `uz-UZ` | `Oʻzbek tili` | `乌兹别克语` |
| 27 | `FA_IR` | enum | 缅甸语 | `fa-IR` | `فارسی` | `伊朗波斯语` |
| 28 | `HE_TL` | enum | 缅甸语 | `he-IL` | `עברית` | `以色列希伯来语` |
| 29 | `TR_TR` | enum | 缅甸语 | `tr-TR` | `Türkçe` | `土耳其语` |
| 30 | `KU_IQ` | enum | 缅甸语 | `ku-IQ` | `کوردی` | `伊拉克库尔德语` |
| 31 | `RU_RU` | enum |  | `ru-RU` | `Русский` | `俄语` |
| 32 | `NL_NL` | enum |  | `nl-NL` | `Nederlands` | `荷兰语` |
| 33 | `GA_IE` | enum |  | `ga-IE` | `Gaeilge` | `爱尔兰盖尔语` |
| 34 | `CY_GB` | enum |  | `cy-GB` | `Cymraeg` | `英国威尔士语` |
| 35 | `GD_GB` | enum |  | `gd-GB` | `Gàidhlig` | `苏格兰盖尔语` |
| 36 | `SV_SE` | enum |  | `sv-SE` | `Svenska` | `瑞典语` |
| 37 | `DA_DK` | enum |  | `da-DK` | `Dansk` | `丹麦语` |
| 38 | `NO_NO` | enum |  | `no-NO` | `Norsk` | `挪威语` |
| 39 | `IS_IS` | enum |  | `is-IS` | `Íslenska` | `冰岛语` |
| 40 | `FI_FI` | enum |  | `fi-FI` | `Suomi` | `芬兰语` |
| 41 | `ET_EE` | enum |  | `et-EE` | `Eesti` | `爱沙尼亚语` |
| 42 | `PL_PL` | enum |  | `pl-PL` | `Polski` | `波兰语` |
| 43 | `UK_UA` | enum |  | `uk-UA` | `Українська` | `乌克兰语` |
| 44 | `CS_CZ` | enum |  | `cs-CZ` | `Čeština` | `捷克语` |
| 45 | `SK_SK` | enum |  | `sk-SK` | `Slovenčina` | `斯洛伐克语` |
| 46 | `HU_HU` | enum |  | `hu-HU` | `Magyar` | `匈牙利语` |
| 47 | `RO_RO` | enum |  | `ro-RO` | `Română` | `罗马尼亚语` |
| 48 | `BG_BG` | enum |  | `bg-BG` | `Български` | `保加利亚语` |
| 49 | `SR_SR` | enum |  | `sr-RS` | `Српски` | `塞尔维亚语` |
| 50 | `HR_HR` | enum |  | `hr-HR` | `Hrvatski` | `克罗地亚语` |
| 51 | `SL_SI` | enum |  | `sl-SI` | `Slovenščina` | `斯洛文尼亚语` |
| 52 | `EL_GR` | enum |  | `el-GR` | `Ελληνικά` | `希腊语` |
| 53 | `MT_MT` | enum |  | `mt-MT` | `Malti` | `马耳他语` |
| 54 | `SQ_AL` | enum |  | `sq-AL` | `Shqip` | `阿尔巴尼亚语` |
| 55 | `MK_MK` | enum |  | `mk-MK` | `Македонски` | ` 北马其顿语` |

<a id="opensdkmsgrcptstatusenum"></a>
## OpenSdkMsgRcptStatusEnum

基线类：`robot.glory.tas.common.enums.MsgRcptStatusEnum`

| # | 字段名 | 类型 | 说明 | `value` |
| --- | --- | --- | --- | --- |
| 1 | `MSG_RCPT_STATUS_IGNORE` | enum | 忽略状态，该状态忽略处理，数据库实际没有该状态 | `-1` |
| 2 | `MSG_RCPT_STATUS_CANCEL` | enum | 取消 | `0` |
| 3 | `MSG_RCPT_STATUS_NO` | enum | 未处理 | `1` |
| 4 | `MSG_RCPT_STATUS_EXCEPTION` | enum | 异常消息，会两分钟后自动重发. | `2` |
| 5 | `MSG_RCPT_STATUS_EXCEPTION_NO_RE` | enum | 异常不重发，可手动重发。 | `3` |
| 6 | `MSG_RCPT_STATUS_ABANDON` | enum | 废弃, 不能重发。 | `4` |
| 7 | `MSG_RCPT_STATUS_TRIGGER` | enum | 消息触发 | `5` |
| 8 | `MSG_RCPT_STATUS_DELAY_HANDLING` | enum | 延迟处理，在延迟消息队列中的消息状态 | `6` |
| 9 | `MSG_RCPT_STATUS_YES` | enum | 已处理 | `9` |

<a id="opensdkpositiontypeenum"></a>
## OpenSdkPositionTypeEnum

基线类：`robot.glory.tas.frame.msg.v3.enums.PositionTypeEnum`

| # | 字段名 | 类型 | 说明 | `value` | `type` |
| --- | --- | --- | --- | --- | --- |
| 1 | `SITE_00` | enum | 站点别名 | `00` | `SITE` |
| 2 | `MAT_LABEL_01` | enum | 物料特征值编号 | `01` | `MAT_LABEL` |
| 3 | `ZONE_02` | enum | 策略 | `02` | `ZONE` |
| 4 | `CARRIER_03` | enum | 通过货架编号获取位置 | `03` | `CARRIER` |
| 5 | `ZONE_04` | enum | 目标所处区域编号 | `04` | `ZONE` |
| 6 | `STORAGE_05` | enum | 仓位别名 | `05` | `BIN` |
| 7 | `STACK_06` | enum | 巷道编号 | `06` | `STACK` |
| 8 | `CARRIER_07` | enum | 通过容器编号获取位置 | `07` | `CARRIER` |
| 9 | `CHANNEL_STRATEGY_08` | enum | 巷道策略，先从哪里找，再从哪里找的 | `08` | `ZONE` |
| 10 | `ZONE_09` | enum | 巷道区域 | `09` | `ZONE` |
| 11 | `STACK_BIN_10` | enum | 通过货架类型获取位置 | `10` | `BIN` |
| 12 | `EQPT_11` | enum | 输送线（机台）编号 | `11` | `EQPT` |
| 13 | `EQPT_12` | enum | CTU工作站编号 | `12` | `EQPT` |
| 14 | `CARRIER_13` | enum | 搬运巷道指定货架出库 | `13` | `CARRIER` |
| 15 | `CHANNEL_14` | enum | CTU 通道号 | `14` | `CHANNEL` |
| 16 | `AREA_STATION_15` | enum | 多工位区域 | `15` | `AREA_STATION` |

<a id="opensdkresourcerelationtypeenum"></a>
## OpenSdkResourceRelationTypeEnum

基线类：`robot.glory.cms.constant.ResourceRelationTypeEnum`

| # | 字段名 | 类型 | 说明 | `value` |
| --- | --- | --- | --- | --- |
| 1 | `CARRIER_AMR` | enum | 搬运对象和AMR关联关系 | `CARRIER_AMR` |
| 2 | `CARRIER_ROTATE_AMR` | enum | 载具可旋转车型关系 | `CARRIER_ROTATE_AMR` |
| 3 | `CARRIER_SHORT_IN_AMR` | enum | 载具短边可进车型关系 | `CARRIER_SHORT_IN_AMR` |
| 4 | `SLOT_AMR` | enum | 存储单元与AMR关联关系 | `SLOT_AMR` |
| 5 | `SLOT_CARRIER` | enum | 存储单元与搬运对象关联关系 | `SLOT_CARRIER` |
| 6 | `ZONE_AMR` | enum | 区域与AMR关联关系 | `ZONE_AMR` |
| 7 | `ZONE_CARRIER` | enum | 区域与搬运对象关联关系 | `ZONE_CARRIER` |
| 8 | `ZONE_LIFT` | enum | 区域与电梯关联关系 | `ZONE_LIFT` |
| 9 | `ZONE_LINK` | enum | 区域与地图连接点关联关系 | `ZONE_LINK` |
| 10 | `LIFT_AMR` | enum | 电梯与AMR关联关系 | `LIFT_AMR` |
| 11 | `LIFT_CARRIER` | enum | 电梯与搬运对象关联关系 | `LIFT_CARRIER` |
| 12 | `STACK_CARRIER` | enum | 巷道与载具关联关系 | `STACK_CARRIER` |
| 13 | `STACK_AMR` | enum | 巷道与AMR关联关系 | `STACK_AMR` |
| 14 | `SLOT_CHARGE_AMR` | enum | 存储单元与充电AMR关联关系 | `SLOT_CHARGE_AMR` |

<a id="opensdkresourcetypeenum"></a>
## OpenSdkResourceTypeEnum

基线类：`robot.glory.cms.constant.ResourceTypeEnum`

| # | 字段名 | 类型 | 说明 | `value` |
| --- | --- | --- | --- | --- |
| 1 | `ZONE` | enum | 区域 | `ZONE` |
| 2 | `LIFT` | enum | 电梯 | `LIFT` |
| 3 | `LINK` | enum | 地图连接点 | `LINK` |
| 4 | `SITE` | enum | 站点 | `SITE` |
| 5 | `SITE_TYPE` | enum | 站点类型 | `SITE_TYPE` |
| 6 | `BIN` | enum | 仓位 | `BIN` |
| 7 | `AMR` | enum | AMR编号 | `AMR` |
| 8 | `AMR_TYPE` | enum | 车型 | `AMR_TYPE` |
| 9 | `CARRIER` | enum | 载具编号 | `CARRIER` |
| 10 | `CARRIER_TYPE` | enum | 载具类型 | `CARRIER_TYPE` |
| 11 | `CARRIER_TYPE_INFO` | enum | 载具结构 | `CARRIER_TYPE_INFO` |
| 12 | `STACK` | enum | 巷道 | `STACK` |
| 13 | `RACK` | enum | 存储架 | `RACK` |

<a id="opensdkroutelabelenum"></a>
## OpenSdkRouteLabelEnum

基线类：`robot.glory.tas.module.strategy.enums.RouteLabelEnum`

| # | 字段名 | 类型 | 说明 | `value` | `handler` |
| --- | --- | --- | --- | --- | --- |
| 1 | `BACK_OFF` | enum | 退一格, 潜伏车整托出库时。 | `BACK_OFF` | `targetRouteTypeHandlerByOperater` |
| 2 | `PRE_TASK_REAL_SITE` | enum | 预调度,真实任务点 | `PRE_TASK_REAL_SITE` | `targetRouteTypeHandlerByOperater` |

<a id="opensdkroutetypeenum"></a>
## OpenSdkRouteTypeEnum

基线类：`robot.glory.tas.module.strategy.enums.RouteTypeEnum`

| # | 字段名 | 类型 | 说明 | `value` | `handler` |
| --- | --- | --- | --- | --- | --- |
| 1 | `BIN` | enum | 仓位 | `BIN` | `targetRouteTypeHandlerByOperater` |
| 2 | `SITE` | enum | 站点 | `SITE` | `targetRouteTypeHandlerByPod` |
| 3 | `ZONE` | enum | 区域 | `ZONE` | `targetRouteTypeHandlerBySite` |

<a id="opensdksitelockenum"></a>
## OpenSdkSiteLockEnum

基线类：`robot.glory.tas.frame.model.fixresource.slot.msg.enums.SiteLockEnum`

| # | 字段名 | 类型 | 说明 | `value` | `operation` | `enable` |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | `LOCK` | enum | 禁用 | `LOCK` | `1` | `0` |
| 2 | `UNLOCK` | enum | 启用 | `UNLOCK` | `0` | `1` |

<a id="opensdksitestoretypeenum"></a>
## OpenSdkSiteStoreTypeEnum

基线类：`robot.glory.tas.module.strategy.enums.SiteStoreTypeEnum`

| # | 字段名 | 类型 | 说明 | `value` |
| --- | --- | --- | --- | --- |
| 1 | `BACK_TO_BACK` | enum | 背靠背 | `BACK_TO_BACK` |
| 2 | `DENSE` | enum | 密集存储 | `DENSE` |
| 3 | `RACK` | enum | 高位货架 | `RACK` |
| 4 | `DOUBLE_BIN` | enum | 密集存储 | `DOUBLE_BIN` |
| 5 | `STACK` | enum | 巷道存储 | `STACK` |
| 6 | `WORKSTATION` | enum | 工作区 | `WORKSTATION` |
| 7 | `LIFT_CROSS` | enum | 电梯交接点 | `LIFT_CROSS` |
| 8 | `UNION` | enum | 电梯交接点 双车协同，柔性储位 | `UNION` |

<a id="opensdksitetypeenum"></a>
## OpenSdkSiteTypeEnum

基线类：`robot.glory.tas.module.strategy.enums.SiteTypeEnum`

| # | 字段名 | 类型 | 说明 | `value` | `handler` | `storeType` | `siteStatusManager` |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 1 | `BIN_TYPE` | enum |  | `1` | `` | `OpenSdkSiteStoreTypeEnum.DENSE.value(` |  |
| 2 | `WORK_TYPE` | enum |  | `10` | `` | `OpenSdkSiteStoreTypeEnum.WORKSTATION.value(` |  |
| 3 | `CTU_WORK_STATION_TYPE` | enum |  | `45` | `` | `OpenSdkSiteStoreTypeEnum.WORKSTATION.value(` |  |
| 4 | `CTU_ALLOC_WALL_TYPE` | enum |  | `60` | `` | `OpenSdkSiteStoreTypeEnum.WORKSTATION.value(` |  |
| 5 | `BUFFER_BIN_TYPE` | enum |  | `20` | `` | `OpenSdkSiteStoreTypeEnum.BACK_TO_BACK.value(` |  |
| 6 | `STACK_HEAD_TYPE` | enum |  | `53` | `stackSiteTypeHandler` | `OpenSdkSiteStoreTypeEnum.STACK.value(` |  |
| 7 | `STACK_TAIL_TYPE` | enum |  | `54` | `stackSiteTypeHandler` | `OpenSdkSiteStoreTypeEnum.STACK.value(` |  |
| 8 | `STACK_BUFFER_TYPE` | enum |  | `55` | `stackSiteTypeHandler` | `OpenSdkSiteStoreTypeEnum.STACK.value(` |  |
| 9 | `LIFT_CROSS_TYPE` | enum |  | `22` | `` | `OpenSdkSiteStoreTypeEnum.LIFT_CROSS.value(` |  |
| 10 | `LIFT_WAIT_TYPE` | enum |  | `52` | `` | `OpenSdkSiteStoreTypeEnum.BACK_TO_BACK.value(` |  |
| 11 | `MAP_CROSS_TYPE` | enum |  | `26` | `` | `OpenSdkSiteStoreTypeEnum.BACK_TO_BACK.value(` |  |
| 12 | `DRAIN_WATER_TYPE` | enum |  | `70` | `` | `OpenSdkSiteStoreTypeEnum.BACK_TO_BACK.value(` |  |

<a id="opensdkslotbindenum"></a>
## OpenSdkSlotBindEnum

基线类：`robot.glory.tas.frame.model.fixresource.slot.msg.enums.SlotBindEnum`

| # | 字段名 | 类型 | 说明 | `value` | `handler` |
| --- | --- | --- | --- | --- | --- |
| 1 | `BIND` | enum | 封锁 | `BIND` | `slotBindService` |
| 2 | `UNBIND` | enum | 解锁 | `UNBIND` | `slotUnBindService` |
| 3 | `UNION_BIND` | enum | 协同绑定 | `UNION_BIND` | `slotUnionBindService` |
| 4 | `UNION_UNBIND` | enum | 协同解绑 | `UNION_UNBIND` | `slotUnionUnBindService` |

<a id="opensdkslotcategoryenum"></a>
<a id="enum-opensdkslotcategoryenum"></a>
## OpenSdkSlotCategoryEnum

基线类：`robot.glory.tas.module.strategy.enums.SlotCategoryEnum`

| # | 字段名 | 类型 | 说明 | `value` |
| --- | --- | --- | --- | --- |
| 1 | `SITE` | enum | 站点 | `SITE` |
| 2 | `BIN` | enum | 仓位 | `BIN` |

<a id="opensdkstackinoutlockenum"></a>
## OpenSdkStackInOutLockEnum

基线类：`robot.glory.tas.frame.model.fixresource.storage.enums.StackInOutLockEnum`

| # | 字段名 | 类型 | 说明 | `value` | `find` |
| --- | --- | --- | --- | --- | --- |
| 1 | `STACK_LOCK_SOURCE_NONE` | enum | 无锁定 | `0` | `` |
| 2 | `STACK_LOCK_SOURCE_OUT` | enum | 出库锁定 | `1` | `` |
| 3 | `STACK_LOCK_SOURCE_IN` | enum | 入库锁定 | `2` | `` |

<a id="opensdksubtaskstatusenum"></a>
## OpenSdkSubTaskStatusEnum

| # | 字段名 | 类型 | 说明 | `status` | `desc` |
| --- | --- | --- | --- | --- | --- |
| 1 | `NO_EXIST` | enum |  | `-1` | `子任务不存在` |
| 2 | `TASK_START` | enum |  | `1` | `任务开始` |
| 3 | `OUT_STORAGE` | enum |  | `2` | `走出储位` |
| 4 | `TASK_COMPLETE` | enum |  | `3` | `任务完成` |

<a id="opensdktargetrouteenum"></a>
## OpenSdkTargetRouteEnum

基线类：`robot.glory.tas.frame.model.task.enums.TargetRouteEnum`

| # | 字段名 | 类型 | 说明 | `value` |
| --- | --- | --- | --- | --- |
| 1 | `ZONE` | enum | 目标所处区域编号 | `TargetRouteType.ZONE` |
| 2 | `SITE` | enum | 站点别名 | `TargetRouteType.SITE` |
| 3 | `SITE_CODE` | enum | 站点位置编号 | `SITE_CODE` |
| 4 | `STORAGE` | enum | 仓位别名 | `TargetRouteType.STORAGE` |
| 5 | `BIN` | enum | 仓位别名, 与STORAGE一样 | `TargetRouteType.BIN` |
| 6 | `BIN_CODE` | enum | 仓位编号 | `BIN_CODE` |
| 7 | `MAT_LABEL` | enum | 物料特征值编号 | `TargetRouteType.MAT_LABEL` |
| 8 | `CARRIER` | enum | 通过货架编号获取位置 | `TargetRouteType.CARRIER` |
| 9 | `STACK` | enum | 巷道编号 | `TargetRouteType.STACK` |
| 10 | `STACK_LABEL` | enum | 巷道特征值编号 | `TargetRouteType.STACK_LABEL` |
| 11 | `CARRIER_TYPE` | enum | 通过货架类型获取位置 | `TargetRouteType.CARRIER_TYPE` |
| 12 | `BIN_TYPE` | enum | 通过货架类型获取位置 | `TargetRouteType.BIN_TYPE` |
| 13 | `AREA_STATION` | enum | 通过货架类型获取位置 | `TargetRouteType.AREA_STATION` |
| 14 | `PILE_COUNT` | enum |  | `TargetRouteType.PILE_COUNT` |
| 15 | `EQPT` | enum | 外部设备 | `TargetRouteType.EQPT` |
| 16 | `PTL_WALL` | enum | 分播墙 | `TargetRouteType.PTL_WALL` |
| 17 | `RACK` | enum | 高位货架 | `TargetRouteType.RACK` |
| 18 | `MIX_CONDITION` | enum | 策略组合 | `TargetRouteType.MIX_CONDITION` |
| 19 | `DEGREE` | enum | 冷执度 | `TargetRouteType.DEGREE` |
| 20 | `MULTI_BIN_GROUP` | enum | 多升位仓位组 | `TargetRouteType.MULTI_BIN_GROUP` |
| 21 | `CHANNEL` | enum | 通道 | `TargetRouteType.CHANNEL` |

<a id="opensdktargetrouteenum-targetroutetype"></a>
### OpenSdkTargetRouteEnum.TargetRouteType

| # | 字段名 | 类型 | 说明 | 值 |
| --- | --- | --- | --- | --- |
| 1 | `ZONE` | String | 目标所处区域编号 | `ZONE` |
| 2 | `SITE` | String | 站点别名 | `SITE` |
| 3 | `STORAGE` | String | 仓位别名 | `STORAGE` |
| 4 | `BIN` | String | 仓位别名, 与STORAGE一样 | `BIN` |
| 5 | `MAT_LABEL` | String | 物料特征值编号 | `MAT_LABEL` |
| 6 | `CARRIER` | String | 通过货架编号获取位置 | `CARRIER` |
| 7 | `STACK` | String | 巷道编号 | `STACK` |
| 8 | `STACK_LABEL` | String | 巷道特征值编号 | `STACK_LABEL` |
| 9 | `CHANNEL` | String |  | `CHANNEL` |
| 10 | `CARRIER_TYPE` | String | 通过货架类型获取位置 | `CARRIER_TYPE` |
| 11 | `BIN_TYPE` | String | 通过货架类型获取位置 | `BIN_TYPE` |
| 12 | `AREA_STATION` | String | 通过货架类型获取位置 | `AREA_STATION` |
| 13 | `MIX_CONDITION` | String | 策略组合 | `MIX_CONDITION` |
| 14 | `PILE_COUNT` | String |  | `PILE_COUNT` |
| 15 | `EQPT` | String | 外部设备 | `EQPT` |
| 16 | `PTL_WALL` | String | 分播墙 | `PTL_WALL` |
| 17 | `RACK` | String | 高位货架 | `RACK` |
| 18 | `DEGREE` | String | 冷执度 | `DEGREE` |
| 19 | `MULTI_BIN_GROUP` | String | 多升位仓位组 | `MULTI_BIN_GROUP` |

<a id="opensdktaskchainstatusenum"></a>
## OpenSdkTaskChainStatusEnum

基线类：`robot.glory.tas.module.task.enums.TaskChainStatusEnum`

| # | 字段名 | 类型 | 说明 | `value` |
| --- | --- | --- | --- | --- |
| 1 | `TASK_STATUS_INIT` | enum | Task任务初始化 | `-1` |
| 2 | `TASK_STATUS_SEND_EXCEPTION` | enum | TASK任务发送异常 | `0` |
| 3 | `TASK_STATUS_CREATE` | enum | Task任务已创建 | `1` |
| 4 | `TASK_STATUS_START` | enum | Task任务执行中 | `2` |
| 5 | `TASK_STATUS_CANCELING` | enum | Task任务取消中 | `4` |
| 6 | `TASK_STATUS_CANCELED` | enum | Task任务已取消 | `5` |
| 7 | `TASK_STATUS_END` | enum | Task任务已完成 | `9` |
| 8 | `TASK_STATUS_INTERRUPT` | enum | Task任务已打断 | `10` |
| 9 | `TASK_STATUS_MANUAL_END` | enum | Task任务人工完成 | `11` |

<a id="opensdktasunifyerrorcode"></a>
## OpenSdkTasUnifyErrorCode

基线类：`robot.glory.tas.common.errorcode.TasUnifyErrorCode`

| # | 字段名 | 类型 | 说明 | `PRODUCT` | `TAS_COMPONENT` | `SPLIT` | `errorCodeMap` | `code` | `messageCode` | `gbtErrCode` | `errorCode` |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 1 | `DB_DATA_ACCESS_EXCEPTION` | enum |  | `GloryErrorCode.FAIL.getCode(` |  |  |  |  |  |  |  |
| 2 | `INTERFACE_VALIDATION_PARAM_NOT_EXISTED` | enum | 参数不存在 | `01` | `02` | `LEVEL.ERROR` | `MODULE.MODULE_INTERFACE_VALIDATION` | `0001` | `RESULT.TAS_PARAM_NOT_EXISTED` | `GBT.VALID_FAIL` |  |
| 3 | `INTERFACE_VALIDATION_PARAM_EXISTED` | enum | 参数不存在 | `01` | `03` | `LEVEL.ERROR` | `MODULE.MODULE_INTERFACE_VALIDATION` | `0002` | `RESULT.TAS_PARAM_EXISTED` | `GBT.VALID_FAIL` |  |
| 4 | `INTERFACE_VALIDATION_PARAM_NOT_SUPPORTED` | enum | xxxx不支持 | `01` | `04` | `LEVEL.ERROR` | `MODULE.MODULE_INTERFACE_VALIDATION` | `0003` | `RESULT.TAS_PARAM_NOT_SUPPORTED` | `GBT.VALID_FAIL` |  |
| 5 | `INTERFACE_VALIDATION_PARAM_NOT_BLANK` | enum | xxxx不能为空 | `01` | `05` | `LEVEL.ERROR` | `MODULE.MODULE_INTERFACE_VALIDATION` | `0004` | `RESULT.TAS_PARAM_NOT_BLANK` | `GBT.VALID_FAIL` |  |
| 6 | `INTERFACE_VALIDATION_PARAM_NOT_CONFLICT` | enum | 接口参数与模板参数冲突 | `01` | `06` | `LEVEL.ERROR` | `MODULE.MODULE_INTERFACE_VALIDATION` | `0005` | `RESULT.TAS_PARAM_NOT_CONFLICT` | `GBT.VALID_FAIL` |  |
| 7 | `INTERFACE_VALIDATION_PARAM_TASK_GROUP_SEND_PRE_TASK_FIRST` | enum |  | `01` | `08` | `LEVEL.ERROR` | `MODULE.MODULE_INTERFACE_VALIDATION` | `0006` | `RESULT.TAS_PARAM_TASK_GROUP_SEND_PRE_TASK_FIRST` | `GBT.TASK_NOT_START` |  |
| 8 | `INTERFACE_VALIDATION_PARAM_TASK_SEQ_SEND_PRE_TASK_FIRST` | enum |  | `01` | `09` | `LEVEL.ERROR` | `MODULE.MODULE_INTERFACE_VALIDATION` | `0007` | `RESULT.TAS_PARAM_TASK_SEQ_SEND_PRE_TASK_FIRST` | `GBT.TASK_NOT_START` |  |
| 9 | `INTERFACE_VALIDATION_PARAM_GROUP_TASK_NOT_EXIST` | enum |  | `01` | `11` | `LEVEL.ERROR` | `MODULE.MODULE_INTERFACE_VALIDATION` | `0008` | `RESULT.TAS_PARAM_TASK_SEQ_SEND_PRE_TASK_FIRST` | `GBT.VALID_FAIL` |  |
| 10 | `INTERFACE_VALIDATION_PARAM_TASK_GROUP_GREATER` | enum |  | `01` | `10` | `LEVEL.ERROR` | `MODULE.MODULE_INTERFACE_VALIDATION` | `000a` | `RESULT.TAS_PARAM_TASK_GROUP_GREATER` | `GBT.VALID_FAIL` |  |
| 11 | `INTERFACE_VALIDATION_TASK_NOT_INIT_STATUS` | enum |  | `01` | `12` | `LEVEL.ERROR` | `MODULE.MODULE_INTERFACE_VALIDATION` | `000b` | `RESULT.TAS_TASK_NOT_INIT_STATUS` | `GBT.VALID_FAIL` |  |
| 12 | `INTERFACE_VALIDATION_PARAM_TASK_GROUP_EXECUTE_GREATER` | enum | 正在执行的任务组数，不能大于{0} | `01` | `10` | `LEVEL.ERROR` | `MODULE.MODULE_INTERFACE_VALIDATION` | `000c` | `RESULT.TAS_PARAM_TASK_GROUP_EXECUTE_GREATER` | `GBT.VALID_FAIL` |  |
| 13 | `INTERFACE_VALIDATION_PARAM_TASK_GROUP_TASKS_GREATER` | enum | 组内任务数不能超过{0} | `01` | `10` | `LEVEL.ERROR` | `MODULE.MODULE_INTERFACE_VALIDATION` | `000d` | `RESULT.TAS_PARAM_TASK_GROUP_TASKS_GREATER` | `GBT.VALID_FAIL` |  |
| 14 | `INTERFACE_VALIDATION_PARAM_TASK_GROUP_SEQ_NOT_MATCH` | enum | 组间有序时同一组任务的组顺序需一致 | `01` | `10` | `LEVEL.ERROR` | `MODULE.MODULE_INTERFACE_VALIDATION` | `000e` | `RESULT.TAS_PARAM_TASK_GROUP_SEQ_NOT_MATCH` | `GBT.VALID_FAIL` |  |
| 15 | `INTERFACE_VALIDATION_PARAM_TASK_ADJUST_MUST_HAVE_TARGET_ROUTE` | enum | 理货任务必须传目标路径 | `01` | `10` | `LEVEL.ERROR` | `MODULE.MODULE_INTERFACE_VALIDATION` | `000f` | `RESULT.TAS_PARAM_TASK_ADJUST_MUST_HAVE_TARGET_ROUTE` | `GBT.VALID_FAIL` |  |
| 16 | `INTERFACE_VALIDATION_PARAM_TASK_ADJUST_TARGET_ROUTE_MUST_TWO` | enum | 理货任务目标路径必须是两个 | `01` | `10` | `LEVEL.ERROR` | `MODULE.MODULE_INTERFACE_VALIDATION` | `0010` | `RESULT.TAS_PARAM_TASK_ADJUST_TARGET_ROUTE_MUST_TWO` | `GBT.VALID_FAIL` |  |
| 17 | `INTERFACE_VALIDATION_PARAM_TASK_ADJUST_SRC_TARGET_ROUTE_MUST_CARRIER` | enum | 理货任务起点类型必须是CARRIER | `01` | `10` | `LEVEL.ERROR` | `MODULE.MODULE_INTERFACE_VALIDATION` | `0011` | `RESULT.TAS_PARAM_TASK_ADJUST_SRC_TARGET_ROUTE_MUST_CARRIER` | `GBT.VALID_FAIL` |  |
| 18 | `INTERFACE_VALIDATION_PARAM_TASK_ADJUST_DST_TARGET_ROUTE_MUST_STORAGE` | enum | 理货任务目标点类型必须是STORAGE | `01` | `10` | `LEVEL.ERROR` | `MODULE.MODULE_INTERFACE_VALIDATION` | `0012` | `RESULT.TAS_PARAM_TASK_ADJUST_DST_TARGET_ROUTE_MUST_STORAGE` | `GBT.VALID_FAIL` |  |
| 19 | `INTERFACE_VALIDATION_PARAM_TASK_ADJUST_CARRIER_EXIST_UN_COMPLETE_TASK` | enum | 理货的载具({})存在其他未完成的任务 | `01` | `10` | `LEVEL.ERROR` | `MODULE.MODULE_INTERFACE_VALIDATION` | `0013` | `RESULT.TAS_PARAM_TASK_ADJUST_CARRIER_EXIST_UN_COMPLETE_TASK` | `GBT.VALID_FAIL` |  |
| 20 | `INTERFACE_VALIDATION_PARAM_TASK_ADJUST_DST_BIN_EXIST_UN_COMPLETE_TASK` | enum | 理货的目标点({})存在其他未完成的任务 | `01` | `10` | `LEVEL.ERROR` | `MODULE.MODULE_INTERFACE_VALIDATION` | `0014` | `RESULT.TAS_PARAM_TASK_ADJUST_DST_BIN_EXIST_UN_COMPLETE_TASK` | `GBT.VALID_FAIL` |  |
| 21 | `INTERFACE_VALIDATION_PARAM_NOT_ENABLE` | enum |  | `01` | `02` | `LEVEL.ERROR` | `MODULE.MODULE_INTERFACE_VALIDATION` | `0015` | `RESULT.TAS_PARAM_NOT_ENABLE` | `GBT.VALID_FAIL` |  |
| 22 | `INTERFACE_VALIDATION_BIND_SITE_FULL` | enum |  | `01` | `13` | `LEVEL.ERROR` | `MODULE.MODULE_INTERFACE_VALIDATION` | `0016` | `RESULT.TAS_BIND_SITE_FULL` | `GBT.VALID_FAIL` |  |
| 23 | `INTERFACE_VALIDATION_BIND_REPEAT` | enum |  | `01` | `14` | `LEVEL.ERROR` | `MODULE.MODULE_INTERFACE_VALIDATION` | `0017` | `RESULT.TAS_BIND_REPEAT` | `GBT.VALID_FAIL` |  |
| 24 | `INTERFACE_VALIDATION_BIND_REPEAT_BIN` | enum |  | `01` | `14` | `LEVEL.ERROR` | `MODULE.MODULE_INTERFACE_VALIDATION` | `0018` | `RESULT.TAS_BIND_REPEAT_BIN` | `GBT.VALID_FAIL` |  |
| 25 | `INTERFACE_VALIDATION_BIND_INNER_SLOT_TASK_EXISTED` | enum |  | `01` | `15` | `LEVEL.ERROR` | `MODULE.MODULE_INTERFACE_VALIDATION` | `0019` | `RESULT.TAS_BIND_INNER_SLOT_TASK_EXISTED` | `GBT.VALID_FAIL` |  |
| 26 | `INTERFACE_VALIDATION_BIND_INNER_SLOT_FIRST` | enum |  | `01` | `16` | `LEVEL.ERROR` | `MODULE.MODULE_INTERFACE_VALIDATION` | `001a` | `RESULT.TAS_BIND_INNER_SLOT_FIRST` | `GBT.VALID_FAIL` |  |
| 27 | `INTERFACE_VALIDATION_UNBIND_OUTER_SLOT_FIRST` | enum |  | `01` | `16` | `LEVEL.ERROR` | `MODULE.MODULE_INTERFACE_VALIDATION` | `001b` | `RESULT.TAS_UNBIND_OUTER_SLOT_FIRST` | `GBT.VALID_FAIL` |  |
| 28 | `INTERFACE_VALIDATION_STACK_CHECK_INVALID` | enum |  | `01` | `17` | `LEVEL.ERROR` | `MODULE.MODULE_INTERFACE_VALIDATION` | `001c` | `RESULT.TAS_STACK_CHECK_INVALID` | `GBT.VALID_FAIL` |  |
| 29 | `INTERFACE_VALIDATION_BIND_STACK_IN_CAPACITY_FULL` | enum |  | `01` | `18` | `LEVEL.ERROR` | `MODULE.MODULE_INTERFACE_VALIDATION` | `001d` | `RESULT.TAS_BIND_STACK_IN_CAPACITY_FULL` | `GBT.VALID_FAIL` |  |
| 30 | `INTERFACE_VALIDATION_BIND_STACK_OUT_CAPACITY_FULL` | enum |  | `01` | `18` | `LEVEL.ERROR` | `MODULE.MODULE_INTERFACE_VALIDATION` | `001e` | `RESULT.TAS_BIND_STACK_OUT_CAPACITY_FULL` | `GBT.VALID_FAIL` |  |
| 31 | `INTERFACE_VALIDATION_BIND_CARRIER_SITE_NOT_ALL_EMPTY` | enum |  | `01` | `19` | `LEVEL.ERROR` | `MODULE.MODULE_INTERFACE_VALIDATION` | `001f` | `RESULT.TAS_BIND_CARRIER_SITE_NOT_ALL_EMPTY` | `GBT.VALID_FAIL` |  |
| 32 | `INTERFACE_VALIDATION_UNBIND_REPEAT` | enum |  | `01` | `20` | `LEVEL.ERROR` | `MODULE.MODULE_INTERFACE_VALIDATION` | `0020` | `RESULT.TAS_UNBIND_REPEAT` | `GBT.VALID_FAIL` |  |
| 33 | `INTERFACE_VALIDATION_UNBIND_OUTER_SLOT_TASK_EXISTED` | enum |  | `01` | `21` | `LEVEL.ERROR` | `MODULE.MODULE_INTERFACE_VALIDATION` | `0021` | `RESULT.TAS_UNBIND_OUTER_SLOT_TASK_EXISTED` | `GBT.VALID_FAIL` |  |
| 34 | `INTERFACE_VALIDATION_BIND_INNER_SLOT_STU_TASK_EXISTED` | enum |  | `01` | `21` | `LEVEL.ERROR` | `MODULE.MODULE_INTERFACE_VALIDATION` | `0022` | `RESULT.TAS_BIND_INNER_SLOT_STU_TASK_EXISTED` | `GBT.VALID_FAIL` |  |
| 35 | `INTERFACE_VALIDATION_UNBIND_FLEXIBLE_SLOT_LOCKED` | enum |  | `01` | `21` | `LEVEL.ERROR` | `MODULE.MODULE_INTERFACE_VALIDATION` | `0023` | `RESULT.TAS_UNBIND_FLEXIBLE_SLOT_LOCKED` | `GBT.VALID_FAIL` |  |
| 36 | `INTERFACE_VALIDATION_UNBIND_OUTER_CARRIER_TASK_EXISTED` | enum |  | `01` | `21` | `LEVEL.ERROR` | `MODULE.MODULE_INTERFACE_VALIDATION` | `0024` | `RESULT.TAS_UNBIND_OUTER_CARRIER_TASK_EXISTED` | `GBT.VALID_FAIL` |  |
| 37 | `INTERFACE_VALIDATION_OUTER_SLOT_TASK_EXISTED` | enum |  | `01` | `21` | `LEVEL.ERROR` | `MODULE.MODULE_INTERFACE_VALIDATION` | `0025` | `RESULT.TAS_OUTER_SLOT_TASK_EXISTED` | `GBT.VALID_FAIL` |  |
| 38 | `INTERFACE_VALIDATION_UNBIND_OUTER_SLOT_EMPTY` | enum |  | `01` | `22` | `LEVEL.ERROR` | `MODULE.MODULE_INTERFACE_VALIDATION` | `0026` | `RESULT.TAS_UNBIND_OUTER_SLOT_EMPTY` | `GBT.VALID_FAIL` |  |
| 39 | `INTERFACE_VALIDATION_UNBIND_STACK_OUT_CAPACITY_FULL` | enum |  | `01` | `23` | `LEVEL.ERROR` | `MODULE.MODULE_INTERFACE_VALIDATION` | `0027` | `RESULT.TAS_UNBIND_STACK_OUT_CAPACITY_FULL` | `GBT.VALID_FAIL` |  |
| 40 | `INTERFACE_VALIDATION_UNBIND_SITE_CARRIER_DIFFER` | enum |  | `01` | `24` | `LEVEL.ERROR` | `MODULE.MODULE_INTERFACE_VALIDATION` | `0028` | `RESULT.TAS_UNBIND_SITE_CARRIER_DIFFER` | `GBT.VALID_FAIL` |  |
| 41 | `INTERFACE_VALIDATION_UNBIND_CARRIER_SLOT_DIFFER` | enum |  | `01` | `24` | `LEVEL.ERROR` | `MODULE.MODULE_INTERFACE_VALIDATION` | `0029` | `RESULT.TAS_UNBIND_CARRIER_SLOT_DIFFER` | `GBT.VALID_FAIL` |  |
| 42 | `INTERFACE_VALIDATION_BIND_FAIL_FLEXIBLE_BIN_LOCKED` | enum |  | `01` | `24` | `LEVEL.ERROR` | `MODULE.MODULE_INTERFACE_VALIDATION` | `002a` | `RESULT.TAS_BIND_FAIL_FLEXIBLE_BIN_LOCKED` | `GBT.VALID_FAIL` |  |
| 43 | `INTERFACE_VALIDATION_BIND_FAIL_FLEXIBLE_BIN_NO_IN_CAPACITY` | enum |  | `01` | `24` | `LEVEL.ERROR` | `MODULE.MODULE_INTERFACE_VALIDATION` | `002b` | `RESULT.TAS_BIND_FAIL_FLEXIBLE_BIN_NO_IN_CAPACITY` | `GBT.VALID_FAIL` |  |
| 44 | `INTERFACE_VALIDATION_MSG_REPEAT` | enum |  | `01` | `25` | `LEVEL.ERROR` | `MODULE.MODULE_INTERFACE_VALIDATION` | `002c` | `RESULT.TAS_MSG_REPEAT` | `GBT.VALID_FAIL` |  |
| 45 | `INTERFACE_VALIDATION_PARAM_ROBOT_GROUPS_NOT_MATCH` | enum |  | `01` | `26` | `LEVEL.ERROR` | `MODULE.MODULE_INTERFACE_VALIDATION` | `002d` | `RESULT.TAS_PARAM_ROBOT_GROUPS_NOT_MATCH` | `GBT.ROBOT_GROUPS_NOT_MATCH` |  |
| 46 | `INTERFACE_VALIDATION_PARAM_ROBOT_CODE_NOT_MATCH` | enum |  | `01` | `27` | `LEVEL.ERROR` | `MODULE.MODULE_INTERFACE_VALIDATION` | `002e` | `RESULT.TAS_PARAM_ROBOT_CODE_NOT_MATCH` | `GBT.ROBOT_CODE_NOT_MATCH` |  |
| 47 | `INTERFACE_VALIDATION_PARAM_REQUEST_DUPLICATE` | enum |  | `01` | `28` | `LEVEL.ERROR` | `MODULE.MODULE_INTERFACE_VALIDATION` | `002f` | `RESULT.TAS_PARAM_REQUEST_DUPLICATE` | `GBT.REQUEST_DUPLICATE` |  |
| 48 | `INTERFACE_VALIDATION_PARAM_FORMAT_ERROR` | enum |  | `01` | `30` | `LEVEL.ERROR` | `MODULE.MODULE_INTERFACE_VALIDATION` | `0030` | `RESULT.TAS_PARAM_FORMAT_ERROR` | `GBT.VALID_FAIL` |  |
| 49 | `INTERFACE_VALIDATION_PARAM_TASK_NOT_START` | enum |  | `01` | `31` | `LEVEL.ERROR` | `MODULE.MODULE_INTERFACE_VALIDATION` | `0031` | `RESULT.TAS_PARAM_TASK_NOT_START` | `GBT.TASK_NOT_START` |  |
| 50 | `INTERFACE_VALIDATION_PARAM_TASK_FINISHED` | enum |  | `01` | `32` | `LEVEL.ERROR` | `MODULE.MODULE_INTERFACE_VALIDATION` | `0032` | `RESULT.TAS_PARAM_TASK_FINISHED` | `GBT.TASK_FINISHED` |  |
| 51 | `INTERFACE_VALIDATION_PARAM_TASK_INIT` | enum |  | `01` | `32` | `LEVEL.ERROR` | `MODULE.MODULE_INTERFACE_VALIDATION` | `0033` | `RESULT.TAS_PARAM_TASK_INIT` | `GBT.TASK_INIT` |  |
| 52 | `INTERFACE_VALIDATION_PARAM_TASK_TYPE_NOT_SUPPORT` | enum |  | `01` | `33` | `LEVEL.ERROR` | `MODULE.MODULE_INTERFACE_VALIDATION` | `0034` | `RESULT.TAS_PARAM_TASK_TYPE_NOT_SUPPORT` | `GBT.TASK_TYPE_NOT_SUPPORT` |  |
| 53 | `INTERFACE_VALIDATION_PARAM_TASK_CANCEL_REJECT` | enum |  | `01` | `34` | `LEVEL.ERROR` | `MODULE.MODULE_INTERFACE_VALIDATION` | `0035` | `RESULT.TAS_PARAM_TASK_CANCEL_REJECT` | `GBT.TASK_CANCEL_REJECT` |  |
| 54 | `INTERFACE_VALIDATION_PARAM_STACK_LABEL_DIFF` | enum |  | `01` | `35` | `LEVEL.ERROR` | `MODULE.MODULE_INTERFACE_VALIDATION` | `0036` | `RESULT.TAS_PARAM_STACK_LABEL_DIFF` | `GBT.VALID_FAIL` |  |
| 55 | `INTERFACE_VALIDATION_PARAM_STACK_LABEL_NO_OPEN` | enum |  | `01` | `36` | `LEVEL.ERROR` | `MODULE.MODULE_INTERFACE_VALIDATION` | `0037` | `RESULT.TAS_PARAM_STACK_LABEL_NO_OPEN` | `GBT.VALID_FAIL` |  |
| 56 | `INTERFACE_VALIDATION_PARAM_STACK_SITE_NOT_CONFIG` | enum |  | `01` | `37` | `LEVEL.ERROR` | `MODULE.MODULE_INTERFACE_VALIDATION` | `0038` | `RESULT.TAS_PARAM_STACK_SITE_NOT_CONFIG` | `GBT.VALID_FAIL` |  |
| 57 | `INTERFACE_VALIDATION_NOT_STACK_INPUT_LABEL` | enum |  | `01` | `38` | `LEVEL.ERROR` | `MODULE.MODULE_INTERFACE_VALIDATION` | `0039` | `RESULT.TAS_NOT_STACK_INPUT_LABEL` | `GBT.VALID_FAIL` |  |
| 58 | `INTERFACE_VALIDATION_BIND_STACK_CARRIER_DIFF` | enum |  | `01` | `39` | `LEVEL.ERROR` | `MODULE.MODULE_INTERFACE_VALIDATION` | `003a` | `RESULT.TAS_BIND_STACK_CARRIER_DIFF` | `GBT.VALID_FAIL` |  |
| 59 | `INTERFACE_VALIDATION_BIND_STACK_BY_SEQ` | enum |  | `01` | `40` | `LEVEL.ERROR` | `MODULE.MODULE_INTERFACE_VALIDATION` | `003b` | `RESULT.TAS_BIND_STACK_BY_SEQ` | `GBT.VALID_FAIL` |  |
| 60 | `INTERFACE_VALIDATION_UNBIND_STACK_BY_SEQ` | enum |  | `01` | `41` | `LEVEL.ERROR` | `MODULE.MODULE_INTERFACE_VALIDATION` | `003c` | `RESULT.TAS_UNBIND_STACK_BY_SEQ` | `GBT.VALID_FAIL` |  |
| 61 | `INTERFACE_VALIDATION_UNBIND_SLOT_BY_SEQ` | enum |  | `01` | `41` | `LEVEL.ERROR` | `MODULE.MODULE_INTERFACE_VALIDATION` | `003d` | `RESULT.TAS_UNBIND_SLOT_BY_SEQ` | `GBT.VALID_FAIL` |  |
| 62 | `INTERFACE_VALIDATION_STACK_HAS_TASK_NOT_BIND` | enum |  | `01` | `42` | `LEVEL.ERROR` | `MODULE.MODULE_INTERFACE_VALIDATION` | `003e` | `RESULT.TAS_STACK_HAS_TASK_NOT_BIND` | `GBT.VALID_FAIL` |  |
| 63 | `INTERFACE_VALIDATION_CARRIER_LIFT_NOT_UNBIND` | enum |  | `01` | `42` | `LEVEL.ERROR` | `MODULE.MODULE_INTERFACE_VALIDATION` | `003f` | `RESULT.TAS_CARRIER_LIFT_NOT_UNBIND` | `GBT.VALID_FAIL` |  |
| 64 | `INTERFACE_VALIDATION_CARRIER_TASK_NOT_FINISH_NOT_UNBIND` | enum |  | `01` | `42` | `LEVEL.ERROR` | `MODULE.MODULE_INTERFACE_VALIDATION` | `0040` | `RESULT.TAS_CARRIER_TASK_NOT_FINISH_NOT_UNBIND` | `GBT.VALID_FAIL` |  |
| 65 | `INTERFACE_VALIDATION_POD_TASK_NOT_FINISH_NOT_UNBIND` | enum |  | `01` | `42` | `LEVEL.ERROR` | `MODULE.MODULE_INTERFACE_VALIDATION` | `0041` | `RESULT.TAS_POD_TASK_NOT_FINISH_NOT_UNBIND` | `GBT.VALID_FAIL` |  |
| 66 | `INTERFACE_VALIDATION_MESSAGE_TO_RCS_FAIL` | enum |  | `01` | `43` | `LEVEL.ERROR` | `MODULE.MODULE_INTERFACE_VALIDATION` | `0042` | `RESULT.TAS_MESSAGE_TO_RCS_FAIL` | `GBT.VALID_FAIL` |  |
| 67 | `INTERFACE_VALIDATION_MESSAGE_TO_WCS_FAIL` | enum |  | `01` | `43` | `LEVEL.ERROR` | `MODULE.MODULE_INTERFACE_VALIDATION` | `0043` | `RESULT.TAS_MESSAGE_TO_WCS_FAIL` | `GBT.VALID_FAIL` |  |
| 68 | `INTERFACE_VALIDATION_STACK_HAS_TASK` | enum |  | `01` | `43` | `LEVEL.ERROR` | `MODULE.MODULE_INTERFACE_VALIDATION` | `0044` | `RESULT.TAS_STACK_HAS_TASK` | `GBT.VALID_FAIL` |  |
| 69 | `INTERFACE_VALIDATION_STACKS_NOT_SAME_MAP` | enum |  | `01` | `44` | `LEVEL.ERROR` | `MODULE.MODULE_INTERFACE_VALIDATION` | `0045` | `RESULT.TAS_STACKS_NOT_SAME_MAP` | `GBT.VALID_FAIL` |  |
| 70 | `INTERFACE_VALIDATION_PARAM_ERROR` | enum |  | `01` | `45` | `LEVEL.ERROR` | `MODULE.MODULE_INTERFACE_VALIDATION` | `0046` | `RESULT.TAS_PARAM_ERROR` | `GBT.VALID_FAIL` |  |
| 71 | `INTERFACE_VALIDATION_OBJECT_NOT_ENABLE` | enum |  | `01` | `02` | `LEVEL.ERROR` | `MODULE.MODULE_INTERFACE_VALIDATION` | `0047` | `RESULT.TAS_OBJECT_NOT_ENABLE` | `GBT.VALID_FAIL` |  |
| 72 | `INTERFACE_VALIDATION_PAUSE_ZONE_PARAM_MAP_ERROR` | enum |  | `01` | `43` | `LEVEL.ERROR` | `MODULE.MODULE_INTERFACE_VALIDATION` | `0048` | `RESULT.TAS_PAUSE_ZONE_PARAM_MAP_ERROR` | `GBT.VALID_FAIL` |  |
| 73 | `INTERFACE_VALIDATION_PAUSE_ZONE_AREA_COORDINATE_EMPTY` | enum |  | `01` | `44` | `LEVEL.ERROR` | `MODULE.MODULE_INTERFACE_VALIDATION` | `0049` | `RESULT.TAS_PAUSE_ZONE_AREA_COORDINATE_EMPTY` | `GBT.VALID_FAIL` |  |
| 74 | `INTERFACE_VALIDATION_PAUSE_ZONE_AREA_CATEGORY_ERROR` | enum |  | `01` | `45` | `LEVEL.ERROR` | `MODULE.MODULE_INTERFACE_VALIDATION` | `004a` | `RESULT.TAS_PAUSE_ZONE_AREA_CATEGORY_ERROR` | `GBT.VALID_FAIL` |  |
| 75 | `INTERFACE_VALIDATION_HOMING_ZONE_BOOT_TIME_ERROR` | enum |  | `01` | `46` | `LEVEL.ERROR` | `MODULE.MODULE_INTERFACE_VALIDATION` | `004b` | `RESULT.TAS_HOMING_ZONE_BOOT_TIME_ERROR` | `GBT.TIME_MACHINE_REQUIRED` |  |
| 76 | `INTERFACE_VALIDATION_HOMING_ZONE_EXPIRE_TIME_ERROR` | enum |  | `01` | `47` | `LEVEL.ERROR` | `MODULE.MODULE_INTERFACE_VALIDATION` | `004c` | `RESULT.TAS_HOMING_ZONE_EXPIRE_TIME_ERROR` | `GBT.TIME_MACHINE_REQUIRED` |  |
| 77 | `INTERFACE_VALIDATION_BANISH_ZONE_REPEAT_ERROR` | enum |  | `01` | `48` | `LEVEL.ERROR` | `MODULE.MODULE_INTERFACE_VALIDATION` | `004d` | `RESULT.TAS_BANISH_ZONE_REPEAT_ERROR` | `GBT.VALID_FAIL` |  |
| 78 | `INTERFACE_VALIDATION_BANISH_ZONE_EXPIRE_TIME_ERROR` | enum |  | `01` | `49` | `LEVEL.ERROR` | `MODULE.MODULE_INTERFACE_VALIDATION` | `004e` | `RESULT.TAS_BANISH_ZONE_EXPIRE_TIME_ERROR` | `GBT.TIME_MACHINE_REQUIRED` |  |
| 79 | `INTERFACE_VALIDATION_BANISH_ZONE_NEED_TARGET` | enum |  | `01` | `50` | `LEVEL.ERROR` | `MODULE.MODULE_INTERFACE_VALIDATION` | `004f` | `RESULT.TAS_BANISH_ZONE_NEED_TARGET` | `GBT.VALID_FAIL` |  |
| 80 | `INTERFACE_VALIDATION_ZONE_MAP_MULTIPLE` | enum |  | `01` | `50` | `LEVEL.ERROR` | `MODULE.MODULE_INTERFACE_VALIDATION` | `0050` | `RESULT.TAS_ZONE_MAP_MULTIPLE` | `GBT.VALID_FAIL` |  |
| 81 | `INTERFACE_VALIDATION_ZONE_NOT_EXIST` | enum |  | `01` | `50` | `LEVEL.ERROR` | `MODULE.MODULE_INTERFACE_VALIDATION` | `0051` | `RESULT.TAS_ZONE_NOT_EXIST` | `GBT.VALID_FAIL` |  |
| 82 | `INTERFACE_VALIDATION_ZONE_CODE_NOT_EXIST` | enum |  | `01` | `50` | `LEVEL.ERROR` | `MODULE.MODULE_INTERFACE_VALIDATION` | `0052` | `RESULT.TAS_ZONE_CODE_NOT_EXIST` | `GBT.VALID_FAIL` |  |
| 83 | `INTERFACE_VALIDATION_MAP_CODE_NOT_EXIST` | enum |  | `01` | `50` | `LEVEL.ERROR` | `MODULE.MODULE_INTERFACE_VALIDATION` | `0053` | `RESULT.TAS_MAP_CODE_NOT_EXIST` | `GBT.VALID_FAIL` |  |
| 84 | `INTERFACE_VALIDATION_PARAM_AMR_CATEGORY_IN_CONSISTENT` | enum |  | `01` | `51` | `LEVEL.ERROR` | `MODULE.MODULE_INTERFACE_VALIDATION` | `0054` | `RESULT.TAS_PARAM_AMR_CATEGORY_IN_CONSISTENT` | `GBT.VALID_FAIL` |  |
| 85 | `INTERFACE_VALIDATION_PARAM_LENGTH_MORE` | enum |  | `01` | `52` | `LEVEL.ERROR` | `MODULE.MODULE_INTERFACE_VALIDATION` | `0055` | `RESULT.TAS_PARAM_LENGTH_MORE` | `GBT.VALID_FAIL` |  |
| 86 | `INTERFACE_VALIDATION_PARAM_HAS_SPECIAL_CHAR` | enum |  | `01` | `53` | `LEVEL.ERROR` | `MODULE.MODULE_INTERFACE_VALIDATION` | `0056` | `RESULT.TAS_PARAM_HAS_SPECIAL_CHAR` | `GBT.VALID_FAIL` |  |
| 87 | `INTERFACE_VALIDATION_PARAM_NOT_IN_RANGE` | enum |  | `01` | `54` | `LEVEL.ERROR` | `MODULE.MODULE_INTERFACE_VALIDATION` | `0057` | `RESULT.TAS_PARAM_NOT_IN_RANGE` | `GBT.VALID_FAIL` |  |
| 88 | `INTERFACE_VALIDATION_PARAM_NOT_BIND_WITH_TASK` | enum |  | `01` | `55` | `LEVEL.ERROR` | `MODULE.MODULE_INTERFACE_VALIDATION` | `0058` | `RESULT.TAS_PARAM_NOT_BIND_WITH_TASK` | `GBT.VALID_FAIL` |  |
| 89 | `INTERFACE_VALIDATION_PARAM_START_MAP_DIF_END_MAP` | enum |  | `01` | `56` | `LEVEL.ERROR` | `MODULE.MODULE_INTERFACE_VALIDATION` | `0059` | `RESULT.TAS_PARAM_START_MAP_DIF_END_MAP` | `GBT.VALID_FAIL` |  |
| 90 | `INTERFACE_VALIDATION_CAN_NOT_PARSE_CARRIER_TYPE` | enum |  | `01` | `57` | `LEVEL.ERROR` | `MODULE.MODULE_INTERFACE_VALIDATION` | `005a` | `RESULT.TAS_CAN_NOT_PARSE_CARRIER_TYPE` | `GBT.VALID_FAIL` |  |
| 91 | `INTERFACE_VALIDATION_CARRIER_TYPE_NOT_EXISTED` | enum |  | `01` | `58` | `LEVEL.ERROR` | `MODULE.MODULE_INTERFACE_VALIDATION` | `005b` | `RESULT.TAS_CARRIER_TYPE_NOT_EXISTED` | `GBT.VALID_FAIL` |  |
| 92 | `INTERFACE_VALIDATION_PARAM_BIN_NOT_EXCEPTION` | enum |  | `01` | `59` | `LEVEL.ERROR` | `MODULE.MODULE_INTERFACE_VALIDATION` | `005c` | `RESULT.TAS_PARAM_BIN_NOT_EXCEPTION` | `GBT.VALID_FAIL` |  |
| 93 | `INTERFACE_VALIDATION_CARRIER_CODE_REPEAT_ERROR` | enum |  | `01` | `60` | `LEVEL.ERROR` | `MODULE.MODULE_INTERFACE_VALIDATION` | `005d` | `RESULT.TAS_CARRIER_CODE_REPEAT_ERROR` | `GBT.VALID_FAIL` |  |
| 94 | `INTERFACE_VALIDATION_CARRIER_CODE_HAS_BIND_ERROR` | enum |  | `01` | `61` | `LEVEL.ERROR` | `MODULE.MODULE_INTERFACE_VALIDATION` | `005e` | `RESULT.TAS_CARRIER_CODE_HAS_BIND_ERROR` | `GBT.VALID_FAIL` |  |
| 95 | `INTERFACE_VALIDATION_PARAM_SITE_DIR_DIFF` | enum |  | `01` | `59` | `LEVEL.ERROR` | `MODULE.MODULE_INTERFACE_VALIDATION` | `005f` | `RESULT.TAS_PARAM_SITE_DIR_DIFF` | `GBT.VALID_FAIL` |  |
| 96 | `INTERFACE_VALIDATION_PARAM_START_END_SITE_AMR_TYPE_NOT_MATCH` | enum |  | `01` | `27` | `LEVEL.ERROR` | `MODULE.MODULE_INTERFACE_VALIDATION` | `0060` | `RESULT.TAS_PARAM_START_END_SITE_AMR_TYPE_NOT_MATCH` | `GBT.AMR_TYPE_NOT_MATCH` |  |
| 97 | `INTERFACE_VALIDATION_CARRIER_CODE_NOT_EXIST` | enum |  | `01` | `62` | `LEVEL.ERROR` | `MODULE.MODULE_INTERFACE_VALIDATION` | `0061` | `RESULT.TAS_CARRIER_CODE_NOT_EXIST` | `GBT.VALID_FAIL` |  |
| 98 | `INTERFACE_VALIDATION_CARRIER_CODE_IS_NULL` | enum |  | `01` | `63` | `LEVEL.ERROR` | `MODULE.MODULE_INTERFACE_VALIDATION` | `0062` | `RESULT.TAS_CARRIER_CODE_IS_NULL` | `GBT.VALID_FAIL` |  |
| 99 | `INTERFACE_VALIDATION_CARRIER_CODE_OUT_OF_RANGE` | enum |  | `01` | `63` | `LEVEL.ERROR` | `MODULE.MODULE_INTERFACE_VALIDATION` | `0063` | `RESULT.TAS_CARRIER_CODE_OUT_OF_RANGE` | `GBT.VALID_FAIL` |  |
| 100 | `INTERFACE_VALIDATION_TEMP_CARRIER_CODE_OUT_OF_RANGE` | enum |  | `01` | `63` | `LEVEL.ERROR` | `MODULE.MODULE_INTERFACE_VALIDATION` | `0064` | `RESULT.TAS_TEMP_CARRIER_CODE_OUT_OF_RANGE` | `GBT.VALID_FAIL` |  |
| 101 | `INTERFACE_VALIDATION_MSG_NOT_HANDLE_SAME_END` | enum |  | `01` | `64` | `LEVEL.ERROR` | `MODULE.MODULE_INTERFACE_VALIDATION` | `0065` | `RESULT.TAS_MSG_NOT_HANDLE_SAME_END` | `GBT.VALID_FAIL` |  |
| 102 | `INTERFACE_VALIDATION_PARAM_UNBIND` | enum |  | `01` | `65` | `LEVEL.ERROR` | `MODULE.MODULE_INTERFACE_VALIDATION` | `0066` | `RESULT.TAS_PARAM_UNBIND` | `GBT.VALID_FAIL` |  |
| 103 | `INTERFACE_VALIDATION_PARAM_SLOT_NOT_IN_CONVEYOR_AREA` | enum |  | `01` | `66` | `LEVEL.ERROR` | `MODULE.MODULE_INTERFACE_VALIDATION` | `0067` | `RESULT.TAS_PARAM_SLOT_NOT_IN_CONVEYOR_AREA` | `GBT.VALID_FAIL` |  |
| 104 | `INTERFACE_VALIDATION_POD_HAS_BIN_OR_BOX_TASK` | enum |  | `01` | `67` | `LEVEL.ERROR` | `MODULE.MODULE_INTERFACE_VALIDATION` | `0068` | `RESULT.TAS_POD_HAS_BIN_OR_BOX_TASK` | `GBT.VALID_FAIL` |  |
| 105 | `INTERFACE_VALIDATION_BOX_HAS_POD_TASK` | enum |  | `01` | `68` | `LEVEL.ERROR` | `MODULE.MODULE_INTERFACE_VALIDATION` | `0069` | `RESULT.TAS_BOX_HAS_POD_TASK` | `GBT.VALID_FAIL` |  |
| 106 | `INTERFACE_VALIDATION_CTU_TASK_MAP_DIF` | enum |  | `01` | `69` | `LEVEL.ERROR` | `MODULE.MODULE_INTERFACE_VALIDATION` | `006a` | `RESULT.TAS_CTU_TASK_MAP_DIF` | `GBT.VALID_FAIL` |  |
| 107 | `INTERFACE_VALIDATION_CARRIER_HIGHER_THAN_BIN` | enum |  | `01` | `70` | `LEVEL.ERROR` | `MODULE.MODULE_INTERFACE_VALIDATION` | `006b` | `RESULT.TAS_CARRIER_HIGHER_THAN_BIN` | `GBT.VALID_FAIL` |  |
| 108 | `INTERFACE_VALIDATION_CARRIER_NOT_TEMP` | enum |  | `01` | `71` | `LEVEL.ERROR` | `MODULE.MODULE_INTERFACE_VALIDATION` | `006c` | `RESULT.TAS_CARRIER_NOT_TEMP` | `GBT.VALID_FAIL` |  |
| 109 | `INTERFACE_VALIDATION_BIN_NOT_DOCKING` | enum |  | `01` | `71` | `LEVEL.ERROR` | `MODULE.MODULE_INTERFACE_VALIDATION` | `006d` | `RESULT.TAS_BIN_NOT_DOCKING` | `GBT.VALID_FAIL` |  |
| 110 | `INTERFACE_VALIDATION_TYPE_CONVERSION_ERROR` | enum |  | `01` | `72` | `LEVEL.ERROR` | `MODULE.MODULE_INTERFACE_VALIDATION` | `006e` | `RESULT.TYPE_CONVERSION_ERROR` | `GBT.VALID_FAIL` |  |
| 111 | `INTERFACE_VALIDATION_BIN_CODE_SAME_BIN_NAME` | enum |  | `01` | `73` | `LEVEL.ERROR` | `MODULE.MODULE_INTERFACE_VALIDATION` | `006f` | `RESULT.BIN_CODE_SAME_BIN_NAME` | `GBT.VALID_FAIL` |  |
| 112 | `INTERFACE_VALIDATION_SITE_CODE_SAME_SITE_NAME` | enum |  | `01` | `74` | `LEVEL.ERROR` | `MODULE.MODULE_INTERFACE_VALIDATION` | `0070` | `RESULT.SITE_CODE_SAME_SITE_NAME` | `GBT.VALID_FAIL` |  |
| 113 | `INTERFACE_VALIDATION_PARAM_ROBOT_CODE_MUST_ONE` | enum |  | `01` | `26` | `LEVEL.ERROR` | `MODULE.MODULE_INTERFACE_VALIDATION` | `0071` | `RESULT.TAS_PARAM_ROBOT_CODE_MUST_ONE` | `GBT.VALID_FAIL` |  |
| 114 | `INTERFACE_VALIDATION_PARAM_CARRIER_TYPE_NOT_SAME` | enum |  | `01` | `75` | `LEVEL.ERROR` | `MODULE.MODULE_INTERFACE_VALIDATION` | `0072` | `RESULT.TAS_PARAM_CARRIER_TYPE_NOT_SAME` | `GBT.VALID_FAIL` |  |
| 115 | `INTERFACE_VALIDATION_PARAM_CARRIER_DISABLE` | enum |  | `01` | `75` | `LEVEL.ERROR` | `MODULE.MODULE_INTERFACE_VALIDATION` | `0073` | `RESULT.TAS_PARAM_CARRIER_DISABLE` | `GBT.VALID_FAIL` |  |
| 116 | `INTERFACE_VALIDATION_PARAM_CARRIER_CATEGORY_NOT_SAME` | enum |  | `01` | `75` | `LEVEL.ERROR` | `MODULE.MODULE_INTERFACE_VALIDATION` | `0074` | `RESULT.TAS_PARAM_CARRIER_CATEGORY_NOT_SAME` | `GBT.VALID_FAIL` |  |
| 117 | `INTERFACE_VALIDATION_PARAM_CARRIER_DIR_NOT_EXISTED` | enum |  | `01` | `75` | `LEVEL.ERROR` | `MODULE.MODULE_INTERFACE_VALIDATION` | `0075` | `RESULT.TAS_PARAM_CARRIER_DIR_NOT_EXISTED` | `GBT.VALID_FAIL` |  |
| 118 | `INTERFACE_VALIDATION_PR_ERROR_OR_SUBMIT_PARAM_ERROR` | enum |  | `01` | `76` | `LEVEL.ERROR` | `MODULE.MODULE_INTERFACE_VALIDATION` | `0076` | `RESULT.TAS_PR_ERROR_OR_SUBMIT_PARAM_ERROR` | `GBT.VALID_FAIL` |  |
| 119 | `INTERFACE_VALIDATION_CARRIER_HAS_LIFT` | enum |  | `01` | `61` | `LEVEL.ERROR` | `MODULE.MODULE_INTERFACE_VALIDATION` | `0077` | `RESULT.TAS_CARRIER_HAS_LIFT` | `GBT.VALID_FAIL` |  |
| 120 | `INTERFACE_VALIDATION_NOT_FIND_OUT_SITE_FROM_STACK` | enum |  | `01` | `62` | `LEVEL.ERROR` | `MODULE.MODULE_INTERFACE_VALIDATION` | `0078` | `RESULT.TAS_NOT_FIND_OUT_SITE_FROM_STACK` | `GBT.VALID_FAIL` |  |
| 121 | `INTERFACE_VALIDATION_DATA_NOT_SAME_TABLE` | enum |  | `01` | `77` | `LEVEL.ERROR` | `MODULE.MODULE_INTERFACE_VALIDATION` | `0079` | `RESULT.TAS_DATA_NOT_SAME_TABLE` | `GBT.VALID_FAIL` |  |
| 122 | `INTERFACE_VALIDATION_TARGET_ROUTE_TASK_CROUP_NOT_CONTAIN` | enum |  | `01` | `78` | `LEVEL.ERROR` | `MODULE.MODULE_INTERFACE_VALIDATION` | `007a` | `RESULT.TAS_TARGET_ROUTE_TASK_CROUP_NOT_CONTAIN` | `GBT.VALID_FAIL` |  |
| 123 | `INTERFACE_VALIDATION_TASK_SEND_EXCEPTION_NOT_DO_PRIORITY` | enum |  | `01` | `79` | `LEVEL.ERROR` | `MODULE.MODULE_INTERFACE_VALIDATION` | `007b` | `RESULT.TAS_TASK_SEND_EXCEPTION_NOT_DO_PRIORITY` | `GBT.VALID_FAIL` |  |
| 124 | `INTERFACE_VALIDATION_AREA_IS_NOT_COMMON` | enum |  | `01` | `80` | `LEVEL.ERROR` | `MODULE.MODULE_INTERFACE_VALIDATION` | `007c` | `RESULT.TAS_AREA_IS_NOT_COMMON` | `GBT.VALID_FAIL` |  |
| 125 | `INTERFACE_VALIDATION_PARAM_MISSING_SHARE_CODE` | enum |  | `01` | `81` | `LEVEL.ERROR` | `MODULE.MODULE_INTERFACE_VALIDATION` | `007d` | `RESULT.TAS_PARAM_MISSING_SHARE_CODE` | `GBT.VALID_FAIL` |  |
| 126 | `INTERFACE_VALIDATION_GROUP_TASK_TARGET_ROUTE_NOT_WORK_TYPE` | enum |  | `01` | `82` | `LEVEL.ERROR` | `MODULE.MODULE_INTERFACE_VALIDATION` | `007e` | `RESULT.TAS_GROUP_TASK_TARGET_ROUTE_NOT_WORK_TYPE` | `GBT.VALID_FAIL` |  |
| 127 | `INTERFACE_VALIDATION_GROUP_TASK_TARGET_ROUTE_ZONE_SITE_MUST_WORK_TYPE` | enum |  | `01` | `82` | `LEVEL.ERROR` | `MODULE.MODULE_INTERFACE_VALIDATION` | `007f` | `RESULT.TAS_GROUP_TASK_TARGET_ROUTE_ZONE_SITE_MUST_WORK_TYPE` | `GBT.VALID_FAIL` |  |
| 128 | `INTERFACE_VALIDATION_PARAM_DEADLINE_BEFORE_NOW` | enum |  | `01` | `83` | `LEVEL.ERROR` | `MODULE.MODULE_INTERFACE_VALIDATION` | `0080` | `RESULT.TAS_PARAM_DEADLINE_BEFORE_NOW` | `GBT.VALID_FAIL` |  |
| 129 | `INTERFACE_VALIDATION_PARAM_EXCEPTED_TIME_AFTER_DEADLINE` | enum |  | `01` | `83` | `LEVEL.ERROR` | `MODULE.MODULE_INTERFACE_VALIDATION` | `0081` | `RESULT.TAS_PARAM_EXCEPTED_TIME_AFTER_DEADLINE` | `GBT.VALID_FAIL` |  |
| 130 | `INTERFACE_VALIDATION_PARAM_ALLOW_ZERO_ONE` | enum |  | `01` | `84` | `LEVEL.ERROR` | `MODULE.MODULE_INTERFACE_VALIDATION` | `0082` | `RESULT.TAS_PARAM_ALLOW_ZERO_ONE` | `GBT.VALID_FAIL` |  |
| 131 | `INTERFACE_VALIDATION_HOMING_ZONE_NOT_CONFIG` | enum |  | `01` | `84` | `LEVEL.ERROR` | `MODULE.MODULE_INTERFACE_VALIDATION` | `0083` | `RESULT.TAS_HOMING_ZONE_NOT_CONFIG` | `GBT.VALID_FAIL` |  |
| 132 | `INTERFACE_VALIDATION_PARAM_DESIGNATED_CARRIER` | enum |  | `01` | `85` | `LEVEL.ERROR` | `MODULE.MODULE_INTERFACE_VALIDATION` | `0084` | `RESULT.TAS_PARAM_DESIGNATED_CARRIER` | `GBT.VALID_FAIL` |  |
| 133 | `INTERFACE_VALIDATION_PARAM_STACKING_POSITION_PILE` | enum |  | `01` | `86` | `LEVEL.ERROR` | `MODULE.MODULE_INTERFACE_VALIDATION` | `0085` | `RESULT.TAS_PARAM_STACKING_POSITION_PILE` | `GBT.VALID_FAIL` |  |
| 134 | `INTERFACE_VALIDATION_PARAM_NO_FOUND_VALID_AMR_CATEGORY` | enum |  | `01` | `87` | `LEVEL.ERROR` | `MODULE.MODULE_INTERFACE_VALIDATION` | `0086` | `RESULT.TAS_PARAM_NO_FOUND_VALID_AMR_CATEGORY` | `GBT.VALID_FAIL` |  |
| 135 | `INTERFACE_VALIDATION_PARAM_PRE_TASK_INVALID_AMR_DIR` | enum |  | `01` | `88` | `LEVEL.ERROR` | `MODULE.MODULE_INTERFACE_VALIDATION` | `0087` | `RESULT.TAS_PARAM_PRE_TASK_INVALID_AMR_DIR` | `GBT.VALID_FAIL` |  |
| 136 | `INTERFACE_VALIDATION_PARAM_DETECT_TASK_BOX_INFO_CODE_NOT_OPEN` | enum |  | `01` | `89` | `LEVEL.ERROR` | `MODULE.MODULE_INTERFACE_VALIDATION` | `0088` | `RESULT.TAS_PARAM_DETECT_TASK_BOX_INFO_CODE_NOT_OPEN` | `GBT.VALID_FAIL` |  |
| 137 | `INTERFACE_VALIDATION_PARAM_CTU_TASK_COO_Z_GREATER_THEN_0` | enum |  | `01` | `90` | `LEVEL.ERROR` | `MODULE.MODULE_INTERFACE_VALIDATION` | `0089` | `RESULT.TAS_PARAM_CTU_TASK_COO_Z_GREATER_THEN_0` | `GBT.VALID_FAIL` |  |
| 138 | `INTERFACE_VALIDATION_NOTIFY_WMS_CLEAR_CARRIER_FAIL` | enum |  | `01` | `91` | `LEVEL.ERROR` | `MODULE.MODULE_INTERFACE_VALIDATION` | `008a` | `RESULT.NOTIFY_WMS_CLEAR_CARRIER_FAIL` | `GBT.VALID_FAIL` |  |
| 139 | `INTERFACE_VALIDATION_SERVER_PARAM_NOT_EXISTED` | enum |  | `01` | `92` | `LEVEL.ERROR` | `MODULE.MODULE_INTERFACE_VALIDATION` | `008b` | `RESULT.SERVER_PARAM_NOT_EXISTED` | `GBT.VALID_FAIL` |  |
| 140 | `INTERFACE_VALIDATION_LONG_VALUE_ERROR` | enum |  | `01` | `93` | `LEVEL.ERROR` | `MODULE.MODULE_INTERFACE_VALIDATION` | `008c` | `RESULT.LONG_VALUE_ERROR` | `GBT.VALID_FAIL` |  |
| 141 | `INTERFACE_VALIDATION_PARAM_OUT_CAPACITY_MORE_THAN_MAX_CAPACITY` | enum |  | `01` | `90` | `LEVEL.ERROR` | `MODULE.MODULE_INTERFACE_VALIDATION` | `008d` | `RESULT.TAS_PARAM_OUT_CAPACITY_MORE_THAN_MAX_CAPACITY` | `GBT.VALID_FAIL` |  |
| 142 | `INTERFACE_VALIDATION_WITHOUT_RCS_FOR_MAP_ORG` | enum |  | `01` | `97` | `LEVEL.ERROR` | `MODULE.MODULE_INTERFACE_VALIDATION` | `008e` | `RESULT.WITHOUT_RCS_FOR_MAP_ORG` | `GBT.VALID_FAIL` |  |
| 143 | `INTERFACE_VALIDATION_PARAM_EQPT_NOT_FOUND` | enum |  | `01` | `98` | `LEVEL.ERROR` | `MODULE.MODULE_INTERFACE_VALIDATION` | `008f` | `RESULT.TAS_PARAM_EQPT_NOT_FOUND` | `GBT.VALID_FAIL` |  |
| 144 | `INTERFACE_VALIDATION_PARAM_EQPT_CHECK_INVALID` | enum |  | `01` | `98` | `LEVEL.ERROR` | `MODULE.MODULE_INTERFACE_VALIDATION` | `0090` | `RESULT.TAS_PARAM_EQPT_CHECK_INVALID` | `GBT.VALID_FAIL` |  |
| 145 | `INTERFACE_VALIDATION_PARAM_CARRIER_NOT_EXISTED_NO_TASK` | enum |  | `01` | `99` | `LEVEL.ERROR` | `MODULE.MODULE_INTERFACE_VALIDATION` | `0091` | `RESULT.TAS_PARAM_CARRIER_NOT_EXISTED_NO_TASK` | `GBT.VALID_FAIL` |  |
| 146 | `INTERFACE_VALIDATION_CANCEL_TASK_RESOURCE_DEADLOCK` | enum |  | `01` | `99` | `LEVEL.ERROR` | `MODULE.MODULE_INTERFACE_VALIDATION` | `0092` | `RESULT.CANCEL_TASK_RESOURCE_DEADLOCK` | `GBT.VALID_FAIL` |  |
| 147 | `INTERFACE_VALIDATION_BETWEEN_TASKS_RESOURCE_DEADLOCK` | enum |  | `01` | `99` | `LEVEL.ERROR` | `MODULE.MODULE_INTERFACE_VALIDATION` | `0093` | `RESULT.BETWEEN_TASKS_RESOURCE_DEADLOCK` | `GBT.VALID_FAIL` |  |
| 148 | `INTERFACE_VALIDATION_RESOURCE_DEADLOCK` | enum |  | `01` | `99` | `LEVEL.ERROR` | `MODULE.MODULE_INTERFACE_VALIDATION` | `0094` | `RESULT.RESOURCE_DEADLOCK` | `GBT.VALID_FAIL` |  |
| 149 | `INTERFACE_VALIDATION_NOT_DEFINE_IMPLEMENT_SCRIPT` | enum |  | `01` | `97` | `LEVEL.ERROR` | `MODULE.MODULE_INTERFACE_VALIDATION` | `0095` | `RESULT.NOT_DEFINE_IMPLEMENT_SCRIPT` | `GBT.VALID_FAIL` |  |
| 150 | `INTERFACE_VALIDATION_SCRIPT_IMPLEMENT_IS_NULL` | enum |  | `01` | `97` | `LEVEL.ERROR` | `MODULE.MODULE_INTERFACE_VALIDATION` | `0096` | `RESULT.SCRIPT_IMPLEMENT_IS_NULL` | `GBT.VALID_FAIL` |  |
| 151 | `INTERFACE_VALIDATION_MATLABEL_NOT_SAME` | enum |  | `01` | `97` | `LEVEL.ERROR` | `MODULE.MODULE_INTERFACE_VALIDATION` | `0097` | `RESULT.MATLABEL_NOT_SAME` | `GBT.VALID_FAIL` |  |
| 152 | `INTERFACE_VALIDATION_CARRIER_HAS_TASK` | enum |  | `01` | `97` | `LEVEL.ERROR` | `MODULE.MODULE_INTERFACE_VALIDATION` | `0098` | `RESULT.TAS_CARRIER_HAS_TASK` | `GBT.VALID_FAIL` |  |
| 153 | `INTERFACE_VALIDATION_MISS_AMR_CODE` | enum |  | `01` | `97` | `LEVEL.ERROR` | `MODULE.MODULE_INTERFACE_VALIDATION` | `0099` | `RESULT.TAS_MISS_AMR_CODE` | `GBT.VALID_FAIL` |  |
| 154 | `INTERFACE_VALIDATION_CANCEL_TASK_FAIL_CHECK_MSG_RCV` | enum |  | `01` | `97` | `LEVEL.ERROR` | `MODULE.MODULE_INTERFACE_VALIDATION` | `009a` | `RESULT.TAS_CANCEL_TASK_FAIL_CHECK_MSG_RCV` | `GBT.VALID_FAIL` |  |
| 155 | `INTERFACE_VALIDATION_EXPECT_AND_START_LAYER_DIFF` | enum |  | `01` | `98` | `LEVEL.ERROR` | `MODULE.MODULE_INTERFACE_VALIDATION` | `009b` | `RESULT.TAS_EXPECT_AND_START_LAYER_DIFF` | `GBT.VALID_FAIL` |  |
| 156 | `INTERFACE_VALIDATION_PARAM_BIND_BATCH_TOO_MUCH` | enum |  | `01` | `98` | `LEVEL.ERROR` | `MODULE.MODULE_INTERFACE_VALIDATION` | `009c` | `RESULT.TAS_PARAM_BIND_BATCH_TOO_MUCH` | `GBT.VALID_FAIL` |  |
| 157 | `INTERFACE_VALIDATION_PARAM_BIND_BATCH_SITE_BIN_NOT_EXIST` | enum |  | `01` | `98` | `LEVEL.ERROR` | `MODULE.MODULE_INTERFACE_VALIDATION` | `009d` | `RESULT.TAS_PARAM_BIND_BATCH_SITE_BIN_NOT_EXIST` | `GBT.VALID_FAIL` |  |
| 158 | `INTERFACE_VALIDATION_PARAM_BIND_BATCH_NOT_SAME_MAP` | enum |  | `01` | `98` | `LEVEL.ERROR` | `MODULE.MODULE_INTERFACE_VALIDATION` | `009e` | `RESULT.TAS_PARAM_BIND_BATCH_NOT_SAME_MAP` | `GBT.VALID_FAIL` |  |
| 159 | `INTERFACE_VALIDATION_PARAM_CARRIER_TYPE_AND_INTERFACE_AMR_TYPE_INTERSECTION_EMPTY` | enum |  | `01` | `98` | `LEVEL.ERROR` | `MODULE.MODULE_INTERFACE_VALIDATION` | `009f` | `RESULT.TAS_PARAM_CARRIER_TYPE_AND_INTERFACE_AMR_TYPE_INTERSECTION_EMPTY` | `GBT.VALID_FAIL` |  |
| 160 | `INTERFACE_VALIDATION_PARAM_CARRIER_TYPE_AND_SITE_AMR_TYPE_INTERSECTION_EMPTY` | enum |  | `01` | `98` | `LEVEL.ERROR` | `MODULE.MODULE_INTERFACE_VALIDATION` | `00a0` | `RESULT.TAS_PARAM_CARRIER_TYPE_AND_SITE_AMR_TYPE_INTERSECTION_EMPTY` | `GBT.VALID_FAIL` |  |
| 161 | `INTERFACE_VALIDATION_PARAM_INTERFACE_OR_SITE_AMR_TYPE_INTERSECTION_EMPTY` | enum |  | `01` | `98` | `LEVEL.ERROR` | `MODULE.MODULE_INTERFACE_VALIDATION` | `00a1` | `RESULT.TAS_PARAM_INTERFACE_OR_SITE_AMR_TYPE_INTERSECTION_EMPTY` | `GBT.VALID_FAIL` |  |
| 162 | `INTERFACE_VALIDATION_PARAM_CARRIER_TYPE_HEIGHT_EMPTY` | enum |  | `01` | `98` | `LEVEL.ERROR` | `MODULE.MODULE_INTERFACE_VALIDATION` | `00a2` | `RESULT.TAS_PARAM_CARRIER_TYPE_HEIGHT_EMPTY` | `GBT.VALID_FAIL` |  |
| 163 | `INTERFACE_VALIDATION_PARAM_CARRIER_TYPE_AND_AMR_TYPE_EMPTY` | enum |  | `01` | `98` | `LEVEL.ERROR` | `MODULE.MODULE_INTERFACE_VALIDATION` | `00a3` | `RESULT.TAS_PARAM_CARRIER_TYPE_AND_AMR_TYPE_EMPTY` | `GBT.VALID_FAIL` |  |
| 164 | `INTERFACE_VALIDATION_PARAM_EQP_NOT_USE_TO_FIND_SITE` | enum |  | `01` | `98` | `LEVEL.ERROR` | `MODULE.MODULE_INTERFACE_VALIDATION` | `00a4` | `RESULT.TAS_PARAM_EQP_NOT_USE_TO_FIND_SITE` | `GBT.VALID_FAIL` |  |
| 165 | `INTERFACE_VALIDATION_CARRIER_TYPE_ERROR` | enum |  | `01` | `98` | `LEVEL.ERROR` | `MODULE.MODULE_INTERFACE_VALIDATION` | `00a5` | `RESULT.TAS_CARRIER_TYPE_ERROR` | `GBT.VALID_FAIL` |  |
| 166 | `INTERFACE_VALIDATION_TEMPORARY_CARRIER_TYPE_DIF` | enum |  | `01` | `98` | `LEVEL.ERROR` | `MODULE.MODULE_INTERFACE_VALIDATION` | `00a6` | `RESULT.TAS_TEMPORARY_CARRIER_TYPE_DIF` | `GBT.VALID_FAIL` |  |
| 167 | `INTERFACE_VALIDATION_RCS_RETURN_ERROR` | enum |  | `01` | `99` | `LEVEL.ERROR` | `MODULE.MODULE_INTERFACE_VALIDATION` | `00a7` | `RESULT.RCS_RETURN_ERROR` | `GBT.VALID_FAIL` |  |
| 168 | `INTERFACE_VALIDATION_RCS_RETURN_RESULT_NULL` | enum |  | `01` | `99` | `LEVEL.ERROR` | `MODULE.MODULE_INTERFACE_VALIDATION` | `00a8` | `RESULT.RCS_RETURN_RESULT_NULL` | `GBT.VALID_FAIL` |  |
| 169 | `INTERFACE_VALIDATION_PARAM_TWO_MAP_CODE_SAME` | enum |  | `01` | `91` | `LEVEL.ERROR` | `MODULE.MODULE_INTERFACE_VALIDATION` | `00a9` | `RESULT.TAS_PARAM_TWO_MAP_CODE_SAME` | `GBT.VALID_FAIL` |  |
| 170 | `INTERFACE_VALIDATION_PARAM_AMR_NOT_ENOUGH` | enum |  | `01` | `92` | `LEVEL.ERROR` | `MODULE.MODULE_INTERFACE_VALIDATION` | `00aa` | `RESULT.TAS_PARAM_AMR_NOT_ENOUGH` | `GBT.VALID_FAIL` |  |
| 171 | `INTERFACE_VALIDATION_PARAM_NO_LIFT_IN_MAP` | enum |  | `01` | `93` | `LEVEL.ERROR` | `MODULE.MODULE_INTERFACE_VALIDATION` | `00ab` | `RESULT.TAS_PARAM_NO_LIFT_IN_MAP` | `GBT.VALID_FAIL` |  |
| 172 | `INTERFACE_VALIDATION_PARAM_SITE_NOT_LIFT_CROSS` | enum |  | `01` | `94` | `LEVEL.ERROR` | `MODULE.MODULE_INTERFACE_VALIDATION` | `00ac` | `RESULT.TAS_PARAM_SITE_NOT_LIFT_CROSS` | `GBT.VALID_FAIL` |  |
| 173 | `INTERFACE_VALIDATION_PARAM_LIFT_CROSS_NOT_CONFIG_LIFT` | enum |  | `01` | `95` | `LEVEL.ERROR` | `MODULE.MODULE_INTERFACE_VALIDATION` | `00ad` | `RESULT.TAS_PARAM_LIFT_CROSS_NOT_CONFIG_LIFT` | `GBT.VALID_FAIL` |  |
| 174 | `INTERFACE_VALIDATION_DETECT_REPORT_ERROR` | enum |  | `01` | `95` | `LEVEL.ERROR` | `MODULE.MODULE_INTERFACE_VALIDATION` | `00ae` | `RESULT.TAS_DETECT_REPORT_ERROR` | `GBT.VALID_FAIL` |  |
| 175 | `INTERFACE_VALIDATION_DETECT_HEIGHT_MORE_THAN_HEIGHT_LIMIT` | enum |  | `01` | `96` | `LEVEL.ERROR` | `MODULE.MODULE_INTERFACE_VALIDATION` | `00af` | `RESULT.TAS_DETECT_HEIGHT_MORE_THAN_HEIGHT_LIMIT` | `GBT.VALID_FAIL` |  |
| 176 | `INTERFACE_VALIDATION_DETECT_LAYER_LESS_THAN_TASK_NEED` | enum |  | `01` | `96` | `LEVEL.ERROR` | `MODULE.MODULE_INTERFACE_VALIDATION` | `00b0` | `RESULT.TAS_DETECT_LAYER_LESS_THAN_TASK_NEED` | `GBT.VALID_FAIL` |  |
| 177 | `INTERFACE_VALIDATION_DETECT_LAYER_LESS_THAN_EXIST` | enum |  | `01` | `96` | `LEVEL.ERROR` | `MODULE.MODULE_INTERFACE_VALIDATION` | `00b1` | `RESULT.TAS_DETECT_LAYER_LESS_THAN_EXIST` | `GBT.VALID_FAIL` |  |
| 178 | `INTERFACE_VALIDATION_DETECT_NUMBER_MORE_THAN_MAX_CAPACITY` | enum |  | `01` | `96` | `LEVEL.ERROR` | `MODULE.MODULE_INTERFACE_VALIDATION` | `00b2` | `RESULT.TAS_DETECT_NUMBER_MORE_THAN_MAX_CAPACITY` | `GBT.VALID_FAIL` |  |
| 179 | `INTERFACE_VALIDATION_CARRIER_NOT_FIND_SLOT_LAYER` | enum |  | `01` | `96` | `LEVEL.ERROR` | `MODULE.MODULE_INTERFACE_VALIDATION` | `00b3` | `RESULT.TAS_CARRIER_NOT_FIND_SLOT_LAYER` | `GBT.VALID_FAIL` |  |
| 180 | `INTERFACE_VALIDATION_CAN_NOT_PARSE_CARRIER_TYPE_CHECK_INIT` | enum |  | `01` | `97` | `LEVEL.ERROR` | `MODULE.MODULE_INTERFACE_VALIDATION` | `00b4` | `RESULT.TAS_CAN_NOT_PARSE_CARRIER_TYPE_CHECK_INIT` | `GBT.VALID_FAIL` |  |
| 181 | `INTERFACE_VALIDATION_SEQ_TASK_END_BIN` | enum |  | `01` | `97` | `LEVEL.ERROR` | `MODULE.MODULE_INTERFACE_VALIDATION` | `00b5` | `RESULT.TAS_SEQ_TASK_END_BIN` | `GBT.VALID_FAIL` |  |
| 182 | `INTERFACE_VALIDATION_PARAM_GROUP_CODE_NOT_SAME` | enum |  | `01` | `98` | `LEVEL.ERROR` | `MODULE.MODULE_INTERFACE_VALIDATION` | `00b6` | `RESULT.TAS_PARAM_GROUP_CODE_NOT_SAME` | `GBT.VALID_FAIL` |  |
| 183 | `INTERFACE_VALIDATION_START_LAYER_IN_USE` | enum |  | `01` | `98` | `LEVEL.ERROR` | `MODULE.MODULE_INTERFACE_VALIDATION` | `00b7` | `RESULT.TAS_START_LAYER_IN_USE` | `GBT.VALID_FAIL` |  |
| 184 | `INTERFACE_VALIDATION_MAP_CODE_AND_ROBOT_TASK_CODE_IS_EMPTY` | enum |  | `01` | `98` | `LEVEL.ERROR` | `MODULE.MODULE_INTERFACE_VALIDATION` | `00b8` | `RESULT.TAS_MAP_CODE_AND_ROBOT_TASK_CODE_IS_EMPTY` | `GBT.VALID_FAIL` |  |
| 185 | `INTERFACE_VALIDATION_SLOT_EXIST_CARRIER_AND_AUTO_UNBIND` | enum |  | `01` | `99` | `LEVEL.ERROR` | `MODULE.MODULE_INTERFACE_VALIDATION` | `00b9` | `RESULT.TAS_SLOT_EXIST_CARRIER_AND_AUTO_UNBIND` | `GBT.VALID_FAIL` |  |
| 186 | `INTERFACE_VALIDATION_TASK_CHAIN_CANCEL_FAIL` | enum |  | `01` | `100` | `LEVEL.ERROR` | `MODULE.MODULE_INTERFACE_VALIDATION` | `00ba` | `TaskChainController.TASK_CHAIN_CANCEL_FAIL` | `GBT.VALID_FAIL` |  |
| 187 | `INTERFACE_VALIDATION_SEND_CLIENT_EVENT_TYPE_IS_NULL` | enum |  | `01` | `100` | `LEVEL.ERROR` | `MODULE.MODULE_INTERFACE_VALIDATION` | `00bb` | `TaskChainController.SEND_CLIENT_EVENT_TYPE_IS_NULL` | `GBT.VALID_FAIL` |  |
| 188 | `INTERFACE_VALIDATION_AMR_CODE_OR_POSITION_NOT_EXIST` | enum |  | `01` | `101` | `LEVEL.ERROR` | `MODULE.MODULE_INTERFACE_VALIDATION` | `00bc` | `RESULT.TAS_AMR_CODE_OR_POSITION_NOT_EXIST` | `GBT.VALID_FAIL` |  |
| 189 | `INTERFACE_VALIDATION_PARAM_BIN_TYPE_NOT_RELATE_CARRIER_TYPE` | enum |  | `01` | `103` | `LEVEL.ERROR` | `MODULE.MODULE_INTERFACE_VALIDATION` | `00bd` | `RESULT.TAS_PARAM_BIN_TYPE_NOT_RELATE_CARRIER_TYPE` | `GBT.VALID_FAIL` |  |
| 190 | `INTERFACE_VALIDATION_PARAM_SITE_NOT_RELATE_CARRIER_TYPE` | enum |  | `01` | `104` | `LEVEL.ERROR` | `MODULE.MODULE_INTERFACE_VALIDATION` | `00be` | `RESULT.TAS_PARAM_SITE_NOT_RELATE_CARRIER_TYPE` | `GBT.VALID_FAIL` |  |
| 191 | `INTERFACE_VALIDATION_PARAM_CTU_TASK_CARRIER_NOT_ON_AMR_POS` | enum |  | `01` | `102` | `LEVEL.ERROR` | `MODULE.MODULE_INTERFACE_VALIDATION` | `00bf` | `RESULT.TAS_PARAM_CTU_TASK_CARRIER_NOT_ON_AMR_POS` | `GBT.VALID_FAIL` |  |
| 192 | `INTERFACE_VALIDATION_RESOURCE_TYPE_NOT_SUPPORTED_DRAIN_WATER_TASK` | enum |  | `01` | `103` | `LEVEL.ERROR` | `MODULE.MODULE_INTERFACE_VALIDATION` | `00c0` | `RESULT.TAS_RESOURCE_TYPE_NOT_SUPPORTED_DRAIN_WATER_TASK` | `GBT.VALID_FAIL` |  |
| 193 | `INTERFACE_VALIDATION_TASK_DEADLINE_CANNOT_LESS_THAN_CURRENT_TIME` | enum |  | `01` | `104` | `LEVEL.ERROR` | `MODULE.MODULE_INTERFACE_VALIDATION` | `00c1` | `RESULT.TAS_TASK_DEADLINE_CANNOT_LESS_THAN_CURRENT_TIME` | `GBT.VALID_FAIL` |  |
| 194 | `INTERFACE_VALIDATION_AMR_SPEED_NOT_NULL` | enum |  | `01` | `125` | `LEVEL.ERROR` | `MODULE.MODULE_INTERFACE_VALIDATION` | `00c2` | `RESULT.TAS_AMR_SPEED_NOT_NULL` | `GBT.VALID_FAIL` |  |
| 195 | `INTERFACE_VALIDATION_AMR_SPEED_MATCH_1_5000` | enum |  | `01` | `126` | `LEVEL.ERROR` | `MODULE.MODULE_INTERFACE_VALIDATION` | `00c3` | `RESULT.TAS_AMR_SPEED_MATCH_1_5000` | `GBT.VALID_FAIL` |  |
| 196 | `INTERFACE_VALIDATION_FULL_LIMIT_ONLY_HAS_ONE_CODES` | enum |  | `01` | `127` | `LEVEL.ERROR` | `MODULE.MODULE_INTERFACE_VALIDATION` | `00c4` | `RESULT.TAS_FULL_LIMIT_ONLY_HAS_ONE_CODES` | `GBT.VALID_FAIL` |  |
| 197 | `INTERFACE_VALIDATION_AMR_NOT_MATCH_MAP` | enum |  | `01` | `128` | `LEVEL.ERROR` | `MODULE.MODULE_INTERFACE_VALIDATION` | `00c5` | `RESULT.TAS_AMR_NOT_MATCH_MAP` | `GBT.VALID_FAIL` |  |
| 198 | `INTERFACE_VALIDATION_AMR_SPEED_DUPLICATE_SET_PROHIBIT` | enum |  | `01` | `129` | `LEVEL.ERROR` | `MODULE.MODULE_INTERFACE_VALIDATION` | `00c6` | `RESULT.TAS_AMR_SPEED_DUPLICATE_SET_PROHIBIT` | `GBT.VALID_FAIL` |  |
| 199 | `INTERFACE_VALIDATION_PILE_SLOT_NOT_SUPPORT_BIND` | enum |  | `01` | `105` | `LEVEL.ERROR` | `MODULE.MODULE_INTERFACE_VALIDATION` | `00c7` | `RESULT.TAS_PILE_SLOT_NOT_SUPPORT_BIND` | `GBT.VALID_FAIL` |  |
| 200 | `INTERFACE_VALIDATION_UNION_BIND_ONLY_SUPPORT_POD` | enum |  | `01` | `106` | `LEVEL.ERROR` | `MODULE.MODULE_INTERFACE_VALIDATION` | `00c8` | `RESULT.TAS_UNION_BIND_ONLY_SUPPORT_POD` | `GBT.VALID_FAIL` |  |
| 201 | `INTERFACE_VALIDATION_SLOT_CODE_IS_EMPTY` | enum |  | `01` | `107` | `LEVEL.ERROR` | `MODULE.MODULE_INTERFACE_VALIDATION` | `00c9` | `RESULT.TAS_SLOT_CODE_IS_EMPTY` | `GBT.VALID_FAIL` |  |
| 202 | `INTERFACE_VALIDATION_NO_FIND_SITE_RELATION` | enum |  | `01` | `108` | `LEVEL.ERROR` | `MODULE.MODULE_INTERFACE_VALIDATION` | `00ca` | `RESULT.TAS_NO_FIND_SITE_RELATION` | `GBT.VALID_FAIL` |  |
| 203 | `INTERFACE_VALIDATION_SITE_RELATION_IS_ERROR` | enum |  | `01` | `109` | `LEVEL.ERROR` | `MODULE.MODULE_INTERFACE_VALIDATION` | `00cb` | `RESULT.TAS_SITE_RELATION_IS_ERROR` | `GBT.VALID_FAIL` |  |
| 204 | `INTERFACE_VALIDATION_SITE_STATUS_INFO_NOT_INIT` | enum |  | `01` | `110` | `LEVEL.ERROR` | `MODULE.MODULE_INTERFACE_VALIDATION` | `00cc` | `ERRORCODE.SITE_STATUS_INFO_NOT_INIT` | `GBT.VALID_FAIL` |  |
| 205 | `INTERFACE_VALIDATION_SITE_RELATION_NO_BIND_CARRIER` | enum |  | `01` | `111` | `LEVEL.ERROR` | `MODULE.MODULE_INTERFACE_VALIDATION` | `00cd` | `RESULT.TAS_SITE_RELATION_NO_BIND_CARRIER` | `GBT.VALID_FAIL` |  |
| 206 | `INTERFACE_VALIDATION_SITE_RELATION_CARRIER_CATEGORY_NOT_SAME` | enum |  | `01` | `112` | `LEVEL.ERROR` | `MODULE.MODULE_INTERFACE_VALIDATION` | `00ce` | `RESULT.TAS_SITE_RELATION_CARRIER_CATEGORY_NOT_SAME` | `GBT.VALID_FAIL` |  |
| 207 | `INTERFACE_VALIDATION_SITE_RELATION_CARRIER_TYPE_NOT_SAME` | enum |  | `01` | `113` | `LEVEL.ERROR` | `MODULE.MODULE_INTERFACE_VALIDATION` | `00cf` | `RESULT.TAS_SITE_RELATION_CARRIER_TYPE_NOT_SAME` | `GBT.VALID_FAIL` |  |
| 208 | `INTERFACE_VALIDATION_SITE_RELATION_CARRIER_DIR_NOT_SAME` | enum |  | `01` | `114` | `LEVEL.ERROR` | `MODULE.MODULE_INTERFACE_VALIDATION` | `00d0` | `RESULT.TAS_SITE_RELATION_CARRIER_DIR_NOT_SAME` | `GBT.VALID_FAIL` |  |
| 209 | `INTERFACE_VALIDATION_SITE_HAS_BIND_CARRIER` | enum |  | `01` | `115` | `LEVEL.ERROR` | `MODULE.MODULE_INTERFACE_VALIDATION` | `00d1` | `RESULT.TAS_SITE_HAS_BIND_CARRIER` | `GBT.VALID_FAIL` |  |
| 210 | `INTERFACE_VALIDATION_NOT_SAME_SITE_RELATION` | enum |  | `01` | `116` | `LEVEL.ERROR` | `MODULE.MODULE_INTERFACE_VALIDATION` | `00d2` | `RESULT.TAS_NOT_SAME_SITE_RELATION` | `GBT.VALID_FAIL` |  |
| 211 | `INTERFACE_VALIDATION_SITE_RELATION_NOT_BIND_CARRIER` | enum |  | `01` | `117` | `LEVEL.ERROR` | `MODULE.MODULE_INTERFACE_VALIDATION` | `00d3` | `RESULT.TAS_SITE_RELATION_NOT_BIND_CARRIER` | `GBT.VALID_FAIL` |  |
| 212 | `INTERFACE_VALIDATION_SITE_RELATION_NOT_UNION_BIND_CARRIER` | enum |  | `01` | `118` | `LEVEL.ERROR` | `MODULE.MODULE_INTERFACE_VALIDATION` | `00d4` | `RESULT.TAS_SITE_RELATION_NOT_UNION_BIND_CARRIER` | `GBT.VALID_FAIL` |  |
| 213 | `INTERFACE_VALIDATION_SITE_RELATION_HAS_BIND_CARRIER` | enum |  | `01` | `119` | `LEVEL.ERROR` | `MODULE.MODULE_INTERFACE_VALIDATION` | `00d5` | `RESULT.TAS_SITE_RELATION_HAS_BIND_CARRIER` | `GBT.VALID_FAIL` |  |
| 214 | `INTERFACE_VALIDATION_SITE_RELATION_HAS_UNION_BIND_CARRIER` | enum |  | `01` | `120` | `LEVEL.ERROR` | `MODULE.MODULE_INTERFACE_VALIDATION` | `00d6` | `RESULT.TAS_SITE_RELATION_HAS_UNION_BIND_CARRIER` | `GBT.VALID_FAIL` |  |
| 215 | `INTERFACE_VALIDATION_SITE_HAS_UNION_BIND_CARRIER` | enum |  | `01` | `121` | `LEVEL.ERROR` | `MODULE.MODULE_INTERFACE_VALIDATION` | `00d7` | `RESULT.TAS_SITE_HAS_UNION_BIND_CARRIER` | `GBT.VALID_FAIL` |  |
| 216 | `INTERFACE_VALIDATION_UNION_BIND_ONLY_SUPPORT_SITE` | enum |  | `01` | `122` | `LEVEL.ERROR` | `MODULE.MODULE_INTERFACE_VALIDATION` | `00d8` | `RESULT.TAS_UNION_BIND_ONLY_SUPPORT_SITE` | `GBT.VALID_FAIL` |  |
| 217 | `INTERFACE_VALIDATION_SITE_CENTER_TO_EDGE_DISTANCE_IS_NULL` | enum |  | `01` | `123` | `LEVEL.ERROR` | `MODULE.MODULE_INTERFACE_VALIDATION` | `00d9` | `RESULT.TAS_SITE_CENTER_TO_EDGE_DISTANCE_IS_NULL` | `GBT.VALID_FAIL` |  |
| 218 | `INTERFACE_VALIDATION_CARRIER_IN_SITE_DIRECTION_IS_NULL` | enum |  | `01` | `124` | `LEVEL.ERROR` | `MODULE.MODULE_INTERFACE_VALIDATION` | `00da` | `RESULT.TAS_CARRIER_IN_SITE_DIRECTION_IS_NULL` | `GBT.VALID_FAIL` |  |
| 219 | `INTERFACE_VALIDATION_TEMPORARY_CARRIER_CODE_PATTERN_MISMATCH` | enum |  | `01` | `125` | `LEVEL.ERROR` | `MODULE.MODULE_INTERFACE_VALIDATION` | `00db` | `RESULT.TAS_TEMPORARY_CARRIER_CODE_PATTERN_MISMATCH` | `GBT.VALID_FAIL` |  |
| 220 | `INTERFACE_VALIDATION_STACK_PRE_SITE_HAS_CARRIER_WITH_NO_TASK` | enum |  | `01` | `126` | `LEVEL.ERROR` | `MODULE.MODULE_INTERFACE_VALIDATION` | `00dc` | `RESULT.TAS_STACK_PRE_SITE_HAS_CARRIER_WITH_NO_TASK` | `GBT.VALID_FAIL` |  |
| 221 | `INTERFACE_VALIDATION_STACK_PRE_SITE_HAS_CARRIER_WITH_NO_SUBTASK` | enum |  | `01` | `127` | `LEVEL.ERROR` | `MODULE.MODULE_INTERFACE_VALIDATION` | `00dd` | `RESULT.TAS_STACK_PRE_SITE_HAS_CARRIER_WITH_NO_SUBTASK` | `GBT.VALID_FAIL` |  |
| 222 | `INTERFACE_VALIDATION_STACK_PRE_SITE_HAS_CARRIER_SUBTASK_IS_NOT_EXECUTING` | enum |  | `01` | `128` | `LEVEL.ERROR` | `MODULE.MODULE_INTERFACE_VALIDATION` | `00de` | `RESULT.TAS_STACK_PRE_SITE_HAS_CARRIER_SUBTASK_IS_NOT_EXECUTING` | `GBT.VALID_FAIL` |  |
| 223 | `INTERFACE_VALIDATION_PARAM_SOFT_CANCEL_RETURN_TASK_TYPE_EMPTY` | enum |  | `01` | `130` | `LEVEL.ERROR` | `MODULE.MODULE_INTERFACE_VALIDATION` | `00df` | `RESULT.TAS_PARAM_SOFT_CANCEL_RETURN_TASK_TYPE_EMPTY` | `GBT.SOFT_CANCEL_RETURN_TASK_TYPE_EMPTY` |  |
| 224 | `INTERFACE_VALIDATION_ENABLE_ZONE_AREA_CATEGORY_ERROR` | enum |  | `01` | `131` | `LEVEL.ERROR` | `MODULE.MODULE_INTERFACE_VALIDATION` | `00e0` | `RESULT.TAS_ENABLE_ZONE_AREA_CATEGORY_ERROR` | `GBT.VALID_FAIL` |  |
| 225 | `INTERFACE_VALIDATION_ROBOTTASKCODE_CARRIERCODE_ROBOTCODE_CANNOT_ALL_BE_EMPTY` | enum |  | `01` | `100` | `LEVEL.ERROR` | `MODULE.MODULE_INTERFACE_VALIDATION` | `00e0` | `ERRORCODE.ROBOTTASKCODE_CARRIERCODE_ROBOTCODE_CANNOT_ALL_BE_EMPTY` | `GBT.VALID_FAIL` |  |
| 226 | `INTERFACE_VALIDATION_BATCH_CANCELLATION_ONLY_SUPPORTS_DROP_TYPE` | enum |  | `01` | `100` | `LEVEL.ERROR` | `MODULE.MODULE_INTERFACE_VALIDATION` | `00e1` | `ERRORCODE.BATCH_CANCELLATION_ONLY_SUPPORTS_DROP_TYPE` | `GBT.VALID_FAIL` |  |
| 227 | `INTERFACE_VALIDATION_RCS_AMR_CODE_NOT_EXIST` | enum |  | `01` | `100` | `LEVEL.ERROR` | `MODULE.MODULE_INTERFACE_VALIDATION` | `00e2` | `RESULT.RCS_AMR_CODE_NOT_EXIST` | `GBT.VALID_FAIL` |  |
| 228 | `INTERFACE_VALIDATION_CTU_BATCH_CANCELLATION_REQUIRED_CARRIER_CONFIRMATION` | enum |  | `01` | `100` | `LEVEL.ERROR` | `MODULE.MODULE_INTERFACE_VALIDATION` | `00e3` | `ERRORCODE.CTU_BATCH_CANCELLATION_REQUIRED_CARRIER_CONFIRMATION` | `GBT.VALID_FAIL` |  |
| 229 | `INTERFACE_VALIDATION_NO_TASK_FOUND_TO_CANCEL` | enum |  | `01` | `100` | `LEVEL.ERROR` | `MODULE.MODULE_INTERFACE_VALIDATION` | `00e4` | `ERRORCODE.NO_TASK_FOUND_TO_CANCEL` | `GBT.VALID_FAIL` |  |
| 230 | `INTERFACE_VALIDATION_TASK_CANCELLATION_FAILED_EXIST_DIFFERENT_CARRIER` | enum |  | `01` | `100` | `LEVEL.ERROR` | `MODULE.MODULE_INTERFACE_VALIDATION` | `00e5` | `ERRORCODE.TASK_CANCELLATION_FAILED_EXIST_DIFFERENT_CARRIER` | `GBT.VALID_FAIL` |  |
| 231 | `INTERFACE_VALIDATION_TASK_CANCELLATION_FAILED_EXIST_DIFFERENT_AMR` | enum |  | `01` | `100` | `LEVEL.ERROR` | `MODULE.MODULE_INTERFACE_VALIDATION` | `00e6` | `ERRORCODE.TASK_CANCELLATION_FAILED_EXIST_DIFFERENT_AMR` | `GBT.VALID_FAIL` |  |
| 232 | `INTERFACE_VALIDATION_TASK_CHAIN_CANCEL_SUCCESS` | enum |  | `01` | `100` | `LEVEL.ERROR` | `MODULE.MODULE_INTERFACE_VALIDATION` | `00e7` | `TaskChainController.TASK_CHAIN_CANCEL_SUCCESS` | `GBT.VALID_FAIL` |  |
| 233 | `INTERFACE_VALIDATION_MAT_NOT_BIND_CARRIER` | enum |  | `01` | `01` | `LEVEL.ERROR` | `MODULE.MODULE_INTERFACE_VALIDATION` | `00e8` | `RESULT.MAT_NOT_BIND_CARRIER` | `GBT.VALID_FAIL` |  |
| 234 | `TAS_HOR_BIN_BIND_OUT` | enum |  | `01` | `01` | `LEVEL.ERROR` | `MODULE.MODULE_INTERFACE_VALIDATION` | `00ea` | `RESULT.TAS_HOR_BIN_BIND_OUT` | `GBT.TASK_NOT_FOUND` |  |
| 235 | `INTERFACE_VALIDATION_TAS_TASK_NOT_EXISTED` | enum |  | `01` | `132` | `LEVEL.ERROR` | `MODULE.MODULE_INTERFACE_VALIDATION` | `00e9` | `RESULT.TAS_TASK_NOT_EXISTED` | `GBT.TASK_NOT_FOUND` |  |
| 236 | `INTERFACE_VALIDATION_PARAM_TASK_EXISTED` | enum | 参数不存在 | `01` | `133` | `LEVEL.ERROR` | `MODULE.MODULE_INTERFACE_VALIDATION` | `00ea` | `RESULT.TAS_PARAM_EXISTED` | `GBT.SUCCESS` |  |
| 237 | `INTERFACE_VALIDATION_PARAM_EXIST_TASK_NOT_START` | enum |  | `01` | `134` | `LEVEL.ERROR` | `MODULE.MODULE_INTERFACE_VALIDATION` | `00eb` | `RESULT.TAS_PARAM_TASK_NOT_START` | `GBT.SUCCESS` |  |
| 238 | `INTERFACE_VALIDATION_PARAM_EXIST_TASK_FINISHED` | enum |  | `01` | `135` | `LEVEL.ERROR` | `MODULE.MODULE_INTERFACE_VALIDATION` | `00ec` | `RESULT.TAS_PARAM_TASK_FINISHED` | `GBT.SUCCESS` |  |
| 239 | `APPLY_RESOURCE_APPLY_CARRIER_NOT_APPLY` | enum | 未申请到载具 | `01` | `03` | `LEVEL.ERROR` | `MODULE.MODULE_APPLY_RESOURCE` | `0001` | `RESULT.NODE_CARRIER_NOT_APPLIED` | `GBT.VALID_FAIL` |  |
| 240 | `APPLY_RESOURCE_APPLY_CARRIER_FAIL` | enum |  | `GloryErrorCode.FAIL.getCode(` |  |  |  |  |  |  |  |
| 241 | `APPLY_RESOURCE_APPLY_CARRIER_VALID` | enum |  | `GloryErrorCode.SYS_INVALID_PARAM.getCode(` |  |  |  |  |  |  |  |
| 242 | `APPLY_RESOURCE_APPLY_CARRIER_STACKING_POSITION_PILE` | enum | 堆叠位置未开启堆叠标识 | `0x00010186` | `LEVEL.ERROR` | `MODULE.MODULE_APPLY_RESOURCE` | `0004` | `RESULT.TAS_PARAM_STACKING_POSITION_PILE` | `GBT.VALID_FAIL` |  |  |
| 243 | `APPLY_RESOURCE_APPLY_CARRIER_RESOURCE_DEADLOCK` | enum | 资源冲突，请重试 | `0x00010199` | `LEVEL.FATAL` | `MODULE.MODULE_APPLY_RESOURCE` | `0005` | `RESULT.RESOURCE_DEADLOCK` | `GBT.VALID_FAIL` |  |  |
| 244 | `APPLY_RESOURCE_APPLY_CARRIER_DESIGNATED_CARRIER` | enum | 堆叠不能指定载具 | `0x00010185` | `LEVEL.ERROR` | `MODULE.MODULE_APPLY_RESOURCE` | `0006` | `RESULT.TAS_PARAM_DESIGNATED_CARRIER` | `GBT.VALID_FAIL` |  |  |
| 245 | `APPLY_RESOURCE_APPLY_CARRIER_STACK_PRE_SITE_HAS_CARRIER_WITH_NO_TASK` | enum | 载具前面站点:{0}有载具:{1}，请先出库前面的载具 | `0x000101126` | `LEVEL.ERROR` | `MODULE.MODULE_APPLY_RESOURCE` | `0007` | `RESULT.TAS_STACK_PRE_SITE_HAS_CARRIER_WITH_NO_TASK` | `GBT.VALID_FAIL` |  |  |
| 246 | `APPLY_RESOURCE_APPLY_CARRIER_STACK_PRE_SITE_HAS_CARRIER_WITH_NO_SUBTASK` | enum | 载具前面站点的载具:{0}子任务暂未生成，请稍后下发 | `0x000101127` | `LEVEL.ERROR` | `MODULE.MODULE_APPLY_RESOURCE` | `0008` | `RESULT.TAS_STACK_PRE_SITE_HAS_CARRIER_WITH_NO_SUBTASK` | `GBT.VALID_FAIL` |  |  |
| 247 | `APPLY_RESOURCE_APPLY_CARRIER_STACK_PRE_SITE_HAS_CARRIER_SUBTASK_IS_NOT_EXECUTING` | enum | 载具前面站点的载具:{0}子任务:{1}不是正在执行状态，请稍后下发 | `0x000101128` | `LEVEL.ERROR` | `MODULE.MODULE_APPLY_RESOURCE` | `0009` | `RESULT.TAS_STACK_PRE_SITE_HAS_CARRIER_SUBTASK_IS_NOT_EXECUTING` | `GBT.VALID_FAIL` |  |  |
| 248 | `APPLY_RESOURCE_APPLY_CARRIER_NOT_FOUND` | enum | 未找到载具 | `01` | `03` | `LEVEL.ERROR` | `MODULE.MODULE_APPLY_RESOURCE` | `000a` | `RESULT.NODE_CARRIER_NOT_FOUND` | `GBT.VALID_FAIL` |  |
| 249 | `APPLY_RESOURCE_APPLY_CARRIER_STACK_AREA_CAN_NOT_CONFIG_CARRIER_EMPTY` | enum | 区域巷道不配置载具是否为空 | `01` | `03` | `LEVEL.ERROR` | `MODULE.MODULE_APPLY_RESOURCE` | `000b` | `RESULT.NODE_CARRIER_STACK_AREA_CAN_NOT_CONFIG_CARRIER_EMPTY` | `GBT.VALID_FAIL` |  |
| 250 | `APPLY_RESOURCE_APPLY_CARRIER_STACK_CAN_NOT_CONFIG_CARRIER_EMPTY` | enum | 巷道找载具不能配置载具是否为空 | `01` | `03` | `LEVEL.ERROR` | `MODULE.MODULE_APPLY_RESOURCE` | `000c` | `RESULT.NODE_CARRIER_STACK_CAN_NOT_CONFIG_CARRIER_EMPTY` | `GBT.VALID_FAIL` |  |
| 251 | `APPLY_RESOURCE_APPLY_CARRIER_BPMN_SCRIPT_EXECUTE_ERROR` | enum | 脚本执行错误 | `01` | `01` | `LEVEL.ERROR` | `MODULE.MODULE_APPLY_RESOURCE` | `000d` | `RESULT.TAS_BPMN_SCRIPT_EXECUTE_ERROR` | `GBT.VALID_FAIL` |  |
| 252 | `APPLY_RESOURCE_APPLY_CARRIER_PARAM_NOT_EXISTED` | enum | 参数不存在 | `01` | `02` | `LEVEL.ERROR` | `MODULE.MODULE_APPLY_RESOURCE` | `000e` | `RESULT.TAS_PARAM_NOT_EXISTED` | `GBT.VALID_FAIL` |  |
| 253 | `APPLY_RESOURCE_APPLY_SLOT_NOT_APPLY` | enum | 未申请到站点 | `01` | `04` | `LEVEL.ERROR` | `MODULE.MODULE_APPLY_RESOURCE` | `0101` | `RESULT.NODE_SITE_NOT_APPLIED` | `GBT.VALID_FAIL` |  |
| 254 | `APPLY_RESOURCE_APPLY_SLOT_FAIL` | enum |  | `GloryErrorCode.FAIL.getCode(` |  |  |  |  |  |  |  |
| 255 | `APPLY_RESOURCE_APPLY_SLOT_VALID` | enum |  | `GloryErrorCode.SYS_INVALID_PARAM.getCode(` |  |  |  |  |  |  |  |
| 256 | `APPLY_RESOURCE_APPLY_SLOT_SITE_CARRIER_TYPE_NOT_SAME` | enum | 站点载具不一致 | `01` | `04` | `LEVEL.ERROR` | `MODULE.MODULE_APPLY_RESOURCE` | `0104` | `RESULT.NODE_SITE_CARRIER_TYPE_NOT_SAME` | `GBT.VALID_FAIL` |  |
| 257 | `APPLY_RESOURCE_APPLY_SLOT_PARAM_NOT_EXISTED` | enum | 参数不存在 | `01` | `02` | `LEVEL.ERROR` | `MODULE.MODULE_APPLY_RESOURCE` | `0105` | `RESULT.TAS_PARAM_NOT_EXISTED` | `GBT.VALID_FAIL` |  |
| 258 | `APPLY_RESOURCE_APPLY_SLOT_BPMN_SCRIPT_EXECUTE_ERROR` | enum | 脚本执行错误 | `01` | `01` | `LEVEL.ERROR` | `MODULE.MODULE_APPLY_RESOURCE` | `0106` | `RESULT.TAS_BPMN_SCRIPT_EXECUTE_ERROR` | `GBT.VALID_FAIL` |  |
| 259 | `APPLY_RESOURCE_APPLY_SLOT_PARAM_NOT_SUPPORTED` | enum | 参数不支持 | `01` | `04` | `LEVEL.ERROR` | `MODULE.MODULE_APPLY_RESOURCE` | `0107` | `RESULT.TAS_PARAM_NOT_SUPPORTED` | `GBT.VALID_FAIL` |  |
| 260 | `APPLY_RESOURCE_APPLY_SLOT_CARRIER_HIGHER_THAN_BIN` | enum | 载具高度限制 | `0x00010170` | `LEVEL.ERROR` | `MODULE.MODULE_APPLY_RESOURCE` | `0108` | `RESULT.TAS_CARRIER_HIGHER_THAN_BIN` | `GBT.VALID_FAIL` |  |  |
| 261 | `APPLY_RESOURCE_APPLY_SLOT_SITE_CARRIER_NOT_BIND` | enum |  | `01` | `04` | `LEVEL.ERROR` | `MODULE.MODULE_APPLY_RESOURCE` | `0109` | `RESULT.NODE_SITE_CARRIER_NOT_BIND` | `GBT.VALID_FAIL` |  |
| 262 | `APPLY_RESOURCE_APPLY_SLOT_SITE_CARRIER_TYPE_NOT_EXIST` | enum |  | `01` | `04` | `LEVEL.ERROR` | `MODULE.MODULE_APPLY_RESOURCE` | `010a` | `RESULT.NODE_SITE_CARRIER_TYPE_NOT_EXIST` | `GBT.VALID_FAIL` |  |
| 263 | `APPLY_RESOURCE_APPLY_AMR_PARAM_NOT_EXISTED` | enum | 参数不存在 | `01` | `02` | `LEVEL.ERROR` | `MODULE.MODULE_APPLY_RESOURCE` | `0201` | `RESULT.TAS_PARAM_NOT_EXISTED` | `GBT.VALID_FAIL` |  |
| 264 | `APPLY_RESOURCE_APPLY_AMR_BPMN_SCRIPT_EXECUTE_ERROR` | enum | 脚本执行错误 | `01` | `01` | `LEVEL.ERROR` | `MODULE.MODULE_APPLY_RESOURCE` | `0202` | `RESULT.TAS_BPMN_SCRIPT_EXECUTE_ERROR` | `GBT.VALID_FAIL` |  |
| 265 | `APPLY_RESOURCE_APPLY_AMR_AMR_CATEGORY_NOT_EXISTED` | enum | 车型种类不存在 | `03` | `01` | `LEVEL.ERROR` | `MODULE.MODULE_APPLY_RESOURCE` | `0203` | `RESULT.NODE_AMR_AMR_CATEGORY_NOT_EXISTED` | `GBT.VALID_FAIL` |  |
| 266 | `APPLY_RESOURCE_APPLY_AMR_AMR_TYPE_INTERSECT_NOT_EMPTY` | enum | 车型交集不能为空 | `01` | `04` | `LEVEL.ERROR` | `MODULE.MODULE_APPLY_RESOURCE` | `0204` | `RESULT.NODE_AMR_AMR_TYPE_INTERSECT_NOT_EMPTY` | `GBT.VALID_FAIL` |  |
| 267 | `APPLY_RESOURCE_APPLY_AMR_AMR_CODE_INTERSECT_NOT_EMPTY` | enum | AMR编号交集不能为空 | `01` | `04` | `LEVEL.ERROR` | `MODULE.MODULE_APPLY_RESOURCE` | `0205` | `RESULT.NODE_AMR_AMR_CODE_INTERSECT_NOT_EMPTY` | `GBT.VALID_FAIL` |  |
| 268 | `APPLY_RESOURCE_APPLY_AMR_AMR_CATEGORY_BIGGER_THEN_ONE` | enum | 车型种类多于1种 | `01` | `04` | `LEVEL.ERROR` | `MODULE.MODULE_APPLY_RESOURCE` | `0206` | `RESULT.NODE_AMR_AMR_CATEGORY_BIGGER_THEN_ONE` | `GBT.VALID_FAIL` |  |
| 269 | `APPLY_RESOURCE_APPLY_AMR_FAIL` | enum |  | `GloryErrorCode.SYS_INVALID_PARAM.getCode(` |  |  |  |  |  |  |  |
| 270 | `APPLY_RESOURCE_APPLY_AMR_VALID` | enum |  | `GloryErrorCode.SYS_INVALID_PARAM.getCode(` |  |  |  |  |  |  |  |
| 271 | `APPLY_RESOURCE_APPLY_AMR_AMR_CODE_TYPE_NOT_MATCH` | enum | 查找车型校验错误 | `01` | `04` | `LEVEL.ERROR` | `MODULE.MODULE_APPLY_RESOURCE` | `0209` | `RESULT.TAS_AMR_CODE_TYPE_NOT_MATCH` | `GBT.VALID_FAIL` |  |
| 272 | `APPLY_RESOURCE_APPLY_AMR_AMR_TYPE_NOT_EXISTED` | enum | 车型信息不存在 | `03` | `01` | `LEVEL.ERROR` | `MODULE.MODULE_APPLY_RESOURCE` | `020a` | `RESULT.NODE_AMR_AMR_TYPE_NOT_EXISTED` | `GBT.VALID_FAIL` |  |
| 273 | `APPLY_RESOURCE_APPLY_AMR_AMR_CODE_NOT_EXISTED` | enum |  | `03` | `01` | `LEVEL.ERROR` | `MODULE.MODULE_APPLY_RESOURCE` | `020b` | `RESULT.NODE_AMR_AMR_CODE_NOT_EXISTED` | `GBT.VALID_FAIL` |  |
| 274 | `APPLY_RESOURCE_APPLY_LIFT_NOT_APPLY` | enum | 未申请到电梯 | `01` | `03` | `LEVEL.ERROR` | `MODULE.MODULE_APPLY_RESOURCE` | `0301` | `RESULT.NODE_LIFT_NOT_APPLIED` | `GBT.VALID_FAIL` |  |
| 275 | `APPLY_RESOURCE_APPLY_LIFT_FAIL` | enum |  | `GloryErrorCode.FAIL.getCode(` |  |  |  |  |  |  |  |
| 276 | `APPLY_RESOURCE_APPLY_LIFT_VALID` | enum |  | `GloryErrorCode.SYS_INVALID_PARAM.getCode(` |  |  |  |  |  |  |  |
| 277 | `APPLY_RESOURCE_APPLY_LIFT_START_MAP_SAME_WITH_END_MAP_LIFT` | enum |  | `01` | `04` | `LEVEL.ERROR` | `MODULE.MODULE_APPLY_RESOURCE` | `0304` | `RESULT.NODE_START_MAP_SAME_WITH_END_MAP_LIFT` | `GBT.VALID_FAIL` |  |
| 278 | `APPLY_RESOURCE_APPLY_LIFT_INPUT_LIFT_NOT_RETAIN_LIFT` | enum |  | `01` | `04` | `LEVEL.ERROR` | `MODULE.MODULE_APPLY_RESOURCE` | `0305` | `RESULT.NODE_INPUT_LIFT_NOT_RETAIN_LIFT` | `GBT.VALID_FAIL` |  |
| 279 | `APPLY_RESOURCE_APPLY_LIFT_PARAM_NOT_EXISTED` | enum |  | `01` | `02` | `LEVEL.ERROR` | `MODULE.MODULE_APPLY_RESOURCE` | `0306` | `RESULT.TAS_PARAM_NOT_EXISTED` | `GBT.VALID_FAIL` |  |
| 280 | `APPLY_RESOURCE_APPLY_LIFT_PARAM_NOT_SUPPORTED` | enum |  | `01` | `04` | `LEVEL.ERROR` | `MODULE.MODULE_APPLY_RESOURCE` | `0307` | `RESULT.TAS_PARAM_NOT_SUPPORTED` | `GBT.VALID_FAIL` |  |
| 281 | `APPLY_RESOURCE_APPLY_LIFT_BPMN_SCRIPT_EXECUTE_ERROR` | enum |  | `01` | `01` | `LEVEL.ERROR` | `MODULE.MODULE_APPLY_RESOURCE` | `0308` | `RESULT.TAS_BPMN_SCRIPT_EXECUTE_ERROR` | `GBT.VALID_FAIL` |  |
| 282 | `APPLY_RESOURCE_APPLY_LINK_NOT_APPLY` | enum | 未申请到电梯 | `01` | `03` | `LEVEL.ERROR` | `MODULE.MODULE_APPLY_RESOURCE` | `0401` | `RESULT.NODE_LINK_NOT_APPLIED` | `GBT.VALID_FAIL` |  |
| 283 | `APPLY_RESOURCE_APPLY_LINK_FAIL` | enum |  | `GloryErrorCode.FAIL.getCode(` |  |  |  |  |  |  |  |
| 284 | `APPLY_RESOURCE_APPLY_LINK_VALID` | enum |  | `GloryErrorCode.SYS_INVALID_PARAM.getCode(` |  |  |  |  |  |  |  |
| 285 | `APPLY_RESOURCE_APPLY_LINK_START_MAP_SAME_WITH_END_MAP_LINK` | enum | 申请电梯校验错误 | `01` | `04` | `LEVEL.ERROR` | `MODULE.MODULE_APPLY_RESOURCE` | `0404` | `RESULT.NODE_START_MAP_SAME_WITH_END_MAP_LINK` | `GBT.VALID_FAIL` |  |
| 286 | `APPLY_RESOURCE_APPLY_LINK_PARAM_NOT_EXISTED` | enum |  | `01` | `02` | `LEVEL.ERROR` | `MODULE.MODULE_APPLY_RESOURCE` | `0405` | `RESULT.TAS_PARAM_NOT_EXISTED` | `GBT.VALID_FAIL` |  |
| 287 | `APPLY_RESOURCE_APPLY_LINK_PARAM_NOT_SUPPORTED` | enum |  | `01` | `04` | `LEVEL.ERROR` | `MODULE.MODULE_APPLY_RESOURCE` | `0406` | `RESULT.TAS_PARAM_NOT_SUPPORTED` | `GBT.VALID_FAIL` |  |
| 288 | `APPLY_RESOURCE_APPLY_LINK_BPMN_SCRIPT_EXECUTE_ERROR` | enum |  | `01` | `01` | `LEVEL.ERROR` | `MODULE.MODULE_APPLY_RESOURCE` | `0407` | `RESULT.TAS_BPMN_SCRIPT_EXECUTE_ERROR` | `GBT.VALID_FAIL` |  |
| 289 | `APPLY_RESOURCE_APPLY_LINE_NOT_APPLY` | enum | 未申请到电梯 | `01` | `03` | `LEVEL.ERROR` | `MODULE.MODULE_APPLY_RESOURCE` | `0501` | `RESULT.NODE_LINE_NOT_APPLIED` | `GBT.VALID_FAIL` |  |
| 290 | `APPLY_RESOURCE_APPLY_LINE_FAIL` | enum |  | `GloryErrorCode.FAIL.getCode(` |  |  |  |  |  |  |  |
| 291 | `APPLY_RESOURCE_APPLY_LINE_VALID` | enum |  | `GloryErrorCode.SYS_INVALID_PARAM.getCode(` |  |  |  |  |  |  |  |
| 292 | `APPLY_RESOURCE_APPLY_LINE_START_MAP_SAME_WITH_END_MAP_LINE` | enum | 申请电梯校验错误 | `01` | `04` | `LEVEL.ERROR` | `MODULE.MODULE_APPLY_RESOURCE` | `0504` | `RESULT.NODE_START_MAP_SAME_WITH_END_MAP_LINE` | `GBT.VALID_FAIL` |  |
| 293 | `APPLY_RESOURCE_APPLY_LINE_PARAM_NOT_EXISTED` | enum |  | `01` | `02` | `LEVEL.ERROR` | `MODULE.MODULE_APPLY_RESOURCE` | `0505` | `RESULT.TAS_PARAM_NOT_EXISTED` | `GBT.VALID_FAIL` |  |
| 294 | `APPLY_RESOURCE_APPLY_LINE_PARAM_NOT_SUPPORTED` | enum |  | `01` | `04` | `LEVEL.ERROR` | `MODULE.MODULE_APPLY_RESOURCE` | `0506` | `RESULT.TAS_PARAM_NOT_SUPPORTED` | `GBT.VALID_FAIL` |  |
| 295 | `APPLY_RESOURCE_APPLY_LINE_BPMN_SCRIPT_EXECUTE_ERROR` | enum |  | `01` | `01` | `LEVEL.ERROR` | `MODULE.MODULE_APPLY_RESOURCE` | `0507` | `RESULT.TAS_BPMN_SCRIPT_EXECUTE_ERROR` | `GBT.VALID_FAIL` |  |
| 296 | `APPLY_RESOURCE_APPLY_LINE_SITE_NOT_FOUND` | enum |  | `01` | `04` | `LEVEL.ERROR` | `MODULE.MODULE_APPLY_RESOURCE` | `0508` | `RESULT.NODE_SITE_NOT_FOUND` | `GBT.VALID_FAIL` |  |
| 297 | `APPLY_RESOURCE_APPLY_OUT_RESOURCE_NOT_APPLY` | enum | 未申请到电梯 | `01` | `03` | `LEVEL.ERROR` | `MODULE.MODULE_APPLY_RESOURCE` | `0601` | `RESULT.NODE_LINE_NOT_APPLIED` | `GBT.VALID_FAIL` |  |
| 298 | `APPLY_RESOURCE_APPLY_OUT_RESOURCE_FAIL` | enum |  | `GloryErrorCode.FAIL.getCode(` |  |  |  |  |  |  |  |
| 299 | `APPLY_RESOURCE_APPLY_OUT_RESOURCE_VALID` | enum |  | `GloryErrorCode.SYS_INVALID_PARAM.getCode(` |  |  |  |  |  |  |  |
| 300 | `APPLY_RESOURCE_APPLY_OUT_RESOURCE_PARAM_NOT_SUPPORTED` | enum |  | `01` | `04` | `LEVEL.ERROR` | `MODULE.MODULE_APPLY_RESOURCE` | `0603` | `RESULT.TAS_PARAM_NOT_SUPPORTED` | `GBT.VALID_FAIL` |  |
| 301 | `APPLY_RESOURCE_GET_RESOURCE_NOT_APPLY` | enum | 未申请到电梯 | `01` | `03` | `LEVEL.ERROR` | `MODULE.MODULE_APPLY_RESOURCE` | `0801` | `RESULT.NODE_LINE_NOT_APPLIED` | `GBT.VALID_FAIL` |  |
| 302 | `APPLY_RESOURCE_GET_RESOURCE_FAIL` | enum |  | `GloryErrorCode.FAIL.getCode(` |  |  |  |  |  |  |  |
| 303 | `APPLY_RESOURCE_GET_RESOURCE_VALID` | enum |  | `GloryErrorCode.SYS_INVALID_PARAM.getCode(` |  |  |  |  |  |  |  |
| 304 | `APPLY_RESOURCE_GET_RESOURCE_PARAM_NOT_EXISTED` | enum |  | `01` | `02` | `LEVEL.ERROR` | `MODULE.MODULE_APPLY_RESOURCE` | `0804` | `RESULT.TAS_PARAM_NOT_EXISTED` | `GBT.VALID_FAIL` |  |
| 305 | `APPLY_RESOURCE_GET_RESOURCE_BPMN_SCRIPT_EXECUTE_ERROR` | enum |  | `01` | `01` | `LEVEL.ERROR` | `MODULE.MODULE_APPLY_RESOURCE` | `0805` | `RESULT.TAS_BPMN_SCRIPT_EXECUTE_ERROR` | `GBT.VALID_FAIL` |  |
| 306 | `APPLY_RESOURCE_SET_MODEL_VALUE_NOT_APPLY` | enum | 未申请到电梯 | `01` | `03` | `LEVEL.ERROR` | `MODULE.MODULE_APPLY_RESOURCE` | `0901` | `RESULT.NODE_LINE_NOT_APPLIED` | `GBT.VALID_FAIL` |  |
| 307 | `APPLY_RESOURCE_SET_MODEL_VALUE_FAIL` | enum |  | `GloryErrorCode.FAIL.getCode(` |  |  |  |  |  |  |  |
| 308 | `APPLY_RESOURCE_SET_MODEL_VALUE_VALID` | enum |  | `GloryErrorCode.SYS_INVALID_PARAM.getCode(` |  |  |  |  |  |  |  |
| 309 | `APPLY_RESOURCE_SET_MODEL_VALUE_RESOURCE_GET_WAY_NOT_NULL` | enum |  | `GloryErrorCode.SYS_INVALID_PARAM.getCode(` |  |  |  |  |  |  |  |
| 310 | `APPLY_RESOURCE_SET_MODEL_VALUE_NOT_FIELD_CODE` | enum |  | `GloryErrorCode.SYS_INVALID_PARAM.getCode(` |  |  |  |  |  |  |  |
| 311 | `APPLY_RESOURCE_SET_MODEL_VALUE_CAN_NOT_GET_MODEL` | enum |  | `GloryErrorCode.FAIL.getCode(` |  |  |  |  |  |  |  |
| 312 | `APPLY_RESOURCE_SET_MODEL_VALUE_OBJECT_NOT_MODEL` | enum |  | `GloryErrorCode.SYS_INVALID_PARAM.getCode(` |  |  |  |  |  |  |  |
| 313 | `APPLY_RESOURCE_SET_MODEL_VALUE_MODEL_CODE_IS_BLANK` | enum |  | `GloryErrorCode.SYS_INVALID_PARAM.getCode(` |  |  |  |  |  |  |  |
| 314 | `APPLY_RESOURCE_SET_MODEL_VALUE_MODEL_PARAM_NOT_EXIST` | enum |  | `GloryErrorCode.SYS_INVALID_PARAM.getCode(` |  |  |  |  |  |  |  |
| 315 | `APPLY_RESOURCE_SET_MODEL_VALUE_MODEL_PARAM_NOT_SET_VALUE` | enum |  | `GloryErrorCode.SYS_INVALID_PARAM.getCode(` |  |  |  |  |  |  |  |
| 316 | `APPLY_RESOURCE_COMMON_BPMN_SCRIPT_EXECUTE_ERROR` | enum | 脚本执行错误 | `01` | `01` | `LEVEL.ERROR` | `MODULE.MODULE_APPLY_RESOURCE` | `ff01` | `RESULT.TAS_BPMN_SCRIPT_EXECUTE_ERROR` | `GBT.VALID_FAIL` |  |
| 317 | `APPLY_RESOURCE_COMMON_PARAM_NOT_EXISTED` | enum |  | `01` | `02` | `LEVEL.ERROR` | `MODULE.MODULE_APPLY_RESOURCE` | `ff01` | `RESULT.TAS_PARAM_NOT_EXISTED` | `GBT.VALID_FAIL` |  |
| 318 | `APPLY_RESOURCE_COMMON_TAS_PARAM_EXISTED` | enum |  | `01` | `03` | `LEVEL.ERROR` | `MODULE.MODULE_APPLY_RESOURCE` | `ff01` | `RESULT.TAS_PARAM_EXISTED` | `GBT.VALID_FAIL` |  |
| 319 | `APPLY_RESOURCE_COMMON_TAS_PARAM_NOT_SUPPORTED` | enum |  | `01` | `04` | `LEVEL.ERROR` | `MODULE.MODULE_APPLY_RESOURCE` | `ff01` | `RESULT.TAS_PARAM_NOT_SUPPORTED` | `GBT.VALID_FAIL` |  |
| 320 | `EQP_TRANSPORT_TASK_FAIL` | enum |  | `01` | `04` | `LEVEL.ERROR` | `MODULE.MODULE_EQP` | `0001` | `RESULT.NODE_AMR_TASK_SITE_NOT_BIND_EQPT` | `GBT.VALID_FAIL` |  |
| 321 | `EQP_TRANSPORT_TASK_REQUEST_RESOURCES_FROM_WCS_APP_DISABLE` | enum |  | `01` | `04` | `LEVEL.ERROR` | `MODULE.MODULE_EQP` | `0002` | `RESULT.NODE_REQUEST_RESOURCES_FROM_WCS_APP_DISABLE` | `GBT.VALID_FAIL` |  |
| 322 | `EQP_TRANSPORT_TASK_APPLY_FOR_EXTERNAL_RESOURCES_APP_DISABLE` | enum |  | `01` | `04` | `LEVEL.ERROR` | `MODULE.MODULE_EQP` | `0003` | `RESULT.NODE_APPLY_FOR_EXTERNAL_RESOURCES_APP_DISABLE` | `GBT.VALID_FAIL` |  |
| 323 | `EQP_PARAM_NOT_EXISTED` | enum | 参数不存在 | `01` | `02` | `LEVEL.ERROR` | `MODULE.MODULE_EQP` | `0004` | `RESULT.TAS_PARAM_NOT_EXISTED` | `GBT.VALID_FAIL` |  |
| 324 | `SUB_PROCESS_TRANSPORT_TASK_FAIL` | enum |  | `GloryErrorCode.FAIL.getCode(` |  |  |  |  |  |  |  |
| 325 | `SUB_PROCESS_TRANSPORT_TASK_VALID` | enum |  | `GloryErrorCode.SYS_INVALID_PARAM.getCode(` |  |  |  |  |  |  |  |
| 326 | `SUB_PROCESS_TRANSPORT_TASK_DERIVE_ERROR` | enum |  | `GloryErrorCode.FAIL.getCode(` |  |  |  |  |  |  |  |
| 327 | `SUB_PROCESS_TRANSPORT_TASK_CANCEL_TASK_FAIL_CHECK_MSG_RCV` | enum |  | `0x00010197` | `LEVEL.FATAL` | `MODULE.MODULE_SUB_PROCESS` | `0004` | `RESULT.TAS_CANCEL_TASK_FAIL_CHECK_MSG_RCV` | `GBT.ERROR_UNKNOWN` |  |  |
| 328 | `SUB_PROCESS_TRANSPORT_TASK_START_MAP_DIF_END_MAP` | enum |  | `0x00010156` | `LEVEL.ERROR` | `MODULE.MODULE_SUB_PROCESS` | `0005` | `RESULT.TAS_PARAM_START_MAP_DIF_END_MAP` | `GBT.VALID_FAIL` |  |  |
| 329 | `SUB_PROCESS_TRANSPORT_TASK_CARRIER_HAS_CROSS_MAP_TASK` | enum |  | `01` | `03` | `LEVEL.ERROR` | `MODULE.MODULE_SUB_PROCESS` | `0006` | `RESULT.NODE_CARRIER_HAS_CROSS_MAP_TASK` | `GBT.VALID_FAIL` |  |
| 330 | `SUB_PROCESS_TRANSPORT_TASK_SITE_CARRIER_TYPE_NOT_SAME` | enum |  | `01` | `04` | `LEVEL.ERROR` | `MODULE.MODULE_SUB_PROCESS` | `0007` | `RESULT.NODE_SITE_CARRIER_TYPE_NOT_SAME` | `GBT.VALID_FAIL` |  |
| 331 | `SUB_PROCESS_TRANSPORT_TASK_CARRIER_HAS_TASK` | enum |  | `0x00010197` | `LEVEL.ERROR` | `MODULE.MODULE_SUB_PROCESS` | `0008` | `RESULT.TAS_CARRIER_HAS_TASK` | `GBT.VALID_FAIL` |  |  |
| 332 | `SUB_PROCESS_TRANSPORT_TASK_PARAM_NOT_EXISTED` | enum | 参数不存在 | `01` | `02` | `LEVEL.ERROR` | `MODULE.MODULE_APPLY_RESOURCE` | `0009` | `RESULT.TAS_PARAM_NOT_EXISTED` | `GBT.VALID_FAIL` |  |
| 333 | `SUB_PROCESS_TRANSPORT_TASK_CARRIER_TYPE_NOT_SAME` | enum |  | `0x00010175` | `LEVEL.ERROR` | `MODULE.MODULE_SUB_PROCESS` | `000a` | `RESULT.TAS_PARAM_CARRIER_TYPE_NOT_SAME` | `GBT.VALID_FAIL` |  |  |
| 334 | `SUB_PROCESS_TRANSPORT_TASK_CAN_NOT_PARSE_CARRIER_TYPE` | enum |  | `0x00010157` | `LEVEL.ERROR` | `MODULE.MODULE_SUB_PROCESS` | `000b` | `RESULT.TAS_CAN_NOT_PARSE_CARRIER_TYPE` | `GBT.VALID_FAIL` |  |  |
| 335 | `SUB_PROCESS_TRANSPORT_TASK_CARRIER_GET_WAY_NOT_EXIST` | enum |  | `01` | `04` | `LEVEL.ERROR` | `MODULE.MODULE_SUB_PROCESS` | `000c` | `RESULT.NODE_AMR_TASK_CARRIER_GET_WAY_NOT_EXIST` | `GBT.VALID_FAIL` |  |
| 336 | `SUB_PROCESS_TRANSPORT_TASK_CARRIER_VALUE_NOT_BLANK` | enum |  | `01` | `04` | `LEVEL.ERROR` | `MODULE.MODULE_SUB_PROCESS` | `000d` | `RESULT.NODE_AMR_TASK_CARRIER_VALUE_NOT_BLANK` | `GBT.VALID_FAIL` |  |
| 337 | `SUB_PROCESS_TRANSPORT_TASK_CARRIER_NOT_FOUND` | enum |  | `01` | `04` | `LEVEL.ERROR` | `MODULE.MODULE_SUB_PROCESS` | `000e` | `RESULT.NODE_AMR_TASK_CARRIER_NOT_FOUND` | `GBT.VALID_FAIL` |  |
| 338 | `SUB_PROCESS_TRANSPORT_TASK_OFF_BACK_NOT_CONFIG` | enum |  | `01` | `04` | `LEVEL.ERROR` | `MODULE.MODULE_SUB_PROCESS` | `000f` | `RESULT.NODE_AMR_TASK_OFF_BACK_NOT_CONFIG` | `GBT.VALID_FAIL` |  |
| 339 | `SUB_PROCESS_TRANSPORT_TASK_CARRIER_OPERATE_GET_WAY_NOT_EXIST` | enum |  | `01` | `04` | `LEVEL.ERROR` | `MODULE.MODULE_SUB_PROCESS` | `0010` | `RESULT.NODE_AMR_TASK_CARRIER_OPERATE_GET_WAY_NOT_EXIST` | `GBT.VALID_FAIL` |  |
| 340 | `SUB_PROCESS_TRANSPORT_TASK_END_SITE_NOT_WORKSTATION_OR_STORAGE` | enum |  | `01` | `04` | `LEVEL.ERROR` | `MODULE.MODULE_SUB_PROCESS` | `0011` | `RESULT.NODE_ACTUATOR_TASK_END_SITE_NOT_WORKSTATION_OR_STORAGE` | `GBT.VALID_FAIL` |  |
| 341 | `SUB_PROCESS_TRANSPORT_TASK_SITE_VALUE_NOT_BLANK` | enum |  | `01` | `04` | `LEVEL.ERROR` | `MODULE.MODULE_SUB_PROCESS` | `0012` | `RESULT.NODE_AMR_TASK_SITE_VALUE_NOT_BLANK` | `GBT.VALID_FAIL` |  |
| 342 | `SUB_PROCESS_TRANSPORT_TASK_SITE_NOT_FOUND` | enum |  | `01` | `04` | `LEVEL.ERROR` | `MODULE.MODULE_SUB_PROCESS` | `0013` | `RESULT.NODE_AMR_TASK_SITE_NOT_FOUND` | `GBT.VALID_FAIL` |  |
| 343 | `SUB_PROCESS_TRANSPORT_TASK_START_SITE_NOT_FOUND` | enum |  | `01` | `04` | `LEVEL.ERROR` | `MODULE.MODULE_SUB_PROCESS` | `0014` | `RESULT.NODE_AMR_TASK_START_SITE_NOT_FOUND` | `GBT.VALID_FAIL` |  |
| 344 | `SUB_PROCESS_TRANSPORT_TASK_END_SITE_NOT_FOUND` | enum |  | `01` | `04` | `LEVEL.ERROR` | `MODULE.MODULE_SUB_PROCESS` | `0015` | `RESULT.NODE_AMR_TASK_END_SITE_NOT_FOUND` | `GBT.VALID_FAIL` |  |
| 345 | `SUB_PROCESS_TRANSPORT_TASK_MRTA_SELECT_END_CHANNEL_BLANK` | enum |  | `01` | `04` | `LEVEL.ERROR` | `MODULE.MODULE_SUB_PROCESS` | `0016` | `RESULT.NODE_AMR_TASK_MRTA_SELECT_END_CHANNEL_BLANK` | `GBT.VALID_FAIL` |  |
| 346 | `SUB_PROCESS_TRANSPORT_TASK_END_CANNOT_IN_AMR_POSITION` | enum |  | `01` | `04` | `LEVEL.ERROR` | `MODULE.MODULE_SUB_PROCESS` | `0016` | `RESULT.NODE_AMR_TASK_END_CANNOT_IN_AMR_POSITION` | `GBT.VALID_FAIL` |  |
| 347 | `SUB_PROCESS_TRANSPORT_TASK_STU_START_END_CHANNEL_DIF` | enum |  | `01` | `04` | `LEVEL.ERROR` | `MODULE.MODULE_SUB_PROCESS` | `0017` | `RESULT.NODE_AMR_TASK_STU_START_END_CHANNEL_DIF` | `GBT.VALID_FAIL` |  |
| 348 | `SUB_PROCESS_TRANSPORT_TASK_MULTI_SITE_DST_SITE_NOT_WORK_TYPE` | enum |  | `01` | `04` | `LEVEL.ERROR` | `MODULE.MODULE_SUB_PROCESS` | `0018` | `RESULT.NODE_AMR_TASK_MULTI_SITE_DST_SITE_NOT_WORK_TYPE` | `GBT.VALID_FAIL` |  |
| 349 | `SUB_PROCESS_TRANSPORT_TASK_MULTI_SITE_DST_SITE_NOT_IN_ZONE` | enum |  | `01` | `04` | `LEVEL.ERROR` | `MODULE.MODULE_SUB_PROCESS` | `0019` | `RESULT.NODE_AMR_TASK_MULTI_SITE_DST_SITE_NOT_IN_ZONE` | `GBT.VALID_FAIL` |  |
| 350 | `SUB_PROCESS_TRANSPORT_TASK_CTU_WORKSTATION_NOT_CONFIG_INTERRUPT` | enum |  | `01` | `04` | `LEVEL.ERROR` | `MODULE.MODULE_SUB_PROCESS` | `001a` | `RESULT.NODE_AMR_TASK_CTU_WORKSTATION_NOT_CONFIG_INTERRUPT` | `GBT.VALID_FAIL` |  |
| 351 | `SUB_PROCESS_TRANSPORT_TASK_SITE_NOT_BIND_EQP` | enum |  | `01` | `04` | `LEVEL.ERROR` | `MODULE.MODULE_SUB_PROCESS` | `001b` | `RESULT.NODE_AMR_TASK_SITE_NOT_BIND_EQPT` | `GBT.VALID_FAIL` |  |
| 352 | `SUB_PROCESS_TRANSPORT_TASK_NOT_HAS_UNION_AMR_TYPE` | enum |  | `01` | `04` | `LEVEL.ERROR` | `MODULE.MODULE_SUB_PROCESS` | `001c` | `RESULT.NODE_AMR_TASK_NOT_HAS_UNION_AMR_TYPE` | `GBT.VALID_FAIL` |  |
| 353 | `SUB_PROCESS_TRANSPORT_TASK_SPEED_OUT_OF_RANGE` | enum |  | `01` | `04` | `LEVEL.ERROR` | `MODULE.MODULE_SUB_PROCESS` | `001d` | `RESULT.NODE_AMR_TASK_SPEED_OUT_OF_RANGE` | `GBT.VALID_FAIL` |  |
| 354 | `SUB_PROCESS_TRANSPORT_TASK_EXE_TASK_MIN_BATTERY_OUT_OF_RANGE` | enum |  | `01` | `04` | `LEVEL.ERROR` | `MODULE.MODULE_SUB_PROCESS` | `001e` | `RESULT.NODE_AMR_TASK_EXE_TASK_MIN_BATTERY_OUT_OF_RANGE` | `GBT.VALID_FAIL` |  |
| 355 | `SUB_PROCESS_TRANSPORT_TASK_EXE_TASK_MIN_BATTERY_FORMAT_INVALID` | enum |  | `01` | `04` | `LEVEL.ERROR` | `MODULE.MODULE_SUB_PROCESS` | `001f` | `RESULT.NODE_AMR_TASK_EXE_TASK_MIN_BATTERY_FORMAT_INVALID` | `GBT.VALID_FAIL` |  |
| 356 | `SUB_PROCESS_TRANSPORT_TASK_CARRIER_BIND_AMR_CATEGORY_ERROR` | enum |  | `01` | `04` | `LEVEL.ERROR` | `MODULE.MODULE_SUB_PROCESS` | `0020` | `RESULT.CARRIER_BIND_AMR_CATEGORY_ERROR` | `GBT.VALID_FAIL` |  |
| 357 | `SUB_PROCESS_TRANSPORT_TASK_MAPCODE_UNCONF_RCS` | enum |  | `01` | `04` | `LEVEL.ERROR` | `MODULE.MODULE_SUB_PROCESS` | `0021` | `RESULT.NODE_AMR_TASK_MAPCODE_UNCONF_RCS` | `GBT.VALID_FAIL` |  |
| 358 | `SUB_PROCESS_MOVE_TASK_CARRIER_OPERATE_GET_WAY_NOT_EXIST` | enum |  | `01` | `04` | `LEVEL.ERROR` | `MODULE.MODULE_SUB_PROCESS` | `0101` | `RESULT.NODE_AMR_TASK_CARRIER_OPERATE_GET_WAY_NOT_EXIST` | `GBT.VALID_FAIL` |  |
| 359 | `SUB_PROCESS_MOVE_TASK_END_SITE_NOT_WORKSTATION` | enum |  | `01` | `04` | `LEVEL.ERROR` | `MODULE.MODULE_SUB_PROCESS` | `0102` | `RESULT.NODE_AMR_TASK_END_SITE_NOT_WORKSTATION` | `GBT.VALID_FAIL` |  |
| 360 | `SUB_PROCESS_MOVE_TASK_SITE_VALUE_NOT_BLANK` | enum |  | `01` | `04` | `LEVEL.ERROR` | `MODULE.MODULE_SUB_PROCESS` | `0103` | `RESULT.NODE_AMR_TASK_SITE_VALUE_NOT_BLANK` | `GBT.VALID_FAIL` |  |
| 361 | `SUB_PROCESS_MOVE_TASK_SITE_NOT_FOUND` | enum |  | `01` | `04` | `LEVEL.ERROR` | `MODULE.MODULE_SUB_PROCESS` | `0104` | `RESULT.NODE_AMR_TASK_SITE_NOT_FOUND` | `GBT.VALID_FAIL` |  |
| 362 | `SUB_PROCESS_MOVE_TASK_OFF_BACK_NOT_CONFIG` | enum |  | `01` | `04` | `LEVEL.ERROR` | `MODULE.MODULE_SUB_PROCESS` | `0105` | `RESULT.NODE_AMR_TASK_OFF_BACK_NOT_CONFIG` | `GBT.VALID_FAIL` |  |
| 363 | `SUB_PROCESS_MOVE_TASK_END_SITE_NOT_FOUND` | enum |  | `01` | `04` | `LEVEL.ERROR` | `MODULE.MODULE_SUB_PROCESS` | `0106` | `RESULT.NODE_AMR_TASK_END_SITE_NOT_FOUND` | `GBT.VALID_FAIL` |  |
| 364 | `SUB_PROCESS_MOVE_TASK_AMR_CATEGORY_NOT_SET` | enum |  | `01` | `04` | `LEVEL.ERROR` | `MODULE.MODULE_SUB_PROCESS` | `0107` | `RESULT.NODE_AMR_TASK_AMR_CATEGORY_NOT_SET` | `GBT.VALID_FAIL` |  |
| 365 | `SUB_PROCESS_MOVE_TASK_PARAM_NOT_EXISTED` | enum | 参数不存在 | `01` | `02` | `LEVEL.ERROR` | `MODULE.MODULE_SUB_PROCESS` | `0108` | `RESULT.TAS_PARAM_NOT_EXISTED` | `GBT.VALID_FAIL` |  |
| 366 | `SUB_PROCESS_PRE_TASK_SITE_NOT_FOUND` | enum |  | `01` | `04` | `LEVEL.ERROR` | `MODULE.MODULE_SUB_PROCESS` | `0201` | `RESULT.NODE_AMR_TASK_SITE_NOT_FOUND` | `GBT.VALID_FAIL` |  |
| 367 | `SUB_PROCESS_CHANGE_MAP_TASK_START_SITE_NOT_FOUND` | enum |  | `01` | `04` | `LEVEL.ERROR` | `MODULE.MODULE_SUB_PROCESS` | `0301` | `RESULT.NODE_AMR_TASK_START_SITE_NOT_FOUND` | `GBT.VALID_FAIL` |  |
| 368 | `SUB_PROCESS_CHANGE_MAP_TASK_END_SITE_NOT_FOUND` | enum |  | `01` | `04` | `LEVEL.ERROR` | `MODULE.MODULE_SUB_PROCESS` | `0302` | `RESULT.NODE_AMR_TASK_END_SITE_NOT_FOUND` | `GBT.VALID_FAIL` |  |
| 369 | `SUB_PROCESS_CHANGE_MAP_TASK_PARAM_NOT_EXISTED` | enum | 参数不存在 | `01` | `02` | `LEVEL.ERROR` | `MODULE.MODULE_SUB_PROCESS` | `0303` | `RESULT.TAS_PARAM_NOT_EXISTED` | `GBT.VALID_FAIL` |  |
| 370 | `SUB_PROCESS_ACTUATOR_TASK_OFF_BACK_NOT_CONFIG` | enum |  | `01` | `04` | `LEVEL.ERROR` | `MODULE.MODULE_SUB_PROCESS` | `0401` | `RESULT.NODE_AMR_TASK_OFF_BACK_NOT_CONFIG` | `GBT.VALID_FAIL` |  |
| 371 | `SUB_PROCESS_ACTUATOR_TASK_START_SITE_NOT_FOUND` | enum |  | `01` | `04` | `LEVEL.ERROR` | `MODULE.MODULE_SUB_PROCESS` | `0402` | `RESULT.NODE_AMR_TASK_START_SITE_NOT_FOUND` | `GBT.VALID_FAIL` |  |
| 372 | `SUB_PROCESS_ACTUATOR_TASK_END_SITE_NOT_FOUND` | enum |  | `01` | `04` | `LEVEL.ERROR` | `MODULE.MODULE_SUB_PROCESS` | `0403` | `RESULT.NODE_AMR_TASK_END_SITE_NOT_FOUND` | `GBT.VALID_FAIL` |  |
| 373 | `SUB_PROCESS_DETECT_TASK_END_SITE_NOT_FOUND` | enum |  | `01` | `04` | `LEVEL.ERROR` | `MODULE.MODULE_SUB_PROCESS` | `0501` | `RESULT.NODE_AMR_TASK_END_SITE_NOT_FOUND` | `GBT.VALID_FAIL` |  |
| 374 | `SUB_PROCESS_CHARGE_TASK_END_SITE_NOT_FOUND` | enum |  | `01` | `04` | `LEVEL.ERROR` | `MODULE.MODULE_SUB_PROCESS` | `0601` | `RESULT.NODE_AMR_TASK_END_SITE_NOT_FOUND` | `GBT.VALID_FAIL` |  |
| 375 | `UTIL_CTRL_NODE_FLOW_RATE_FULL` | enum |  | `01` | `04` | `LEVEL.ERROR` | `MODULE.MODULE_UTIL` | `0001` | `RESULT.NODE_CTRL_NODE_FLOW_RATE_FULL` | `GBT.VALID_FAIL` |  |
| 376 | `PROCESS_CONFIG_NODE_TREE_NOT_EXIST_FIRST_LAYER_NODE` | enum | 不存在首层节点 | `01` | `01` | `LEVEL.ERROR` | `MODULE.MODULE_PROCESS_CONFIG` | `0001` | `ERRORCODE.NODE_TREE_NOT_EXIST_FIRST_LAYER_NODE` | `GBT.VALID_FAIL` |  |
| 377 | `PROCESS_CONFIG_NODE_TREE_BUILD_NODE_TREE_ERROR` | enum | 构建失败 | `01` | `02` | `LEVEL.ERROR` | `MODULE.MODULE_PROCESS_CONFIG` | `0002` | `ERRORCODE.NODE_TREE_BUILD_NODE_TREE_ERROR` | `GBT.VALID_FAIL` |  |
| 378 | `PROCESS_CONFIG_NODE_TREE_NODE_PARENT_NOT_EXISTED` | enum | 父节点不存在 | `01` | `03` | `LEVEL.ERROR` | `MODULE.MODULE_PROCESS_CONFIG` | `0003` | `ERRORCODE.NODE_TREE_NODE_PARENT_NOT_EXISTED` | `GBT.VALID_FAIL` |  |
| 379 | `PROCESS_CONFIG_NODE_TREE_NODE_EXISTED` | enum | 节点已存在 | `01` | `04` | `LEVEL.ERROR` | `MODULE.MODULE_PROCESS_CONFIG` | `0004` | `ERRORCODE.NODE_TREE_NODE_EXISTED` | `GBT.VALID_FAIL` |  |
| 380 | `PROCESS_CONFIG_NODE_TREE_NAME_EXISTED` | enum | 节点名称已被使用 | `01` | `01` | `LEVEL.ERROR` | `MODULE.MODULE_PROCESS_CONFIG` | `0005` | `ERRORCODE.NODE_TREE_NAME_EXISTED` | `GBT.VALID_FAIL` |  |
| 381 | `PROCESS_CONFIG_NODE_TREE_PROPERTY_KEY_EXISTED` | enum | 节点属性键已被使用 | `01` | `01` | `LEVEL.ERROR` | `MODULE.MODULE_PROCESS_CONFIG` | `0006` | `ERRORCODE.NODE_TREE_PROPERTY_KEY_EXISTED` | `GBT.VALID_FAIL` |  |
| 382 | `PROCESS_CONFIG_NODE_TREE_ENUM_VALUE_EXISTED` | enum | 节点枚举值已被使用 | `01` | `01` | `LEVEL.ERROR` | `MODULE.MODULE_PROCESS_CONFIG` | `0007` | `ERRORCODE.NODE_TREE_ENUM_VALUE_EXISTED` | `GBT.VALID_FAIL` |  |
| 383 | `PROCESS_CONFIG_NODE_TREE_NOT_EXISTED` | enum | 节点不存在 | `01` | `05` | `LEVEL.ERROR` | `MODULE.MODULE_PROCESS_CONFIG` | `0008` | `ERRORCODE.NODE_TREE_NOT_EXISTED` | `GBT.VALID_FAIL` |  |
| 384 | `PROCESS_CONFIG_NODE_TREE_CAN_NOT_DELETE` | enum | 节点不可删除 | `01` | `06` | `LEVEL.ERROR` | `MODULE.MODULE_PROCESS_CONFIG` | `0009` | `ERRORCODE.NODE_TREE_CAN_NOT_DELETE` | `GBT.VALID_FAIL` |  |
| 385 | `PROCESS_CONFIG_NODE_TREE_HAS_CHILDREN` | enum | 节点存在子节点 | `01` | `06` | `LEVEL.ERROR` | `MODULE.MODULE_PROCESS_CONFIG` | `000a` | `ERRORCODE.NODE_TREE_HAS_CHILDREN` | `GBT.VALID_FAIL` |  |
| 386 | `PROCESS_CONFIG_NODE_TREE_WAS_RELATION` | enum | 节点{0}被节点{1}关联联动展示 | `01` | `06` | `LEVEL.ERROR` | `MODULE.MODULE_PROCESS_CONFIG` | `000b` | `ERRORCODE.NODE_TREE_WAS_RELATION` | `GBT.VALID_FAIL` |  |
| 387 | `PROCESS_CONFIG_NODE_TREE_WAS_USE_IN_PROCESS` | enum | 节点{0}已在流程{1}中使用 | `01` | `06` | `LEVEL.ERROR` | `MODULE.MODULE_PROCESS_CONFIG` | `000c` | `ERRORCODE.NODE_TREE_WAS_USE_IN_PROCESS` | `GBT.VALID_FAIL` |  |
| 388 | `PROCESS_CONFIG_NODE_XML_INVALID` | enum | 节点xml格式错误 | `01` | `06` | `LEVEL.ERROR` | `MODULE.MODULE_PROCESS_CONFIG` | `000d` | `ERRORCODE.NODE_XML_INVALID` | `GBT.VALID_FAIL` |  |
| 389 | `PROCESS_CONFIG_NODE_PROPERTY_NOT_EXIST_FIRST_LAYER_NODE` | enum | 不存在首层节点 | `01` | `01` | `LEVEL.ERROR` | `MODULE.MODULE_PROCESS_CONFIG` | `000e` | `ERRORCODE.NODE_PROPERTY_NOT_EXIST_FIRST_LAYER_NODE` | `GBT.VALID_FAIL` |  |
| 390 | `PROCESS_CONFIG_NODE_PROPERTY_BUILD_NODE_PROPERTY_ERROR` | enum | 构建失败 | `01` | `02` | `LEVEL.ERROR` | `MODULE.MODULE_PROCESS_CONFIG` | `000f` | `ERRORCODE.NODE_PROPERTY_BUILD_NODE_PROPERTY_ERROR` | `GBT.VALID_FAIL` |  |
| 391 | `PROCESS_CONFIG_NODE_PROPERTY_NODE_PARENT_NOT_EXISTED` | enum | 父节点不存在 | `01` | `03` | `LEVEL.ERROR` | `MODULE.MODULE_PROCESS_CONFIG` | `0010` | `ERRORCODE.NODE_PROPERTY_NODE_PARENT_NOT_EXISTED` | `GBT.VALID_FAIL` |  |
| 392 | `PROCESS_CONFIG_NODE_PROPERTY_NODE_EXISTED` | enum | 节点已存在 | `01` | `04` | `LEVEL.ERROR` | `MODULE.MODULE_PROCESS_CONFIG` | `0011` | `ERRORCODE.NODE_PROPERTY_NODE_EXISTED` | `GBT.VALID_FAIL` |  |
| 393 | `PROCESS_CONFIG_NODE_PROPERTY_NAME_EXISTED` | enum | 节点名称已被使用 | `01` | `01` | `LEVEL.ERROR` | `MODULE.MODULE_PROCESS_CONFIG` | `0012` | `ERRORCODE.NODE_PROPERTY_NAME_EXISTED` | `GBT.VALID_FAIL` |  |
| 394 | `PROCESS_CONFIG_NODE_PROPERTY_PROPERTY_KEY_EXISTED` | enum | 节点属性键已被使用 | `01` | `01` | `LEVEL.ERROR` | `MODULE.MODULE_PROCESS_CONFIG` | `0013` | `ERRORCODE.NODE_PROPERTY_PROPERTY_KEY_EXISTED` | `GBT.VALID_FAIL` |  |
| 395 | `PROCESS_CONFIG_NODE_PROPERTY_ENUM_VALUE_EXISTED` | enum | 节点枚举值已被使用 | `01` | `01` | `LEVEL.ERROR` | `MODULE.MODULE_PROCESS_CONFIG` | `0014` | `ERRORCODE.NODE_PROPERTY_ENUM_VALUE_EXISTED` | `GBT.VALID_FAIL` |  |
| 396 | `PROCESS_CONFIG_NODE_PROPERTY_NOT_EXISTED` | enum | 节点不存在 | `01` | `05` | `LEVEL.ERROR` | `MODULE.MODULE_PROCESS_CONFIG` | `0015` | `ERRORCODE.NODE_PROPERTY_NOT_EXISTED` | `GBT.VALID_FAIL` |  |
| 397 | `PROCESS_CONFIG_NODE_PROPERTY_CAN_NOT_DELETE` | enum | 节点不可删除 | `01` | `06` | `LEVEL.ERROR` | `MODULE.MODULE_PROCESS_CONFIG` | `0016` | `ERRORCODE.NODE_PROPERTY_CAN_NOT_DELETE` | `GBT.VALID_FAIL` |  |
| 398 | `PROCESS_CONFIG_NODE_PROPERTY_HAS_CHILDREN` | enum | 节点存在子节点 | `01` | `06` | `LEVEL.ERROR` | `MODULE.MODULE_PROCESS_CONFIG` | `0017` | `ERRORCODE.NODE_PROPERTY_HAS_CHILDREN` | `GBT.VALID_FAIL` |  |
| 399 | `PROCESS_CONFIG_NODE_PROPERTY_WAS_RELATION` | enum | 节点{0}被节点{1}关联联动展示 | `01` | `06` | `LEVEL.ERROR` | `MODULE.MODULE_PROCESS_CONFIG` | `0018` | `ERRORCODE.NODE_PROPERTY_WAS_RELATION` | `GBT.VALID_FAIL` |  |
| 400 | `PROCESS_CONFIG_NODE_PROPERTY_WAS_USE_IN_PROCESS` | enum | 节点{0}已在流程{1}中使用 | `01` | `06` | `LEVEL.ERROR` | `MODULE.MODULE_PROCESS_CONFIG` | `0019` | `ERRORCODE.NODE_PROPERTY_WAS_USE_IN_PROCESS` | `GBT.VALID_FAIL` |  |
| 401 | `PROCESS_CONFIG_PROCESS_DEF_NO_EXIST` | enum | 未找到流程定义 | `01` | `07` | `LEVEL.ERROR` | `MODULE.MODULE_PROCESS_CONFIG` | `0101` | `ERRORCODE.PROCESS_DEF_NO_EXIST` | `GBT.VALID_FAIL` |  |
| 402 | `PROCESS_CONFIG_PROCESS_DEF_DOCUMENT_PARSE_ERROR` | enum | 流程文档解析失败 | `01` | `08` | `LEVEL.ERROR` | `MODULE.MODULE_PROCESS_CONFIG` | `0102` | `ERRORCODE.PROCESS_DEF_DOCUMENT_PARSE_ERROR` | `GBT.VALID_FAIL` |  |
| 403 | `PROCESS_CONFIG_PROCESS_DEF_ALREADY_EXISTED` | enum | 流程已存在 | `01` | `09` | `LEVEL.ERROR` | `MODULE.MODULE_PROCESS_CONFIG` | `0103` | `ERRORCODE.PROCESS_DEF_ALREADY_EXISTED` | `GBT.VALID_FAIL` |  |
| 404 | `PROCESS_CONFIG_PROCESS_DEF_ALREADY_EXISTED_DEL` | enum | 流程已存在但已删除 | `01` | `09` | `LEVEL.ERROR` | `MODULE.MODULE_PROCESS_CONFIG` | `0104` | `ERRORCODE.PROCESS_DEF_ALREADY_EXISTED_DEL` | `GBT.VALID_FAIL` |  |
| 405 | `PROCESS_CONFIG_PROCESS_DEF_ID_EMPTY` | enum | 流程id为空 | `01` | `10` | `LEVEL.ERROR` | `MODULE.MODULE_PROCESS_CONFIG` | `0105` | `ERRORCODE.PROCESS_DEF_ID_EMPTY` | `GBT.VALID_FAIL` |  |
| 406 | `PROCESS_CONFIG_PROCESS_DEF_KEY_EMPTY` | enum | 流程KEY为空 | `01` | `11` | `LEVEL.ERROR` | `MODULE.MODULE_PROCESS_CONFIG` | `0106` | `ERRORCODE.PROCESS_DEF_KEY_EMPTY` | `GBT.VALID_FAIL` |  |
| 407 | `PROCESS_CONFIG_PROCESS_DEF_NAME_EMPTY` | enum | 流程名为空 | `01` | `12` | `LEVEL.ERROR` | `MODULE.MODULE_PROCESS_CONFIG` | `0107` | `ERRORCODE.PROCESS_DEF_NAME_EMPTY` | `GBT.VALID_FAIL` |  |
| 408 | `PROCESS_CONFIG_PROCESS_DEF_XML_EMPTY` | enum | 流程xml为空 | `01` | `13` | `LEVEL.ERROR` | `MODULE.MODULE_PROCESS_CONFIG` | `0108` | `ERRORCODE.PROCESS_DEF_XML_EMPTY` | `GBT.VALID_FAIL` |  |
| 409 | `PROCESS_CONFIG_PROCESS_DEF_NAME_EXISTED` | enum | 流程名称已存在 | `01` | `13` | `LEVEL.ERROR` | `MODULE.MODULE_PROCESS_CONFIG` | `0109` | `ERRORCODE.PROCESS_DEF_NAME_EXISTED` | `GBT.VALID_FAIL` |  |
| 410 | `PROCESS_CONFIG_PROCESS_DEF_ALREADY_HIGHEST_VERSION` | enum | 流程已经是最高版本 | `01` | `14` | `LEVEL.ERROR` | `MODULE.MODULE_PROCESS_CONFIG` | `010a` | `ERRORCODE.PROCESS_DEF_ALREADY_HIGHEST_VERSION` | `GBT.VALID_FAIL` |  |
| 411 | `PROCESS_CONFIG_PROCESS_DEF_IN_EDIT` | enum | 流程正在被用户{0},ip:{1}编辑 | `01` | `15` | `LEVEL.ERROR` | `MODULE.MODULE_PROCESS_CONFIG` | `010b` | `ERRORCODE.PROCESS_DEF_IN_EDIT` | `GBT.VALID_FAIL` |  |
| 412 | `PROCESS_CONFIG_PROCESS_INS_NOT_EXIST` | enum | 流程实例{0}不存在 | `01` | `16` | `LEVEL.ERROR` | `MODULE.MODULE_PROCESS_CONFIG` | `010c` | `ERRORCODE.PROCESS_INS_NOT_EXIST` | `GBT.VALID_FAIL` |  |
| 413 | `PROCESS_CONFIG_PROCESS_DEF_USE_THE_SERVER` | enum | 流程{0}中已使用该应用 | `01` | `17` | `LEVEL.ERROR` | `MODULE.MODULE_PROCESS_CONFIG` | `010d` | `ERRORCODE.PROCESS_DEF_USE_THE_SERVER` | `GBT.VALID_FAIL` |  |
| 414 | `PROCESS_CONFIG_PROCESS_DEF_HAS_INSTANCE` | enum | 流程:{0}有任务正在执行 | `01` | `18` | `LEVEL.ERROR` | `MODULE.MODULE_PROCESS_CONFIG` | `010e` | `ERRORCODE.PROCESS_DEF_HAS_INSTANCE` | `GBT.VALID_FAIL` |  |
| 415 | `PROCESS_CONFIG_PROCESS_ENGINE_ERROR` | enum | 流程错误：{} | `01` | `19` | `LEVEL.ERROR` | `MODULE.MODULE_PROCESS_CONFIG` | `010f` | `ERRORCODE.PROCESS_ENGINE_ERROR` | `GBT.VALID_FAIL` |  |
| 416 | `PROCESS_CONFIG_SYS_ERROR` | enum | 系统异常 | `01` | `20` | `LEVEL.ERROR` | `MODULE.MODULE_PROCESS_CONFIG` | `0110` | `ERRORCODE.SYS_ERROR` | `GBT.VALID_FAIL` |  |
| 417 | `MESSAGE_EXCEPTION_HANDLE_RCV_RCS_STACK_STATUS_INFO_IS_EMPTY` | enum |  | `01` | `02` | `LEVEL.ERROR` | `MODULE.MODULE_MESSAGE_EXCEPTION_HANDLE` | `0101` | `ERRORCODE.STACK_STATUS_INFO_IS_EMPTY` | `GBT.VALID_FAIL` |  |
| 418 | `MESSAGE_EXCEPTION_HANDLE_RCV_RCS_STACK_DETAIL_INFO_IS_EMPTY` | enum |  | `01` | `02` | `LEVEL.ERROR` | `MODULE.MODULE_MESSAGE_EXCEPTION_HANDLE` | `0102` | `ERRORCODE.STACK_DETAIL_INFO_IS_EMPTY` | `GBT.VALID_FAIL` |  |
| 419 | `MESSAGE_EXCEPTION_HANDLE_RCV_RCS_BIN_CAPACITY_EXCEED_LIMIT` | enum |  | `01` | `02` | `LEVEL.ERROR` | `MODULE.MODULE_MESSAGE_EXCEPTION_HANDLE` | `0103` | `ERRORCODE.BIN_CAPACITY_EXCEED_LIMIT` | `GBT.VALID_FAIL` |  |
| 420 | `MESSAGE_EXCEPTION_HANDLE_RCV_RCS_PARAM_NOT_EXISTED` | enum | 参数不存在 | `01` | `02` | `LEVEL.ERROR` | `MODULE.MODULE_MESSAGE_EXCEPTION_HANDLE` | `0104` | `RESULT.TAS_PARAM_NOT_EXISTED` | `GBT.VALID_FAIL` |  |
| 421 | `CONTROL_INTERVENTION_SEND_AMR_CONTROL_INFO_FAIL` | enum |  | `01` | `02` | `LEVEL.ERROR` | `MODULE.MODULE_CONTROL_INTERVENTION` | `0001` | `ERRORCODE.SEND_AMR_CONTROL_INFO_FAIL` | `GBT.VALID_FAIL` |  |
| 422 | `CONTROL_INTERVENTION_SEND_AREA_LOCK_INFO_FAIL` | enum |  | `01` | `02` | `LEVEL.ERROR` | `MODULE.MODULE_CONTROL_INTERVENTION` | `0002` | `ERRORCODE.SEND_AREA_LOCK_INFO_FAIL` | `GBT.VALID_FAIL` |  |
| 423 | `CONTROL_INTERVENTION_SEND_EXCLUDE_AMR_INFO_FAIL` | enum |  | `01` | `02` | `LEVEL.ERROR` | `MODULE.MODULE_CONTROL_INTERVENTION` | `0003` | `ERRORCODE.SEND_EXCLUDE_AMR_INFO_FAIL` | `GBT.VALID_FAIL` |  |
| 424 | `CONTROL_INTERVENTION_ENUMS_NOT_MATCH` | enum |  | `01` | `02` | `LEVEL.ERROR` | `MODULE.MODULE_CONTROL_INTERVENTION` | `0004` | `ERRORCODE.ENUMS_NOT_MATCH` | `GBT.VALID_FAIL` |  |
| 425 | `TASK_SCHEDULING_PROCESS_ENGINE_ERROR` | enum |  | `GloryErrorCode.FAIL.getCode(` |  |  |  |  |  |  |  |
| 426 | `TASK_SCHEDULING_SYS_ERROR` | enum |  | `GloryErrorCode.FAIL.getCode(` |  |  |  |  |  |  |  |
| 427 | `TASK_SCHEDULING_STACK_SITE_CANNOT_ASSIGN` | enum |  | `01` | `02` | `LEVEL.ERROR` | `MODULE.MODULE_TASK_SCHEDULING` | `0003` | `ERRORCODE.STACK_SITE_CANNOT_ASSIGN` | `GBT.VALID_FAIL` |  |
| 428 | `TASK_SCHEDULING_PICK_STATION_DATA_NOT_EXIST` | enum |  | `01` | `02` | `LEVEL.ERROR` | `MODULE.MODULE_TASK_SCHEDULING` | `0004` | `ERRORCODE.PICK_STATION_DATA_NOT_EXIST` | `GBT.VALID_FAIL` |  |
| 429 | `TASK_SCHEDULING_TASK_MANAGE_SUB_TASK_CANCEL_FAILED` | enum |  | `01` | `02` | `LEVEL.ERROR` | `MODULE.MODULE_TASK_SCHEDULING` | `0101` | `ERRORCODE.SUB_TASK_CANCEL_FAILED` | `GBT.VALID_FAIL` |  |
| 430 | `TASK_SCHEDULING_TASK_MANAGE_AREA_CODE_IS_EMPTY` | enum |  | `01` | `02` | `LEVEL.ERROR` | `MODULE.MODULE_TASK_SCHEDULING` | `0102` | `ERRORCODE.AREA_CODE_IS_EMPTY` | `GBT.VALID_FAIL` |  |
| 431 | `TASK_SCHEDULING_TASK_MANAGE_AREA_CODE_NOT_EXIST` | enum |  | `01` | `02` | `LEVEL.ERROR` | `MODULE.MODULE_TASK_SCHEDULING` | `0103` | `ERRORCODE.AREA_CODE_NOT_EXIST` | `GBT.VALID_FAIL` |  |
| 432 | `TASK_SCHEDULING_TASK_MANAGE_DATA_COUNT_MORE_LARGE` | enum |  | `01` | `02` | `LEVEL.ERROR` | `MODULE.MODULE_TASK_SCHEDULING` | `0104` | `ERRORCODE.AREA_CODE_NOT_EXIST` | `GBT.VALID_FAIL` |  |
| 433 | `TASK_SCHEDULING_TASK_MANAGE_PROCESS_DEF_NO_EXIST` | enum | 未找到流程定义 | `01` | `07` | `LEVEL.ERROR` | `MODULE.MODULE_TASK_SCHEDULING` | `0105` | `ERRORCODE.PROCESS_DEF_NO_EXIST` | `GBT.VALID_FAIL` |  |
| 434 | `TASK_SCHEDULING_TASK_MANAGE_CANCEL_TASK_LOCK_EXCEPTION` | enum |  | `01` | `02` | `LEVEL.ERROR` | `MODULE.MODULE_TASK_SCHEDULING` | `0106` | `ERRORCODE.CANCEL_TASK_LOCK_EXCEPTION` | `GBT.VALID_FAIL` |  |
| 435 | `TASK_SCHEDULING_TASK_MANAGE_PARAM_NOT_EXISTED` | enum | 参数不存在 | `01` | `02` | `LEVEL.ERROR` | `MODULE.MODULE_TASK_SCHEDULING` | `0107` | `RESULT.TAS_PARAM_NOT_EXISTED` | `GBT.VALID_FAIL` |  |
| 436 | `TASK_SCHEDULING_TASK_MANAGE_TASK_EXISTED` | enum | 参数不存在 | `01` | `11` | `LEVEL.ERROR` | `MODULE.MODULE_TASK_SCHEDULING` | `0108` | `RESULT.TAS_TASK_EXISTED` | `GBT.VALID_FAIL` |  |
| 437 | `TASK_SCHEDULING_BIND_BUSINESS_NOTIFY_ERROR_BIND` | enum | 绑定/解绑成功，通知第三方{0}失败 | `01` | `02` | `LEVEL.ERROR` | `MODULE.MODULE_TASK_SCHEDULING` | `0201` | `ERRORCODE.BUSINESS_NOTIFY_ERROR_BIND` | `GBT.VALID_FAIL` |  |
| 438 | `TASK_SCHEDULING_BIND_CARRIER_STATUS_INFO_NOT_INIT` | enum |  | `01` | `02` | `LEVEL.ERROR` | `MODULE.MODULE_TASK_SCHEDULING` | `0202` | `ERRORCODE.CARRIER_STATUS_INFO_NOT_INIT` | `GBT.VALID_FAIL` |  |
| 439 | `TASK_SCHEDULING_BIND_CARRIER_INFO_NOT_INIT` | enum |  | `01` | `02` | `LEVEL.ERROR` | `MODULE.MODULE_TASK_SCHEDULING` | `0203` | `ERRORCODE.CARRIER_INFO_NOT_INIT` | `GBT.VALID_FAIL` |  |
| 440 | `TASK_SCHEDULING_BIND_SITE_STATUS_INFO_NOT_INIT` | enum |  | `01` | `02` | `LEVEL.ERROR` | `MODULE.MODULE_TASK_SCHEDULING` | `0204` | `ERRORCODE.SITE_STATUS_INFO_NOT_INIT` | `GBT.VALID_FAIL` |  |
| 441 | `TASK_SCHEDULING_BIND_BIN_STATUS_INFO_NOT_INIT` | enum |  | `01` | `02` | `LEVEL.ERROR` | `MODULE.MODULE_TASK_SCHEDULING` | `0205` | `ERRORCODE.BIN_STATUS_INFO_NOT_INIT` | `GBT.VALID_FAIL` |  |
| 442 | `TASK_SCHEDULING_BIND_CARRIER_STATUS_NOT_IDLE_STATE` | enum |  | `01` | `02` | `LEVEL.ERROR` | `MODULE.MODULE_TASK_SCHEDULING` | `0206` | `ERRORCODE.CARRIER_STATUS_NOT_IDLE_STATE` | `GBT.VALID_FAIL` |  |
| 443 | `TASK_SCHEDULING_BIND_SITE_STATUS_IN_LOCK_STATE` | enum |  | `01` | `02` | `LEVEL.ERROR` | `MODULE.MODULE_TASK_SCHEDULING` | `0207` | `ERRORCODE.SITE_STATUS_IN_LOCK_STATE` | `GBT.VALID_FAIL` |  |
| 444 | `TASK_SCHEDULING_BIND_SLOT_LAYER_IN_LOCK_STATE` | enum |  | `01` | `02` | `LEVEL.ERROR` | `MODULE.MODULE_TASK_SCHEDULING` | `0208` | `ERRORCODE.SLOT_LAYER_IN_LOCK_STATE` | `GBT.VALID_FAIL` |  |
| 445 | `TASK_SCHEDULING_BIND_PARAM_NOT_EXISTED` | enum | 参数不存在 | `01` | `02` | `LEVEL.ERROR` | `MODULE.MODULE_TASK_SCHEDULING` | `0209` | `RESULT.TAS_PARAM_NOT_EXISTED` | `GBT.VALID_FAIL` |  |
| 446 | `TASK_SCHEDULING_BIND_TASK_EXISTED` | enum | 参数不存在 | `01` | `11` | `LEVEL.ERROR` | `MODULE.MODULE_TASK_SCHEDULING` | `020a` | `RESULT.TAS_TASK_EXISTED` | `GBT.VALID_FAIL` |  |
| 447 | `TASK_SCHEDULING_WCS_RETURN_EMPTY` | enum |  | `01` | `02` | `LEVEL.ERROR` | `MODULE.MODULE_TASK_SCHEDULING` | `0301` | `ERRORCODE.WCS_RETURN_EMPTY` | `GBT.VALID_FAIL` |  |
| 448 | `TASK_SCHEDULING_WCS_FIND_TASK_STATE_FROM_WCS_FAILED` | enum |  | `01` | `02` | `LEVEL.ERROR` | `MODULE.MODULE_TASK_SCHEDULING` | `0302` | `ERRORCODE.FIND_TASK_STATE_FROM_WCS_FAILED` | `GBT.VALID_FAIL` |  |
| 449 | `TASK_SCHEDULING_WCS_CODE_IS_EMPTY` | enum |  | `01` | `02` | `LEVEL.ERROR` | `MODULE.MODULE_TASK_SCHEDULING` | `0303` | `ERRORCODE.WCS_CODE_IS_EMPTY` | `GBT.VALID_FAIL` |  |
| 450 | `TASK_SCHEDULING_COMMON_PARAM_NOT_EXISTED` | enum | 参数不存在 | `01` | `02` | `LEVEL.ERROR` | `MODULE.MODULE_TASK_SCHEDULING` | `ff00` | `RESULT.TAS_PARAM_NOT_EXISTED` | `GBT.VALID_FAIL` |  |
| 451 | `TASK_EXCEPTION_HANDLE_PARAM_NOT_EXISTED` | enum | 参数不存在 | `01` | `02` | `LEVEL.ERROR` | `MODULE.MODULE_TASK_EXCEPTION_HANDLE` | `0001` | `RESULT.TAS_PARAM_NOT_EXISTED` | `GBT.VALID_FAIL` |  |
| 452 | `STRATEGY_MANAGEMENT_NODE_TREE_SCRIPT_NOT_EXIST` | enum | 节点脚本不存在 | `01` | `02` | `LEVEL.ERROR` | `MODULE.MODULE_STRATEGY_MANAGEMENT` | `0001` | `ERRORCODE.NODE_TREE_SCRIPT_NOT_EXIST` | `GBT.VALID_FAIL` |  |
| 453 | `STRATEGY_MANAGEMENT_NODE_TREE_SCRIPT_BE_EXIST` | enum | 节点脚本已存在 | `01` | `02` | `LEVEL.ERROR` | `MODULE.MODULE_PROCESS_CONFIG` | `0002` | `ERRORCODE.NODE_TREE_SCRIPT_BE_EXIST` | `GBT.VALID_FAIL` |  |
| 454 | `STRATEGY_MANAGEMENT_NODE_TREE_SCRIPT_CAN_NOT_BE_EDIT` | enum | 节点脚本不可编辑 | `01` | `02` | `LEVEL.ERROR` | `MODULE.MODULE_PROCESS_CONFIG` | `0003` | `ERRORCODE.NODE_TREE_SCRIPT_CAN_NOT_BE_EDIT` | `GBT.VALID_FAIL` |  |
| 455 | `STRATEGY_MANAGEMENT_NODE_TREE_SCRIPT_BE_USE` | enum | 节点脚本{0}已被使用 | `01` | `02` | `LEVEL.ERROR` | `MODULE.MODULE_PROCESS_CONFIG` | `0004` | `ERRORCODE.NODE_TREE_SCRIPT_BE_USE` | `GBT.VALID_FAIL` |  |
| 456 | `STRATEGY_MANAGEMENT_NODE_TREE_SCRIPT_CONTENT_LOAD_ERROR` | enum | 节点脚本加载错误 | `01` | `02` | `LEVEL.ERROR` | `MODULE.MODULE_PROCESS_CONFIG` | `0005` | `ERRORCODE.NODE_TREE_SCRIPT_CONTENT_LOAD_ERROR` | `GBT.VALID_FAIL` |  |
| 457 | `STRATEGY_MANAGEMENT_NODE_TREE_SCRIPT_BE_USE_CANT_UPDATE_PROPERTY` | enum | 节点脚本{0}已被使用,不能修改应用范围 | `01` | `02` | `LEVEL.ERROR` | `MODULE.MODULE_PROCESS_CONFIG` | `0006` | `ERRORCODE.NODE_TREE_SCRIPT_BE_USE_CANT_UPDATE_PROPERTY` | `GBT.VALID_FAIL` |  |
| 458 | `STRATEGY_MANAGEMENT_NODE_TREE_SCRIPT_EXIST_DANGEROUS_KEY_WORDS` | enum | 节点脚本{0}已被使用,不能修改应用范围 | `01` | `03` | `LEVEL.ERROR` | `MODULE.MODULE_PROCESS_CONFIG` | `0007` | `ERRORCODE.NODE_TREE_SCRIPT_EXIST_DANGEROUS_KEY_WORDS` | `GBT.VALID_FAIL` |  |
| 459 | `STRATEGY_MANAGEMENT_NODE_TREE_SCRIPT_SYS_ERROR` | enum | 系统异常 | `01` | `03` | `LEVEL.ERROR` | `MODULE.MODULE_PROCESS_CONFIG` | `0008` | `ERRORCODE.SYS_ERROR` | `GBT.VALID_FAIL` |  |
| 460 | `STRATEGY_MANAGEMENT_NODE_TREE_SCRIPT_PROCESS_EXIST_DANGEROUS_KEY_WORDS` | enum | 节点脚本{0}已被使用,不能修改应用范围 | `01` | `03` | `LEVEL.ERROR` | `MODULE.MODULE_PROCESS_CONFIG` | `0009` | `ERRORCODE.NODE_TREE_SCRIPT_PROCESS_EXIST_DANGEROUS_KEY_WORDS` | `GBT.VALID_FAIL` |  |
| 461 | `DATA_SYNC_INCREMENT_PARAM_EMPTY` | enum |  | `01` | `02` | `LEVEL.ERROR` | `MODULE.MODULE_DATA_SYNC` | `0001` | `SYNC_DATA.PARAM_EMPTY` | `GBT.VALID_FAIL` |  |
| 462 | `DATA_SYNC_INCREMENT_DATA_EMPTY` | enum |  | `01` | `02` | `LEVEL.ERROR` | `MODULE.MODULE_DATA_SYNC` | `0002` | `SYNC_DATA.DATA_EMPTY` | `GBT.VALID_FAIL` |  |
| 463 | `DATA_SYNC_INCREMENT_OPERATION_TYPE_NOT_FOUND` | enum |  | `01` | `02` | `LEVEL.ERROR` | `MODULE.MODULE_DATA_SYNC` | `0003` | `SYNC_DATA.OPERATION_TYPE_NOT_FOUND` | `GBT.VALID_FAIL` |  |
| 464 | `DATA_SYNC_INCREMENT_NO_BIN_INFO_FOUND` | enum |  | `01` | `02` | `LEVEL.ERROR` | `MODULE.MODULE_DATA_SYNC` | `0004` | `SYNC_DATA.NO_BIN_INFO_FOUND` | `GBT.VALID_FAIL` |  |
| 465 | `DATA_SYNC_INCREMENT_BIN_IS_LOCK` | enum |  | `01` | `02` | `LEVEL.ERROR` | `MODULE.MODULE_DATA_SYNC` | `0005` | `SYNC_DATA.BIN_IS_LOCK` | `GBT.VALID_FAIL` |  |
| 466 | `DATA_SYNC_INCREMENT_BIN_IS_LOCK_SOURCE` | enum |  | `01` | `02` | `LEVEL.ERROR` | `MODULE.MODULE_DATA_SYNC` | `0006` | `SYNC_DATA.BIN_IS_LOCK_SOURCE` | `GBT.VALID_FAIL` |  |
| 467 | `DATA_SYNC_INCREMENT_BIN_BOUND_TO_CARRIER` | enum |  | `01` | `02` | `LEVEL.ERROR` | `MODULE.MODULE_DATA_SYNC` | `0007` | `SYNC_DATA.BIN_BOUND_TO_CARRIER` | `GBT.VALID_FAIL` |  |
| 468 | `DATA_SYNC_INCREMENT_CARRIER_MOT_IDLE` | enum |  | `01` | `02` | `LEVEL.ERROR` | `MODULE.MODULE_DATA_SYNC` | `0008` | `SYNC_DATA.CARRIER_MOT_IDLE` | `GBT.VALID_FAIL` |  |
| 469 | `DATA_SYNC_INCREMENT_CARRIER_IN_LIFT_STATE` | enum |  | `01` | `02` | `LEVEL.ERROR` | `MODULE.MODULE_DATA_SYNC` | `0009` | `SYNC_DATA.CARRIER_IN_LIFT_STATE` | `GBT.VALID_FAIL` |  |
| 470 | `DATA_SYNC_INCREMENT_CARRIER_ARE_FULL` | enum |  | `01` | `02` | `LEVEL.ERROR` | `MODULE.MODULE_DATA_SYNC` | `000a` | `SYNC_DATA.CARRIER_ARE_FULL` | `GBT.VALID_FAIL` |  |
| 471 | `DATA_SYNC_INCREMENT_CARRIER_LOCK_SOURCE_EXIST` | enum |  | `01` | `02` | `LEVEL.ERROR` | `MODULE.MODULE_DATA_SYNC` | `000b` | `SYNC_DATA.CARRIER_LOCK_SOURCE_EXIST` | `GBT.VALID_FAIL` |  |
| 472 | `DATA_SYNC_INCREMENT_CARRIER_IS_BOUND` | enum |  | `01` | `02` | `LEVEL.ERROR` | `MODULE.MODULE_DATA_SYNC` | `000c` | `SYNC_DATA.CARRIER_IS_BOUND` | `GBT.VALID_FAIL` |  |
| 473 | `DATA_SYNC_INCREMENT_NO_SITE_INFO_FOUND` | enum |  | `01` | `02` | `LEVEL.ERROR` | `MODULE.MODULE_DATA_SYNC` | `000d` | `SYNC_DATA.NO_SITE_INFO_FOUND` | `GBT.VALID_FAIL` |  |
| 474 | `DATA_SYNC_INCREMENT_NO_CARRIER_INFO_FOUND` | enum |  | `01` | `02` | `LEVEL.ERROR` | `MODULE.MODULE_DATA_SYNC` | `000e` | `SYNC_DATA.NO_CARRIER_INFO_FOUND` | `GBT.VALID_FAIL` |  |
| 475 | `DATA_SYNC_INCREMENT_SITE_IS_LOCK` | enum |  | `01` | `02` | `LEVEL.ERROR` | `MODULE.MODULE_DATA_SYNC` | `000f` | `SYNC_DATA.SITE_IS_LOCK` | `GBT.VALID_FAIL` |  |
| 476 | `DATA_SYNC_INCREMENT_SITE_IS_LOCK_SOURCE` | enum |  | `01` | `02` | `LEVEL.ERROR` | `MODULE.MODULE_DATA_SYNC` | `0010` | `SYNC_DATA.SITE_IS_LOCK_SOURCE` | `GBT.VALID_FAIL` |  |
| 477 | `DATA_SYNC_INCREMENT_SITE_HAS_CARRIER` | enum |  | `01` | `02` | `LEVEL.ERROR` | `MODULE.MODULE_DATA_SYNC` | `0011` | `SYNC_DATA.SITE_HAS_CARRIER` | `GBT.VALID_FAIL` |  |
| 478 | `DATA_SYNC_INCREMENT_SITE_HAS_TASK` | enum |  | `01` | `02` | `LEVEL.ERROR` | `MODULE.MODULE_DATA_SYNC` | `0012` | `SYNC_DATA.SITE_HAS_TASK` | `GBT.VALID_FAIL` |  |
| 479 | `DATA_SYNC_INCREMENT_SITE_BOUND_TO_CARRIER` | enum |  | `01` | `02` | `LEVEL.ERROR` | `MODULE.MODULE_DATA_SYNC` | `0013` | `SYNC_DATA.SITE_BOUND_TO_CARRIER` | `GBT.VALID_FAIL` |  |
| 480 | `DATA_SYNC_INCREMENT_STACK_LOCK_SOURCE_EXIST` | enum |  | `01` | `02` | `LEVEL.ERROR` | `MODULE.MODULE_DATA_SYNC` | `0014` | `SYNC_DATA.STACK_LOCK_SOURCE_EXIST` | `GBT.VALID_FAIL` |  |
| 481 | `DATA_SYNC_INCREMENT_STACK_CARRIER_EXIST` | enum |  | `01` | `02` | `LEVEL.ERROR` | `MODULE.MODULE_DATA_SYNC` | `0015` | `SYNC_DATA.STACK_CARRIER_EXIST` | `GBT.VALID_FAIL` |  |
| 482 | `DATA_SYNC_INCREMENT_LIFT_HAS_TASK` | enum |  | `01` | `02` | `LEVEL.ERROR` | `MODULE.MODULE_DATA_SYNC` | `0016` | `SYNC_DATA.LIFT_HAS_TASK` | `GBT.VALID_FAIL` |  |
| 483 | `DATA_SYNC_INCREMENT_BIN_HAS_TASK` | enum |  | `01` | `02` | `LEVEL.ERROR` | `MODULE.MODULE_DATA_SYNC` | `0017` | `SYNC_DATA.BIN_HAS_TASK` | `GBT.VALID_FAIL` |  |
| 484 | `DATA_SYNC_INCREMENT_BIN_HAS_CARRIER` | enum |  | `01` | `02` | `LEVEL.ERROR` | `MODULE.MODULE_DATA_SYNC` | `0018` | `SYNC_DATA.BIN_HAS_CARRIER` | `GBT.VALID_FAIL` |  |
| 485 | `DATA_SYNC_INCREMENT_ALLOC_WALL_HAS_TASK` | enum |  | `01` | `02` | `LEVEL.ERROR` | `MODULE.MODULE_DATA_SYNC` | `0019` | `SYNC_DATA.ALLOC_WALL_HAS_TASK` | `GBT.VALID_FAIL` |  |
| 486 | `DATA_SYNC_INCREMENT_SITE_CODE_TRANSLATION_UPDATE_ERROR` | enum |  | `01` | `02` | `LEVEL.ERROR` | `MODULE.MODULE_DATA_SYNC` | `001a` | `SYNC_DATA.SITE_CODE_TRANSLATION_UPDATE_ERROR` | `GBT.VALID_FAIL` |  |
| 487 | `DATA_SYNC_INCREMENT_SITE_CODE_UPDATE_ERROR` | enum |  | `01` | `02` | `LEVEL.ERROR` | `MODULE.MODULE_DATA_SYNC` | `001b` | `SYNC_DATA.SITE_CODE_UPDATE_ERROR` | `GBT.VALID_FAIL` |  |
| 488 | `DATA_SYNC_INCREMENT_CAPACITY_CHANGE_ERROR` | enum |  | `01` | `02` | `LEVEL.ERROR` | `MODULE.MODULE_DATA_SYNC` | `001c` | `SYNC_DATA.CAPACITY_CHANGE_ERROR` | `GBT.VALID_FAIL` |  |
| 489 | `DATA_SYNC_INCREMENT_CARRIER_TYPE_HAS_BIND` | enum |  | `01` | `02` | `LEVEL.ERROR` | `MODULE.MODULE_DATA_SYNC` | `001d` | `SYNC_DATA.CARRIER_TYPE_HAS_BIND` | `GBT.VALID_FAIL` |  |
| 490 | `DATA_SYNC_INCREMENT_CROSS_FLOOR_TASK_EXIST` | enum |  | `01` | `02` | `LEVEL.ERROR` | `MODULE.MODULE_DATA_SYNC` | `001e` | `SYNC_DATA.CROSS_FLOOR_TASK_EXIST` | `GBT.VALID_FAIL` |  |
| 491 | `DATA_SYNC_INCREMENT_SITE_RELATION_SITE_HAS_TASK_OR_HAS_CARRIER` | enum |  | `01` | `02` | `LEVEL.ERROR` | `MODULE.MODULE_DATA_SYNC` | `001f` | `SYNC_DATA.SITE_RELATION_SITE_HAS_TASK_OR_HAS_CARRIER` | `GBT.VALID_FAIL` |  |
| 492 | `DATA_SYNC_AUTH_COMMON_NAME_BE_EXIST` | enum | 名称已存在 | `01` | `02` | `LEVEL.ERROR` | `MODULE.MODULE_DATA_SYNC` | `0101` | `ERRORCODE.COMMON_NAME_EXIST` | `GBT.VALID_FAIL` |  |
| 493 | `DATA_SYNC_AUTH_COMMON_CODE_BE_EXIST` | enum | 编号已存在 | `01` | `02` | `LEVEL.ERROR` | `MODULE.MODULE_DATA_SYNC` | `0102` | `ERRORCODE.COMMON_CODE_EXIST` | `GBT.VALID_FAIL` |  |
| 494 | `DATA_SYNC_CLIENT_PARAM_NOT_EXISTED` | enum |  | `01` | `02` | `LEVEL.ERROR` | `MODULE.MODULE_DATA_SYNC` | `0201` | `RESULT.TAS_PARAM_NOT_EXISTED` | `GBT.VALID_FAIL` |  |
| 495 | `PLUGIN_SDK_PLUGIN_HAS_NODE_USE_SCRIPT` | enum | 节点:{0}中使用了该插件的策略脚本 | `01` | `02` | `LEVEL.ERROR` | `MODULE.MODULE_PLUGIN_SDK` | `0001` | `ERRORCODE.PLUGIN_HAS_NODE_USE_SCRIPT` | `GBT.VALID_FAIL` |  |
| 496 | `PLUGIN_SDK_PLUGIN_HAS_PROCESS_USE_BEAN` | enum | 任务流程中使用了该插件:{0} | `01` | `02` | `LEVEL.ERROR` | `MODULE.MODULE_PLUGIN_SDK` | `0002` | `ERRORCODE.PLUGIN_HAS_PROCESS_USE_BEAN` | `GBT.VALID_FAIL` |  |
| 497 | `PLUGIN_SDK_PLUGIN_FILE_INVALID` | enum | 无效插件,插件未包含任务类,请检查插件文件格式和内容 | `01` | `02` | `LEVEL.ERROR` | `MODULE.MODULE_PLUGIN_SDK` | `0003` | `ERRORCODE.PLUGIN_FILE_INVALID` | `GBT.VALID_FAIL` |  |
| 498 | `PLUGIN_SDK_SYS_ERROR` | enum | 系统异常 | `01` | `20` | `LEVEL.ERROR` | `MODULE.MODULE_PLUGIN_SDK` | `0004` | `ERRORCODE.SYS_ERROR` | `GBT.VALID_FAIL` |  |
| 499 | `PLUGIN_SDK_PARAM_NOT_EXISTED` | enum |  | `01` | `02` | `LEVEL.ERROR` | `MODULE.MODULE_PLUGIN_SDK` | `0005` | `RESULT.TAS_PARAM_NOT_EXISTED` | `GBT.VALID_FAIL` |  |

<a id="opensdktasunifyerrorcode-gbt"></a>
### OpenSdkTasUnifyErrorCode.GBT

| # | 字段名 | 类型 | 说明 | 值 |
| --- | --- | --- | --- | --- |
| 1 | `VALID_FAIL` | String |  | `Err_DataValidationFailed` |
| 2 | `ERROR_UNKNOWN` | String |  | `Err_Internal` |
| 3 | `TASK_NOT_START` | String |  | `Err_TaskNotStart` |
| 4 | `ROBOT_GROUPS_NOT_MATCH` | String |  | `Err_RobotGroupsNotMatch` |
| 5 | `ROBOT_CODE_NOT_MATCH` | String |  | `Err_RobotCodeNotMatch` |
| 6 | `REQUEST_DUPLICATE` | String |  | `Err_RequestDuplicate` |
| 7 | `TASK_FINISHED` | String |  | `Err_TaskFinished` |
| 8 | `TASK_INIT` | String |  | `Err_TaskInit` |
| 9 | `TASK_TYPE_NOT_SUPPORT` | String |  | `Err_TaskTypeNotSupport` |
| 10 | `TASK_CANCEL_REJECT` | String |  | `Err_TaskCancelReject` |
| 11 | `TIME_MACHINE_REQUIRED` | String |  | `Err_TimeMachineRequired` |
| 12 | `AMR_TYPE_NOT_MATCH` | String |  | `Err_AMRTypeNotMatch` |
| 13 | `SOFT_CANCEL_RETURN_TASK_TYPE_EMPTY` | String |  | `Err_SoftCancelReturnTaskTypeEmpty` |
| 14 | `TASK_NOT_FOUND` | String |  | `Err_TaskNotFound` |
| 15 | `SUCCESS` | String |  | `SUCCESS` |

<a id="opensdktasunifyerrorcode-module"></a>
### OpenSdkTasUnifyErrorCode.MODULE

| # | 字段名 | 类型 | 说明 | 值 |
| --- | --- | --- | --- | --- |
| 1 | `MODULE_SYS_START` | String | 系统启动 | `01` |
| 2 | `MODULE_DB` | String | 数据库 | `02` |
| 3 | `MODULE_REDIS` | String | redis | `03` |
| 4 | `MODULE_RABBIT_MQ` | String | rabbitmq | `04` |
| 5 | `MODULE_MQTT` | String | mqtt | `05` |
| 6 | `MODULE_MINIO` | String | minio | `06` |
| 7 | `MODULE_UPGRADE` | String | 组件升级 | `07` |
| 8 | `MODULE_INTERFACE_VALIDATION` | String | 接口校验 | `08` |
| 9 | `MODULE_SUB_SCENE` | String | 子场景 | `09` |
| 10 | `MODULE_AMR_CONTROL` | String | amr控制 | `0a` |
| 11 | `MODULE_APPLY_RESOURCE` | String | 申请资源 | `0b` |
| 12 | `MODULE_EQP` | String | 外设 | `0c` |
| 13 | `MODULE_SUB_PROCESS` | String | 子流程 | `0d` |
| 14 | `MODULE_EVENT` | String | 事件 | `0e` |
| 15 | `MODULE_MESSAGE` | String | 消息 | `0f` |
| 16 | `MODULE_JUDGE` | String | 逻辑判断 | `10` |
| 17 | `MODULE_UTIL` | String | 工具节点 | `11` |
| 18 | `MODULE_RESOURCE_QUEUING` | String | 资源排队 | `12` |
| 19 | `MODULE_PROCESS_CONFIG` | String | 流程配置 | `13` |
| 20 | `MODULE_MODEL` | String | 模型参数 | `14` |
| 21 | `MODULE_MESSAGE_EXCEPTION_HANDLE` | String | 消息异常处理 | `15` |
| 22 | `MODULE_CONTROL_INTERVENTION` | String | 控制干预 | `16` |
| 23 | `MODULE_TASK_SCHEDULING` | String | 任务调度 | `17` |
| 24 | `MODULE_TASK_EXCEPTION_HANDLE` | String | 任务异常处理 | `18` |
| 25 | `MODULE_SCHEDULED_TASK` | String | 定时任务 | `19` |
| 26 | `MODULE_SCRIPT_MANAGEMENT` | String | 脚本管理 | `1a` |
| 27 | `MODULE_STRATEGY_MANAGEMENT` | String | 策略管理 | `1b` |
| 28 | `MODULE_HISTORICAL_DATA` | String | 历史数据 | `1c` |
| 29 | `MODULE_PROCESS_DEBUG` | String | 流程调试 | `1d` |
| 30 | `MODULE_DATA_SYNC` | String | 数据同步 | `1e` |
| 31 | `MODULE_STATISTICS_PUSH` | String | 统计数据推送 | `1f` |
| 32 | `MODULE_SYS_DETECT` | String | 系统参数 | `20` |
| 33 | `MODULE_FLOW_PATH` | String | 动线 | `21` |
| 34 | `MODULE_PLUGIN_SDK` | String | 插件和sdk | `22` |

<a id="opensdktrafficlightoperateenum"></a>
## OpenSdkTrafficLightOperateEnum

| # | 字段名 | 类型 | 说明 | `model` | `status` |
| --- | --- | --- | --- | --- | --- |
| 1 | `Green` | enum |  | `green` | `0` |
| 2 | `Red` | enum |  | `red` | `1` |
| 3 | `Yellow` | enum |  | `yellow` | `2` |

<a id="opensdkwhetherenum"></a>
## OpenSdkWhetherEnum

基线类：`robot.glory.tas.common.enums.WhetherEnum`

| # | 字段名 | 类型 | 说明 | `value` |
| --- | --- | --- | --- | --- |
| 1 | `ZERO` | enum | 公用0,1 | `0` |
| 2 | `ONE` | enum | 公用0,1 | `1` |

<a id="opensdkzonebanishenum"></a>
## OpenSdkZoneBanishEnum

基线类：`robot.glory.tas.frame.model.robot.msg.gbt.zone.enums.ZoneBanishEnum`

| # | 字段名 | 类型 | 说明 | `value` | `operation` |
| --- | --- | --- | --- | --- | --- |
| 1 | `BANISH` | enum | 驱离 | `BANISH` | `1` |
| 2 | `RUN` | enum | 恢复 | `RUN` | `0` |

<a id="opensdkzoneblockadeenum"></a>
## OpenSdkZoneBlockadeEnum

基线类：`robot.glory.tas.frame.model.robot.msg.gbt.zone.enums.ZoneBlockadeEnum`

| # | 字段名 | 类型 | 说明 | `value` | `operation` |
| --- | --- | --- | --- | --- | --- |
| 1 | `BLOCKADE` | enum | 封锁 | `BLOCKADE` | `1` |
| 2 | `OPENUP` | enum | 解锁 | `OPENUP` | `0` |
