---
title: "常量类"
section: "基线类封装"
type: category
source: "https://192.168.6.21/web/rcs/docs/sdk/#常量类"
items: ["OpenSdkCmsConstants", "OpenSdkCmsConstants.ServerTypeCode", "OpenSdkCmsConstants.ServerSyncConstants", "OpenSdkCmsConstants.ConnectionTestType", "OpenSdkCmsConstants.DbType", "OpenSdkCmsConstants.OracleConnectionType", "OpenSdkCmsConstants.RestartType", "OpenSdkCmsConstants.AESKey", "OpenSdkCmsConstants.RcsCollectStatus", "OpenSdkCmsConstants.SyncStatus", "OpenSdkCmsConstants.SyncMode", "OpenSdkCmsConstants.OperType", "OpenSdkCmsConstants.BeeperConstants", "OpenSdkCmsConstants.CarrierCrossBeamAngel", "OpenSdkCmsConstants.SiteFieldExtName", "OpenSdkCmsConstants.AmrFieldExtName", "OpenSdkCmsConstants.DefaultServerType", "OpenSdkCmsConstants.RouteInfoType", "OpenSdkCmsConstants.MapElementType", "OpenSdkCmsConstants.DictGlobalLimit", "OpenSdkCmsConstants.SysParam", "OpenSdkCmsConstants.LICENSE_SALE_ITEM", "OpenSdkCmsConstants.CTU_CTRL_AREA_MODE", "OpenSdkCmsConstants.CTU_CTRL_AREA_SUBTYPE", "OpenSdkCmsConstants.TASK_STATUS", "OpenSdkCmsConstants.AMR_DOCKING_DATA_TYPE", "OpenSdkCmsConstants.BIN_CHECK_STATUS", "OpenSdkCmsConstants.MAP_ARG_CODE", "OpenSdkCmsConstants.ManualMaintain", "OpenSdkCmsConstants.ALARM_CLASSIFICATION", "OpenSdkCmsConstants.MapArguments", "OpenSdkCmsConstants.STRATEGY_TYPE", "OpenSdkCmsConstants.NETWORK_ACCESS", "OpenSdkCmsConstants.ROUTE_LABLE", "OpenSdkCmsConstants.MQTT_TOPIC", "OpenSdkCmsConstants.SHUT_DOWN_MODE", "OpenSdkCmsConstants.ShutdownStrategyExecutionResult", "OpenSdkCmsConstants.SpiType", "OpenSdkTasBaseConstants", "OpenSdkTasBaseConstants.RCS_MSG_RCV_REQ_TYPE", "OpenSdkTasBaseConstants.THIRD_MSG_RCV_REQ_TYPE", "OpenSdkTasBaseConstants.RCS_MSG_SEND_RSP_TYPE", "OpenSdkTasBaseConstants.DATA_TYPE", "OpenSdkTasBaseConstants.BIND_TYPE", "OpenSdkTasBaseConstants.ScriptLangType", "OpenSdkTasBaseConstants.ActionType", "OpenSdkTasBaseConstants.CancelFromType", "OpenSdkTasBaseConstants.CtuDockTaskStage", "OpenSdkTasBaseConstants.ANALYSE", "OpenSdkTasBaseConstants.ExtraValues", "OpenSdkTasBaseConstants.ThirdEqpt", "OpenSdkTasBaseConstants.BusinessNotifyTopic", "OpenSdkTasBaseConstants.ProcessDefinitionType", "OpenSdkTasBaseContext"]
tags: ["常量类"]
---

<a id="常量类"></a>
# 常量类

> 分区: 基线类封装 · 条目: 54 · 原页锚点: `常量类`

## 目录

| 条目 | 说明 |
| --- | --- |
| [`OpenSdkCmsConstants`](#opensdkcmsconstants) | 基线类：robot.glory.cms.constant.CmsConstants |
| [↳ `OpenSdkCmsConstants.ServerTypeCode`](#opensdkcmsconstants-servertypecode) | 服务器类型 |
| [↳ `OpenSdkCmsConstants.ServerSyncConstants`](#opensdkcmsconstants-serversyncconstants) | 服务类型需要同步数据的基础常量 |
| [↳ `OpenSdkCmsConstants.ConnectionTestType`](#opensdkcmsconstants-connectiontesttype) | 连接测试类型 |
| [↳ `OpenSdkCmsConstants.DbType`](#opensdkcmsconstants-dbtype) | 数据库类型 |
| [↳ `OpenSdkCmsConstants.OracleConnectionType`](#opensdkcmsconstants-oracleconnectiontype) | Oracle数据库连接类型 |
| [↳ `OpenSdkCmsConstants.RestartType`](#opensdkcmsconstants-restarttype) | 是否需要重启 |
| [↳ `OpenSdkCmsConstants.AESKey`](#opensdkcmsconstants-aeskey) | 密钥配置常量 |
| [↳ `OpenSdkCmsConstants.RcsCollectStatus`](#opensdkcmsconstants-rcscollectstatus) | rcs服务是否开启信息采集 |
| [↳ `OpenSdkCmsConstants.SyncStatus`](#opensdkcmsconstants-syncstatus) | 数据同步状态 |
| [↳ `OpenSdkCmsConstants.SyncMode`](#opensdkcmsconstants-syncmode) | 字段2个: RABBIT_MQ, REST |
| [↳ `OpenSdkCmsConstants.OperType`](#opensdkcmsconstants-opertype) | 操作类型 |
| [↳ `OpenSdkCmsConstants.BeeperConstants`](#opensdkcmsconstants-beeperconstants) | 字段1个: DEV_PORT |
| [↳ `OpenSdkCmsConstants.CarrierCrossBeamAngel`](#opensdkcmsconstants-carriercrossbeamangel) | 字段4个: ANGEL_0, ANGEL_N90, ANGEL_180, ANGEL_90 |
| [↳ `OpenSdkCmsConstants.SiteFieldExtName`](#opensdkcmsconstants-sitefieldextname) | 站点扩展字段名 |
| [↳ `OpenSdkCmsConstants.AmrFieldExtName`](#opensdkcmsconstants-amrfieldextname) | 字段1个: CTU_MECH_CARRY |
| [↳ `OpenSdkCmsConstants.DefaultServerType`](#opensdkcmsconstants-defaultservertype) | 历史数据保留数量 |
| [↳ `OpenSdkCmsConstants.RouteInfoType`](#opensdkcmsconstants-routeinfotype) | 路径类型 |
| [↳ `OpenSdkCmsConstants.MapElementType`](#opensdkcmsconstants-mapelementtype) | 地图元素类型 |
| [↳ `OpenSdkCmsConstants.DictGlobalLimit`](#opensdkcmsconstants-dictgloballimit) | 数据字典中配置的全局限制 |
| [↳ `OpenSdkCmsConstants.SysParam`](#opensdkcmsconstants-sysparam) | 系统参数编号 |
| [↳ `OpenSdkCmsConstants.LICENSE_SALE_ITEM`](#opensdkcmsconstants-license-sale-item) | 路径类型 |
| [↳ `OpenSdkCmsConstants.CTU_CTRL_AREA_MODE`](#opensdkcmsconstants-ctu-ctrl-area-mode) | 车数管控区 控制模式：0.最大作业车数，1.最大途径车数；2.两者皆有 |
| [↳ `OpenSdkCmsConstants.CTU_CTRL_AREA_SUBTYPE`](#opensdkcmsconstants-ctu-ctrl-area-subtype) | 车数管控区 功能：2:车数控制 3:优先作业 4:车数控制、优先作业(兼有) |
| [↳ `OpenSdkCmsConstants.TASK_STATUS`](#opensdkcmsconstants-task-status) | 热力图任务状态 |
| [↳ `OpenSdkCmsConstants.AMR_DOCKING_DATA_TYPE`](#opensdkcmsconstants-amr-docking-data-type) | AMR对接数据类型 |
| [↳ `OpenSdkCmsConstants.BIN_CHECK_STATUS`](#opensdkcmsconstants-bin-check-status) | 仓位校验状态 |
| [↳ `OpenSdkCmsConstants.MAP_ARG_CODE`](#opensdkcmsconstants-map-arg-code) | 地图参数 |
| [↳ `OpenSdkCmsConstants.ManualMaintain`](#opensdkcmsconstants-manualmaintain) | 手动维保数据字段节点 |
| [↳ `OpenSdkCmsConstants.ALARM_CLASSIFICATION`](#opensdkcmsconstants-alarm-classification) | 字段3个: FAULT, JOURNAL, ALARM |
| [↳ `OpenSdkCmsConstants.MapArguments`](#opensdkcmsconstants-maparguments) | 字段1个: AMRCATEGORY_FOR_AMR_NUM_CTL_AREA |
| [↳ `OpenSdkCmsConstants.STRATEGY_TYPE`](#opensdkcmsconstants-strategy-type) | 策略类型 |
| [↳ `OpenSdkCmsConstants.NETWORK_ACCESS`](#opensdkcmsconstants-network-access) | AMR网络接入方式 |
| [↳ `OpenSdkCmsConstants.ROUTE_LABLE`](#opensdkcmsconstants-route-lable) | routeLable固定类型 |
| [↳ `OpenSdkCmsConstants.MQTT_TOPIC`](#opensdkcmsconstants-mqtt-topic) | 对应slamMapVersion的dataType常量 * |
| [↳ `OpenSdkCmsConstants.SHUT_DOWN_MODE`](#opensdkcmsconstants-shut-down-mode) | 关机模式(0-收工后关机,2-立即关机) |
| [↳ `OpenSdkCmsConstants.ShutdownStrategyExecutionResult`](#opensdkcmsconstants-shutdownstrategyexecutionresult) | 执行结果 |
| [↳ `OpenSdkCmsConstants.SpiType`](#opensdkcmsconstants-spitype) | 字段16个: POD_EXPORT, POD_IMPORT, BOX_EXPORT, BOX_IMPORT, SITE_EXPORT, SITE_IMPORT, BIN_EXPORT, BIN_IMP… |
| [`OpenSdkTasBaseConstants`](#opensdktasbaseconstants) | 基线类：robot.glory.tas.common.constant.TasBaseConstants |
| [↳ `OpenSdkTasBaseConstants.RCS_MSG_RCV_REQ_TYPE`](#opensdktasbaseconstants-rcs-msg-rcv-req-type) | RCS上报消息请求类型 |
| [↳ `OpenSdkTasBaseConstants.THIRD_MSG_RCV_REQ_TYPE`](#opensdktasbaseconstants-third-msg-rcv-req-type) | 第三方上报消息请求类型 |
| [↳ `OpenSdkTasBaseConstants.RCS_MSG_SEND_RSP_TYPE`](#opensdktasbaseconstants-rcs-msg-send-rsp-type) | 发送RCS消息请求类型 |
| [↳ `OpenSdkTasBaseConstants.DATA_TYPE`](#opensdktasbaseconstants-data-type) | 数据类型 |
| [↳ `OpenSdkTasBaseConstants.BIND_TYPE`](#opensdktasbaseconstants-bind-type) | 字段2个: UNBIND, BIND |
| [↳ `OpenSdkTasBaseConstants.ScriptLangType`](#opensdktasbaseconstants-scriptlangtype) | 字段1个: GROOVY |
| [↳ `OpenSdkTasBaseConstants.ActionType`](#opensdktasbaseconstants-actiontype) | 字段4个: MOVE, LIFT, TRANSPORT, DOWN |
| [↳ `OpenSdkTasBaseConstants.CancelFromType`](#opensdktasbaseconstants-cancelfromtype) | 字段2个: SUBTASK, ORDER |
| [↳ `OpenSdkTasBaseConstants.CtuDockTaskStage`](#opensdktasbaseconstants-ctudocktaskstage) | 字段2个: Take, Put |
| [↳ `OpenSdkTasBaseConstants.ANALYSE`](#opensdktasbaseconstants-analyse) | 字段5个: CARRIER, SITE, BIN, STACK, LINK |
| [↳ `OpenSdkTasBaseConstants.ExtraValues`](#opensdktasbaseconstants-extravalues) | 字段2个: ROLL_INFO, MULTI_DST_OPT |
| [↳ `OpenSdkTasBaseConstants.ThirdEqpt`](#opensdktasbaseconstants-thirdeqpt) | 第三方外设通知路径 |
| [↳ `OpenSdkTasBaseConstants.BusinessNotifyTopic`](#opensdktasbaseconstants-businessnotifytopic) | 字段7个: AMR_ALARM, TASK_ALARM, CLEAR_CARRIER, ZONE_BANISH, ZONE_HOMING, WORKSTATION_CHECK_CARRIER, ZON… |
| [↳ `OpenSdkTasBaseConstants.ProcessDefinitionType`](#opensdktasbaseconstants-processdefinitiontype) | 字段4个: SUB_SCENE, SUBPROCESS, TEMPLATE, WMS_TEMPLATE |
| [`OpenSdkTasBaseContext`](#opensdktasbasecontext) | 基线类：robot.glory.tas.common.constant.TasBaseContext |

<a id="opensdkcmsconstants"></a>
## OpenSdkCmsConstants

基线类：`robot.glory.cms.constant.CmsConstants`

| 项目 | 内容 |
| --- | --- |
| 字段总数 | 527 |
| 继承来源 | `CmsConstants` |

| # | 字段名 | 类型 | 说明 | 值 |
| --- | --- | --- | --- | --- |
| 1 | `SYS_CODE` | String | 系统代号 | `rcs` |
| 2 | `STATUS_ENABLE` | int | 状态 1启用 0禁用 2锁定 | `1` |
| 3 | `STATUS_DISABLE` | int | 状态 1启用 0禁用 2锁定 | `0` |
| 4 | `STATUS_LOCK` | int | 状态 1启用 0禁用 2锁定 | `2` |
| 5 | `STATUS_PUT_PROHIBITED` | int | 状态 2来程禁用 3返程禁用 4收工（禁用来程，但是已经背起的货物能继续来送） | `2` |
| 6 | `STATUS_GET_PROHIBITED` | int | 状态 2来程禁用 3返程禁用 4收工（禁用来程，但是已经背起的货物能继续来送） | `3` |
| 7 | `STATUS_STATION_COMPLETE` | int | 状态 2来程禁用 3返程禁用 4收工（禁用来程，但是已经背起的货物能继续来送） | `4` |
| 8 | `DEFAULT_YES` | int | 属性 1默认 0自定义 | `1` |
| 9 | `DEFAULT_NO` | int | 属性 1默认 0自定义 | `0` |
| 10 | `ABNORMAL_YES` | int | 属性 1默认 0自定义 | `1` |
| 11 | `ABNORMAL_NO` | int | 属性 1默认 0自定义 | `0` |
| 12 | `NORMAL_YES` | int | yes--1 | `1` |
| 13 | `NORMAL_YES_STR` | String | yes--1 | `1` |
| 14 | `NORMAL_NO` | int | yes--1 | `0` |
| 15 | `NORMAL_NO_STR` | String | yes--1 | `0` |
| 16 | `BATTERY_TYPE_AMR` | String | 电池类型 0设备 1换电站 | `0` |
| 17 | `BATTERY_TYPE_EXCHANGE_STATION` | String | 电池类型 0设备 1换电站 | `1` |
| 18 | `AMR_STATUS_TYPE_AMR` | String | AMR状态类型 1-小车状态 2-任务状态 3-无线充电状态 4-使能状态 | `1` |
| 19 | `AMR_STATUS_TYPE_TASK` | String | AMR状态类型 1-小车状态 2-任务状态 3-无线充电状态 4-使能状态 | `2` |
| 20 | `AMR_STATUS_TYPE_WIRELESS` | String | AMR状态类型 1-小车状态 2-任务状态 3-无线充电状态 4-使能状态 | `3` |
| 21 | `AMR_STATUS_TYPE_CONTROL` | String | AMR状态类型 1-小车状态 2-任务状态 3-无线充电状态 4-使能状态 | `4` |
| 22 | `SWITCH_STATUS_YES` | String | 开关状态 | `1` |
| 23 | `SWITCH_STATUS_NO` | String | 开关状态 | `0` |
| 24 | `AMR_REMOVE_YES` | int | 设备排除状态 排除 | `2` |
| 25 | `AMR_REMOVE_NO` | int | 设备排除状态 正常(设备初始状态) | `1` |
| 26 | `NAV_QR` | String | 小车导航类型 二维码 | `0` |
| 27 | `NAV_SLAM` | String | 小车导航类型 激光 | `1` |
| 28 | `NAV_TEXTURE` | String | 小车导航类型 纹理 | `2` |
| 29 | `DIR_TYPE_ALL_YES` | String | 是否全向 | `1` |
| 30 | `DIR_TYPE_ALL_NO` | String | 是否全向 | `0` |
| 31 | `AMR_TYPE_LIFT` | String | AMR系列 潜伏系列 | `10` |
| 32 | `AMR_TYPE_ROLL` | String | AMR系列 移载系列 | `20` |
| 33 | `AMR_TYPE_FORK` | String | AMR系列 叉取系列 | `30` |
| 34 | `AMR_TYPE_CTU` | String | AMR系列 CTU系列 | `40` |
| 35 | `AMR_TYPE_HEAVY` | String | AMR系列 重载系列 | `50` |
| 36 | `AMR_TYPE_TRACTION` | String | AMR系列 牵引系列 | `60` |
| 37 | `AMR_TYPE_CGR` | String | AMR系列 洗地系列 | `70` |
| 38 | `AMR_TYPE_STACKING_FORK` | String | AMR系列 堆高叉车 | `33` |
| 39 | `AMR_TYPE_MOVING_FORK` | String | AMR系列 搬运叉车 | `34` |
| 40 | `AMR_TYPE_LMR_SCRIPT` | String | AMR系列 潜伏客制车系列 | `80` |
| 41 | `AMR_TYPE_CODE_LIFT` | String | 潜伏系列 | `LMR` |
| 42 | `AMR_TYPE_CODE_ROLL` | String | 移载系列 | `CMR` |
| 43 | `AMR_TYPE_CODE_FORK` | String | 叉取系列 | `FMR` |
| 44 | `AMR_TYPE_CODE_CTU` | String | CTU系列 | `CTU` |
| 45 | `AMR_TYPE_CODE_HEAVY` | String | 重载系列 | `HMR` |
| 46 | `AMR_TYPE_CODE_TRACTION` | String | 重载系列 | `TMR` |
| 47 | `AMR_TYPE_CODE_STU` | String | STU系列 | `STU` |
| 48 | `AMR_TYPE_CODE_CGR` | String | 洗地系列 | `CGR` |
| 49 | `LMR_SUB_CATEGORY_Q1P` | String | AMR系列编号 | `Q1P` |
| 50 | `CARRIER_TYPE_POD` | String | 正常货架 | `POD` |
| 51 | `CARRIER_TYPE_T_POD` | String | T型货架 | `TPOD` |
| 52 | `CARRIER_TYPE_L_POD` | String | L型货架 | `LPOD` |
| 53 | `CARRIER_TYPE_PALLET` | String | 托盘/栈板 | `PALLET` |
| 54 | `CARRIER_TYPE_BOX` | String | 料箱 | `BOX` |
| 55 | `CARRIER_TYPE_FORK` | String | 料箱 | `FORK` |
| 56 | `CARRIER_TYPE_MAT` | String | 载具种类 | `MAT` |
| 57 | `CARRIER_TYPE_DRAG` | String | 牵引车(预留) | `DRAG` |
| 58 | `SEPARATOR_DEFAULT` | String | 默认分割符 | `,` |
| 59 | `STR_NEXTLINE` | String | 默认分割符 | `\r\n` |
| 60 | `WRITTEN_DEFAULT` | Integer | 是否可修改 可修改 | `1` |
| 61 | `DISPLAY_TRUE` | Integer | 是否展示 | `1` |
| 62 | `DISPLAY_FALSE` | Integer | 是否展示 | `0` |
| 63 | `EXIST_TRUE` | String | 是否存在 | `1` |
| 64 | `FIELD_TYPE_TEXT` | String | 输入类型 文本输入框 | `text` |
| 65 | `FIELD_TYPE_DATE` | String | 输入类型 时间选择框 | `date` |
| 66 | `FIELD_TYPE_SELECTBOX` | String | 输入类型 下拉框 | `selectBox` |
| 67 | `FIELD_TYPE_CHECKBOX` | String | 输入类型 开关 | `checkBox` |
| 68 | `STACK_INOUT_TYPE_FIFO` | String | 巷道进出方式 | `0` |
| 69 | `STACK_INOUT_TYPE_FILO` | String | 巷道进出方式 | `1` |
| 70 | `CARRIER_INFO_NO_BODY` | String | 载具是否无框体 | `1` |
| 71 | `CARRIER_INFO_HAS_BODY` | String | 载具是否无框体 | `0` |
| 72 | `TEXT_TYPE_LETTER` | String | 输入框类型 字母 | `letter` |
| 73 | `TEXT_TYPE_NUMBER` | String | 输入框类型 数字 | `number` |
| 74 | `TEXT_TYPE_CODE` | String | 输入框类型 字母+数字 | `code` |
| 75 | `TEXT_TYPE_ALL_NUMBER` | String | 输入框类型 允许正负数 | `allNumber` |
| 76 | `TEXT_TYPE_IP` | String | 输入框类型 IP | `ip` |
| 77 | `DEFAULT_VALUE_STR` | String | 默认值 | `-1` |
| 78 | `DEFAULT_VALUE_NUM` | int | 默认值 | `-1` |
| 79 | `STRING_VALUE_NULL` | String | 空值 | `` |
| 80 | `WEIGHT_DEFAULT` | Integer | 排序默认值 | `0` |
| 81 | `EXTEND_TABLE_NODE_CODE` | String | 扩展字段表字典节点值 | `dict.extendTable` |
| 82 | `CANCEL_TASK_REASON_NODE_CODE` | String | 任务取消原因字典节点值 | `dict.cancelTaskReason` |
| 83 | `TRAFFIC_LIGHT_NODE_CODE` | String | 数据字典红绿灯 | `dict.trafficLight` |
| 84 | `EXTEND_OPTIONS_NODE_CODE` | String | 扩展字段选项字典节点值 | `dict.extendOptions` |
| 85 | `EQP_TYPE_NODE_CODE` | String | 外设类型节点编号 | `dict.extendOptions.EqpType` |
| 86 | `EQP_PROTOCOL_NODE_CODE` | String | 缓存架通信类型节点编号 | `dict.extendOptions.EqpProtocol` |
| 87 | `DICT_POD_STATUS` | String | 缓存架亮灯状态 | `dict.extendOptions.podStatus` |
| 88 | `DICT_AMR_DOCKING_TYPE` | String | 缓存架亮灯状态 | `dict.type.amrDockingDataType` |
| 89 | `DICT_AREA_FOR_AMR` | String | 缓存架亮灯状态 | `dict.type.areaForAmr` |
| 90 | `DICT_SCRIPT_CHECK` | String | 脚本管理校验 | `dict.scriptCheck` |
| 91 | `FIELD_EXT_TABLE_AMR_TYPE` | String | AMR信息表 | `cms_amr_type` |
| 92 | `FIELD_EXT_TABLE_PRE_CFG` | String | 精度方案表 | `cms_pre_cfg` |
| 93 | `FIELD_EXT_TABLE_LASER_CFG` | String | 避障（激光）方案表 | `cms_laser_cfg` |
| 94 | `FIELD_EXT_TABLE_SITE` | String | 站点数据表 | `cms_site` |
| 95 | `FIELD_EXT_TABLE_CARRIER_TYPE_INFO` | String | 站点数据表 载具参数表 | `cms_carrier_type_info` |
| 96 | `FIELD_EXT_TABLE_BIN_TYPE` | String | 站点数据表 容器类型拓展 | `cms_bin_type` |
| 97 | `DICT_TYPE_LMR_TYPE` | String | 站点数据表 潜伏类型 | `lmrType` |
| 98 | `DICT_TYPE_FMR_TYPE` | String | 站点数据表 叉车类型 | `forkType` |
| 99 | `DICT_TYPE_CMR_TYPE` | String | 站点数据表 移载车类型 | `cmrType` |
| 100 | `DICT_TYPE_CTU_TYPE` | String | 站点数据表 CTU类型 | `ctuType` |
| 101 | `SYS_LANG_FIELD_TYPE_AMR_STATUS` | String | 国际化字段 AMR状态 | `AMR_STATUS` |
| 102 | `SYS_LANG_FIELD_TYPE_STATUS_DESCRIPTION` | String | 国际化字段 AMR状态描述 | `STATUS_DESCRIPTION` |
| 103 | `SLAM_MAP_NAV_TYPE_NODE_CODE` | String | 导航类型字典节点值 | `map.navType` |
| 104 | `SLAM_MAP_FILE_FORMAT_NODE_CODE` | String | slam文件格式字典节点值 | `dict.fileFormat.slamMap` |
| 105 | `SERVER_TYPE_NODE_CODE` | String | 服务类型列表字典节点值 | `dict.type.serverType` |
| 106 | `SYNC_SERVICE_DICT_NODE` | String | 同步消息服务数据字典节点值 | `sync.service` |
| 107 | `AMR_STATUS_TYPE_DICT_NODE` | String | AMR状态类型节点 | `dict.type.amrStatusType` |
| 108 | `BATTERY_TYPE_DICT_NODE` | String | AMR状态类型节点 | `dict.type.batteryType` |
| 109 | `SCRIPT_AMR_ACTION_TYPE` | String | AMR状态类型节点 | `dict.type.amrScriptActType` |
| 110 | `DICT_TYPE_AMR_CATEGORY` | String | amr系列 | `dict.type.amrCategory` |
| 111 | `DICT_TYPE_AREA_CATEGORY` | String | 区域类型 | `dict.type.areaCategory` |
| 112 | `BIN_TYPE_CODE_MAIN_TYPE_DICT_NODE` | String | 仓位码主类型 | `dict.binType.codeMainType` |
| 113 | `BIN_TYPE_CODE_SUB_TYPE_DICT_NODE` | String | 仓位码子类型 | `dict.binType.codeSubType` |
| 114 | `BIN_TYPE_GRID_SIZE_DICT_NODE` | String | 格子大小 | `dict.binType.codeGridSize` |
| 115 | `BIN_TYPE_LOCATE_TYPE_DICT_NODE` | String | 二次定位类型 | `dict.binType.locateType` |
| 116 | `BIN_TYPE_BUSINESS_TYPE_DICT_NODE` | String | 仓位对接类型 | `dict.binType.binTypeBusinessType` |
| 117 | `BIN_TYPE_DICT_PREFIX` | String | 仓位类型相关数据字典前缀 | `dict.binType.` |
| 118 | `BOX_TYPE_DICT_PREFIX` | String | 料箱类型相关前缀 | `dict.boxTypeInfo.` |
| 119 | `GLOBAL_LIMIT_PREFIX` | String | 全局变量前缀 | `globalLimit.` |
| 120 | `BOX_TYPE_CTNR_TYPE_DICT_NODE` | String | 料箱类型 | `dict.boxTypeInfo.ctnrType` |
| 121 | `BOX_TYPE_LOCATE_CODE_MAIN_TYPE_DICT_NODE` | String | 定位码主类型 | `dict.boxTypeInfo.locCodeMainType` |
| 122 | `BOX_TYPE_LOCATE_CODE_SUB_TYPE_DICT_NODE` | String | 定位码子类型 | `dict.boxTypeInfo.locCodeSubType` |
| 123 | `BOX_TYPE_LOCATE_CODE_GRID_SIZE_DICT_NODE` | String | 格子大小 | `dict.boxTypeInfo.locCodeGridSize` |
| 124 | `BOX_TYPE_INFO_CODE_MAIN_TYPE_DICT_NODE` | String | 信息码主类型 | `dict.boxTypeInfo.infoCodeMainType` |
| 125 | `BOX_TYPE_INFO_CODE_SUB_TYPE_DICT_NODE` | String | 信息码子类型 | `dict.boxTypeInfo.infoCodeSubType` |
| 126 | `BOX_TYPE_INFO_CODE_LOCATION_DICT_NODE` | String | 信息码位置 | `dict.boxTypeInfo.infoCodePosition` |
| 127 | `DICT_MAP_CODE` | String | 二维码数据字典 | `map.qrCode` |
| 128 | `SLAM_SAVE_FILE_TYPE_SLAM` | String | slam地图文件保存类型 | `slam` |
| 129 | `SLAM_SAVE_FILE_TYPE_OTHER` | String | slam地图文件保存类型 | `other` |
| 130 | `SERVER_DB_DEFAULT_NAME` | String | 默认数据库名前缀 | `rcs_` |
| 131 | `AMS_NOTIFY_MSG_TYPE` | String | AMS通知消息类型 | `RESOURCE_UPDATE` |
| 132 | `LOCAL_IP` | String | 本地ip | `127.0.0.1` |
| 133 | `AMS_URL_MODE` | Integer | 本地ip url连接模式 | `2` |
| 134 | `AMS_NAMESPACE_MODE` | Integer | 本地ip 1-仓储和RCS2000搬运 | `1` |
| 135 | `CAPACITY_DEFAULT` | Integer | 容量 | `1` |
| 136 | `MAX_CAPACTIRY_DEFAULT` | Integer | 容量 | `1` |
| 137 | `SINGLE_FLAG_TRUE` | String | 单层仓位 0-否 1-是 | `1` |
| 138 | `SINGLE_FLAG_FALSE` | String | 单层仓位 0-否 1-是 | `0` |
| 139 | `STRING_NULL` | String | null值 | `null` |
| 140 | `HAVE_HOLDER_TRUE` | Integer | 是否有支架 1-有支架 0-无支架 | `1` |
| 141 | `HAVE_HOLDER_FALSE` | Integer | 是否有支架 1-有支架 0-无支架 | `0` |
| 142 | `SITE_DIM_MIN` | Integer | 站点尺寸 | `0` |
| 143 | `SITE_DIM_MAX` | Integer | 站点尺寸 | `9999999` |
| 144 | `SITE_DIM_HEIGHT_MAX` | Integer | 站点尺寸 | `99999` |
| 145 | `LINKED_TYPE_OUT` | String | 站点关联关系 | `1` |
| 146 | `LINKED_TYPE_IN` | String | 站点关联关系 | `2` |
| 147 | `LINKED_TYPE_STACK` | String | 站点关联关系 | `3` |
| 148 | `LINKED_TYPE_FORK_WAIT` | String | 站点关联关系 | `4` |
| 149 | `STACK_CHECK_FALSE` | Integer | 巷道是否完整 | `0` |
| 150 | `STACK_CHECK_TRUE` | Integer | 巷道是否完整 | `1` |
| 151 | `PARSE_YES` | Integer | 是否解析 | `1` |
| 152 | `BARRIER_TYPE` | String | 地图元素 | `-1` |
| 153 | `ROAD_TYPE` | String | 道路 | `0` |
| 154 | `BIN_TYPE` | String | 仓库储位 | `1` |
| 155 | `WORK_TYPE` | String | 工作区 | `10` |
| 156 | `QUEUE_TYPE` | String | 排队区 | `12` |
| 157 | `SPIN_TYPE` | String | 旋转区 | `13` |
| 158 | `AUTO_DOOR` | String | 自动门 | `15` |
| 159 | `HIGHWAY_TYPE` | String | 高速区 | `16` |
| 160 | `TURNNING_TYPE` | String | 转弯区 | `17` |
| 161 | `REST_TYPE` | String | 暂驻区 | `19` |
| 162 | `BUFFER_BIN_TYPE` | String | 产线缓冲区 | `20` |
| 163 | `LIFT_CROSS_TYPE` | String | 电梯交接区 | `22` |
| 164 | `MAP_CROSS_TYPE` | String | 地图交接区 | `26` |
| 165 | `STAND_TYPE` | String | 待命点 | `30` |
| 166 | `FORKLIFT_WAIT_TYPE` | String | 叉车等待点(储位对接起点) | `36` |
| 167 | `CTU_WORKSTATION_TYPE` | String | CTU工作台 | `45` |
| 168 | `CTU_WAIT_TYPE` | String | CTU等待点 | `46` |
| 169 | `LIFT_WAIT_TYPE` | String | 电梯等待点 | `52` |
| 170 | `CHANNEL_HEAD_TYPE` | String | 巷道头 | `53` |
| 171 | `CHANNEL_TAIL_TYPE` | String | 巷道尾 | `54` |
| 172 | `CHANNEL_BUFFER_TYPE` | String | 巷道缓冲区 | `55` |
| 173 | `BROADCAST_TYPE` | String | 分播墙 | `60` |
| 174 | `EXCEPTION_AREA_TYPE` | String | 异常区 | `61` |
| 175 | `SEPARATOR_DOT` | String | 字符串处理 | `.` |
| 176 | `SITE_STR_LENGTH` | Integer | 站点XYZ坐标长度 | `7` |
| 177 | `SITE_STR_LENGTH_SIX` | Integer | 站点编号中x,y坐标长度 | `6` |
| 178 | `SITE_BERTH_OUT` | String | 内外层标识 | `1` |
| 179 | `SITE_BERTH_IN` | String | 内外层标识 | `2` |
| 180 | `SITE_BERTH_COMMON` | String | 内外层标识 | `0` |
| 181 | `CARRIER_STYLE_POD` | String | 载具两大类货架和料箱 | `POD` |
| 182 | `CARRIER_STYLE_BOX` | String | 载具两大类货架和料箱 | `BOX` |
| 183 | `AMR_RESOURCE_URL` | String | amr资源下载路径 | `/api/permit/amrResourceService/getFileListForAgv?deviceCode=` |
| 184 | `AMR_BACKUP_URL` | String | amr备份文件下载路径 | `/api/permit/amrResourceService/downloadBackupFile?deviceCode=` |
| 185 | `AMR_SOFTWARE_URL` | String | amr软件更新包下载路径 | `/api/permit/amrResourceService/downloadSoftwarePackage?deviceCode=` |
| 186 | `ROMS_DOWNLOAD_SLAM_URL` | String | roms下载slam地址 | `/api/romsService/downloadSlamMap?naviMapCode=` |
| 187 | `AMR_DOWNLOAD_UPGRADE_URL` | String | amr下载升级包路径 | `/api/permit/amrResourceService/downloadAmrUpgradePackage?taskId=` |
| 188 | `TEMP_DOWNLOAD_DIR_NAME` | String | 临时下载目录 | `tempDownload` |
| 189 | `RCS_EQP_INFO_AUTO_DOOR` | String | 自动门/风淋门给RCS类型 | `1` |
| 190 | `RCS_EQP_INFO_AIR_DOOR` | String | 自动门/风淋门给RCS类型 | `2` |
| 191 | `RCS_EQP_INFO_COLLECT_DEVICE` | String | 自动门/风淋门给RCS类型 | `4` |
| 192 | `RCS_EQP_INFO_LIFT` | String | 自动门/风淋门给RCS类型 | `5` |
| 193 | `RCS_EQP_INFO_TRAFFIC_LIGHT` | String | 自动门/风淋门给RCS类型 | `6` |
| 194 | `RCS_EQP_INFO_VISION_DOOR` | String | 自动门/风淋门给RCS类型 | `7` |
| 195 | `RCS_EQP_INFO_U_LINE` | String | 自动门/风淋门给RCS类型 | `8` |
| 196 | `RCS_EQP_INFO_LINE` | String | 自动门/风淋门给RCS类型 | `9` |
| 197 | `STACK_SEQUENCE_TAIL` | String | 巷道尾顺序号 | `0` |
| 198 | `RCS_CHARGE_PILE` | String | rcs充电设备类型 | `0` |
| 199 | `RCS_POWER_PILE` | String | rcs充电设备类型 | `1` |
| 200 | `CARRIER_CODE_ZERO` | String | 载具编号 | `0` |
| 201 | `CTNR_TYPE_NORMAL` | String | 小车下载配置载具类型 | `NORMAL` |
| 202 | `CTNR_TYPE_NESTING` | String | 小车下载配置载具类型 | `NESTING` |
| 203 | `SITE_MAX_CAPACITY_DEFAUL` | Integer | 站点最大容量默认值 | `1` |
| 204 | `AREA_CATEGORY_COMMON` | String | 区域类别 | `1` |
| 205 | `AREA_CATEGORY_STACK` | String | 区域类别 | `2` |
| 206 | `AREA_CATEGORY_ZONE_CONTROL` | String | 业务管控区域为cms内部使用,用于调度区域暂停\归巢等功能 | `3` |
| 207 | `AREA_CATEGORY_PIPELINE` | String | 区域类别 | `4` |
| 208 | `AREA_CATEGORY_AMR_CONTROL` | String | 区域类别 | `5` |
| 209 | `AREA_CATEGORY_CTU_CONTROL` | String | 区域类别 | `6` |
| 210 | `AREA_CATEGORY_CROSS_IN_STORAGE` | String | 区域类别 | `7` |
| 211 | `AREA_CATEGORY_CROSS_OUT_STORAGE` | String | 区域类别 | `8` |
| 212 | `AREA_CATEGORY_HOMING` | String | 区域类别 | `9` |
| 213 | `AREA_ACTUATOR_LIMIT` | String | 区域类别 | `11` |
| 214 | `AREA_LIFT_HEIGHT_LIMIT` | String | 区域类别 | `12` |
| 215 | `AREA_CATEGORY_FORBIDDEN_THROUGH_LIMIT` | String | 区域类别 | `13` |
| 216 | `AREA_CHANNEL` | String | 区域类别 | `14` |
| 217 | `AREA_CHARGE_SWAP` | String | 新增的充电置换区域 | `15` |
| 218 | `AREA_ALARM_PUSH` | String | 新增的异常推送区域 | `17` |
| 219 | `AREA_CATEGORY_ZONE` | String | 仓储区域 | `18` |
| 220 | `AREA_CATEGORY_TEMPERATURE` | String | 冷热区 | `19` |
| 221 | `MAINTENANCE` | String | 区域类别 | `20` |
| 222 | `AREA_CATEGORY_AUDIO_AREA` | String | 音乐播放区 | `21` |
| 223 | `SPECIAL_PATTERN` | Pattern | 特殊字符匹配 | ``Pattern.compile("^[^`~!@#$^&()=\|{}':;',\\[\\].<>《》/?~！@#￥……&（）——\|{}【】‘；：”“'。，、？]+$")`` |
| 224 | `LASER_SPECIAL_PATTERN` | Pattern | 特殊字符匹配 | `Pattern.compile("^[^%&'^\\/\|<>?\\\\\"]$")` |
| 225 | `NUM_OR_LETTER_PATTERN` | Pattern | 特殊字符匹配 | `Pattern.compile("^[A-Za-z0-9]+")` |
| 226 | `NUMBER_PATTERN` | Pattern | 特殊字符匹配 | `Pattern.compile("^-?[0-9]+")` |
| 227 | `BIN_SINGLE_TRUE` | String | 双伸仓位 | `1` |
| 228 | `CARRIER_TYPE_INFO_DEFAULT` | String | 默认货架结构 | `0` |
| 229 | `CACHE_INFO_KEY` | String | 缓存信息key | `rcms_cache_info_key` |
| 230 | `BIN_TYPE_DEFAULT` | String | 默认仓位类型 | `1` |
| 231 | `TASK_EXECUTING` | Integer | 升级任务结果状态码 | `0` |
| 232 | `TASK_FINISH` | Integer | 升级任务结果状态码 | `1` |
| 233 | `FLOOR_TYPE_SEMI_MANUAL` | String | 电梯楼层类型 robot机器人楼层 manual人工楼层 | `manual` |
| 234 | `FLOOR_TYPE_ROBOT` | String | 电梯楼层类型 robot机器人楼层 manual人工楼层 | `robot` |
| 235 | `WS_ERRCODE_SUCCESS` | String | Webservice错误码(0-成功) | `0` |
| 236 | `WS_ERRCODE_PARAM` | String | Webservice错误码(1-参数相关的错误) | `1` |
| 237 | `WS_ERRCODE_SN_PARAM` | String | Webservice错误码(2-参数相关的错误(深南场景)) | `2` |
| 238 | `WS_ERRCODE_USER_OVERDUE` | String | Webservice错误码(4-该用户已过期) | `4` |
| 239 | `WS_ERRCODE_AUTH_FAIL` | String | token校验失败 | `5` |
| 240 | `WS_ERRCODE_OUT_RESUBMIT` | String | Webservice错误码(6-重复提交) | `6` |
| 241 | `WS_ERRCODE_ALLOWS_IP_FAIL` | String | 错误码(7-RCS允许IP限制) | `7` |
| 242 | `WS_ERRCODE_FAIL` | String | Webservice错误码(99-失败相关的错误) | `99` |
| 243 | `WS_ERRCODE_TASK_CODE_NOT_EXIST` | String | Webservice错误码(100-该任务不存在，上层系统不需重发，需要人工介入处理) | `100` |
| 244 | `BIN_TYPE_FROM_POD` | String | 仓位所属类型 | `P` |
| 245 | `BIN_TYPE_FROM_RACK` | String | 仓位所属类型 | `R` |
| 246 | `BIN_TYPE_FROM_AMR` | String | 仓位所属类型 | `A` |
| 247 | `BIN_TYPE_FROM_EQP` | String | 仓位所属类型 | `E` |
| 248 | `COORDINATE_NUM_MAX` | Float | 坐标范围 | `9999999f` |
| 249 | `COORDINATE_NUM_MIN` | Float | 坐标范围 | `-9999999f` |
| 250 | `CAPACITY_NUM_MAX` | Integer | 容量范围 | `99` |
| 251 | `CAPACITY_NUM_MIN` | Integer | 容量范围 | `0` |
| 252 | `MAX_CAPACITY_NUM_MIN` | Integer | 容量范围 | `1` |
| 253 | `LOAD_HEIGHT_OFFSET_NUM_DEFAULT` | Integer | 满叉基准高度范围 | `0` |
| 254 | `LOAD_HEIGHT_OFFSET_NUM_MAX` | Integer | 满叉基准高度范围 | `9999` |
| 255 | `LOAD_HEIGHT_OFFSET_NUM_MIN` | Integer | 满叉基准高度范围 | `-9999` |
| 256 | `TREE_NODE_ROOT` | String | 根节点 | `root` |
| 257 | `BIN_SIDE_EAST` | String | 仓位方向 | `A` |
| 258 | `BIN_SIDE_SOUTH` | String | 仓位方向 | `B` |
| 259 | `BIN_SIDE_WEST` | String | 仓位方向 | `C` |
| 260 | `BIN_SIDE_NORTH` | String | 仓位方向 | `D` |
| 261 | `BIN_SIDE_MIDDLE` | String | 仓位方向 | `E` |
| 262 | `HORIZONTAL_LEFT` | String | 水平向左 | `1` |
| 263 | `HORIZONTAL_RIGHT` | String | 水平向右 | `2` |
| 264 | `VERTICAL_UP` | String | 垂直向上 | `3` |
| 265 | `VERTICAL_DOWN` | String | 垂直向下 | `4` |
| 266 | `TOPOLOGICAL_TYPE_CODE` | String | 拓扑地图类型编码 | `2` |
| 267 | `SYNC_HTTP_RETRY_TIME` | int | 数据同步调用http时的失败重试次数 | `3` |
| 268 | `SYNC_HTTP_INTERVAL` | int | 数据同步调用http时的失败重试间隔 | `1000` |
| 269 | `CARRIER_DIR_ACROSS` | String | 横向 | `666.0` |
| 270 | `CARRIER_DIR_VERTICAL` | String | 竖向 | `777.0` |
| 271 | `CARRIER_DIR_ALL` | String | 竖向 | `999.0` |
| 272 | `CARRIER_DIR_ACROSS_INT` | String | 竖向 | `666` |
| 273 | `CARRIER_DIR_VERTICAL_INT` | String | 竖向 | `777` |
| 274 | `CARRIER_DIR_ALL_INT` | String | 竖向 | `999` |
| 275 | `SLAM_VERSION_CHECK_FALSE` | String | 竖向 | `0` |
| 276 | `SLAM_VERSION_CHECK_TRUE` | String | 竖向 | `1` |
| 277 | `TOTAL_MILES_S` | String | 运行总里程 | `total_miles_s` |
| 278 | `DAY_MILE` | String | 当日里程 | `day_mile` |
| 279 | `DAY_ELECTRIC` | String | 当日电量 | `day_electric` |
| 280 | `TOTAL_RUNTIME_S` | String | 运行总时间 | `total_runtime_s` |
| 281 | `BATTERY_HEALTH` | String | 电池健康度 | `battery_health` |
| 282 | `TOTAL_CHARGE_TIMES` | String | 能源循环总次数 | `total_charge_times` |
| 283 | `MAINTAINED_TIMES` | String | 已维保次数 | `maintained_times` |
| 284 | `MAINTAIN_TIME` | String | 用户维保时间 | `maintain_time` |
| 285 | `PERSON_NAME` | String | 维保人员姓名 | `person_name` |
| 286 | `TELEPHONE` | String | 维保人员联系方式 | `telephone` |
| 287 | `MAINTAIN_CONTENT` | String | 维保内容 | `maintain_content` |
| 288 | `MAINTAIN_SYSTEM` | String | 维保系统 | `maintain_system` |
| 289 | `MAINTAIN_PART` | String | 维保部件 | `maintain_part` |
| 290 | `DEVICE_SERIAL_NO` | String | 设备序列号 | `DeviceSerialNo` |
| 291 | `MAINTAIN_PART_KET` | String | 部件key | `maintain_part_key` |
| 292 | `MAINTAIN_OPERATE` | String | 维保操作 | `maintain_operate` |
| 293 | `MAINTAIN_ROLE_ID` | String | 默认维保角色ID | `rcs-maintain` |
| 294 | `AMR_UPGRADE_DESCRIBE_FILE` | String | AMR升级包描述信息文件名 | `upgrade_build_info` |
| 295 | `MAIN_VERSION` | String | 升级版本号KEY | `main_version` |
| 296 | `UPGRADE_MARK` | String | 设备升级标识KEY | `upgrade_mark` |
| 297 | `PRODUCT_SERIES` | String | 升级包适用车型KEY | `produce_series` |
| 298 | `DOWNLOAD_LIMIT` | Integer | 导出数据限制 | `30000` |
| 299 | `ZIP_FILE_EXT` | String | 导出压缩包后缀 | `.zip` |
| 300 | `HIS_DATA_RETAIN_AMOUNT` | int | 历史数据保留数量 | `20` |
| 301 | `DEFAULT_MAX_AMR_NUM` | String | 车数管控区，最大车数设置99,通过业务车型类型控制具体车数 | `99` |
| 302 | `OVER_TIME_HOUR` | Integer |  | `2` |
| 303 | `AMR_DOCKING_DATA_DEFAULT_FILE_NAME` | String |  | `AmrDockingData.json` |
| 304 | `AMR_DOCKING_DATA_FILE_TYPE` | String |  | `.json` |
| 305 | `ARGUMENTS_TYPE_NODE` | String | 节点类型 | `1` |
| 306 | `ARGUMENTS_TYPE_ATTRIBUTE` | String | 属性类型 | `2` |
| 307 | `PRO_UPLOAD_VERSION` | String |  | `0` |
| 308 | `DEFAULT_ROUTE_LABEL` | String | 路径标签数据之间key | `dict.routeLabel` |
| 309 | `BEEPER_TYPE_COMMON` | String | 呼叫器类型：common 普通 thirdBeeper 第三方呼叫器 | `common` |
| 310 | `BEEPER_TYPE_THIRD` | String |  | `thirdBeeper` |
| 311 | `INVALID_MAP_CODE` | String |  | `ZZ` |
| 312 | `SYNC_AUTH_NAME_TAS` | String |  | `TAS` |
| 313 | `SYNC_AUTH_NAME_DATAMETA` | String |  | `datameta` |
| 314 | `QUERY_PARAM_ONCE_LIMIT` | int |  | `100` |
| 315 | `QUERY_RESULT_LARGEST_SIZE` | int | 最大查询数量 | `1000000` |
| 316 | `AMR_NUM_CTRL_AREA_RACK_NUM` | int |  | `10` |
| 317 | `MAP_ARGUMENT_NODE_BUSINESS_ROOT` | String | 点属性-业务属性更节点编号 | `1.4` |
| 318 | `FILE_SUFFIX_HKT` | String | 对应slamMapVersion的dataType常量 \* | `hka` |
| 319 | `FILE_SUFFIX_XML` | String | 对应slamMapVersion的dataType常量 \* | `xml` |
| 320 | `FILE_SUFFIX_HKK` | String | 对应slamMapVersion的dataType常量 \* | `hkk` |
| 321 | `FILE_SUFFIX_PNG` | String | 对应slamMapVersion的dataType常量 \* | `png` |
| 322 | `FILE_SUFFIX_HKB` | String | 对应slamMapVersion的dataType常量 \* | `hkb` |
| 323 | `MSG_PUB_TYPE_RMQ` | String | 对应slamMapVersion的dataType常量 \* | `RMQ` |
| 324 | `MSG_PUB_TYPE_EMQX` | String | 对应slamMapVersion的dataType常量 \* | `EMQX` |
| 325 | `BEEPER_DEFAULT_BTN_NUM` | String |  | `6` |
| 326 | `INEFFECTIVE` | Integer | 生效状态(0-不生效,1-生效) | `0` |
| 327 | `EFFECTIVE` | Integer | 生效状态(0-不生效,1-生效) | `1` |
| 328 | `UNKNOWN` | Integer | 执行状态(0-异常,1-正常,2-未知) | `2` |
| 329 | `ASYNC_EXPORT_TIME_OUT` | Long |  | `2601000L` |
| 330 | `IMPORT_TYPE` | String |  | `importType` |
| 331 | `IMPORT_TYPE_ASYNC` | String |  | `async` |
| 332 | `KEY_SPLIT_MARK_KEY` | String |  | `@` |
| 333 | `RABBITMQ_VERSION_V3_X` | String | rabbitmq版本 | `3.` |
| 334 | `DIR_0` | String |  | `0` |
| 335 | `DIR_90` | String |  | `90` |
| 336 | `DIR_N90` | String |  | `-90` |
| 337 | `DIR_180` | String |  | `180` |
| 338 | `FLEXIBLE_TYPE_SINGLE` | String | 柔性仓位关系类型：1.单面柔性，2.多面柔性 | `1` |
| 339 | `FLEXIBLE_TYPE_MULTI` | String |  | `2` |
| 340 | `BIN_IN_OUT_TYPE_COMMON` | String |  | `1` |
| 341 | `BIN_IN_OUT_TYPE_OUT` | String |  | `1` |
| 342 | `BIN_IN_OUT_TYPE_IN` | String |  | `2` |
| 343 | `BIN_RELATION_TYPE_PARENT` | String |  | `1` |
| 344 | `BIN_RELATION_TYPE_OPP` | String |  | `2` |
| 345 | `STACK_TYPE_VERTICAL` | String | 堆叠类型：1.纵向堆叠，2.横向堆叠（CTU联体堆叠） | `1` |
| 346 | `STACK_TYPE_HORIZONTAL` | String |  | `2` |

<a id="opensdkcmsconstants-servertypecode"></a>
### OpenSdkCmsConstants.ServerTypeCode

服务器类型

| # | 字段名 | 类型 | 说明 | 值 |
| --- | --- | --- | --- | --- |
| 1 | `CMS` | String |  | `0` |
| 2 | `RCS` | String |  | `1` |
| 3 | `AMS` | String |  | `2` |
| 4 | `WCS` | String |  | `3` |
| 5 | `ROMS` | String |  | `4` |
| 6 | `DATAMETA` | String |  | `5` |

<a id="opensdkcmsconstants-serversyncconstants"></a>
### OpenSdkCmsConstants.ServerSyncConstants

服务类型需要同步数据的基础常量

| # | 字段名 | 类型 | 说明 | 值 |
| --- | --- | --- | --- | --- |
| 1 | `AMS_MODULES` | String |  | `` |
| 2 | `WCS_MODULES` | String |  | `lift + ,+ eqpInfo` |
| 3 | `RCS_MODULES` | String |  | `amr` |
| 4 | `WCS_SYNC_REST_URL` | String |  | `/wcs/services/rest/cms/deviceInfoOperate` |
| 5 | `AMS_SYNC_REST_URL` | String |  | `` |
| 6 | `RCS_SYNC_REST_URL` | String |  | `/rcs/syncData/syncIncrement` |

<a id="opensdkcmsconstants-connectiontesttype"></a>
### OpenSdkCmsConstants.ConnectionTestType

连接测试类型

| # | 字段名 | 类型 | 说明 | 值 |
| --- | --- | --- | --- | --- |
| 1 | `DB` | String |  | `0` |
| 2 | `Redis` | String |  | `1` |
| 3 | `ZK` | String |  | `2` |

<a id="opensdkcmsconstants-dbtype"></a>
### OpenSdkCmsConstants.DbType

数据库类型

| # | 字段名 | 类型 | 说明 | 值 |
| --- | --- | --- | --- | --- |
| 1 | `POSTGRESQL` | String |  | `PostgreSQL` |
| 2 | `ORACLE` | String |  | `Oracle` |

<a id="opensdkcmsconstants-oracleconnectiontype"></a>
### OpenSdkCmsConstants.OracleConnectionType

Oracle数据库连接类型

| # | 字段名 | 类型 | 说明 | 值 |
| --- | --- | --- | --- | --- |
| 1 | `SID` | String |  | `SID` |
| 2 | `SERVICENAME` | String |  | `SERVICENAME` |
| 3 | `SERVICE_NAME` | String |  | `SERVICE_NAME` |

<a id="opensdkcmsconstants-restarttype"></a>
### OpenSdkCmsConstants.RestartType

是否需要重启

| # | 字段名 | 类型 | 说明 | 值 |
| --- | --- | --- | --- | --- |
| 1 | `YES` | String | 高亮 | `1` |
| 2 | `NO` | String |  | `0` |

<a id="opensdkcmsconstants-aeskey"></a>
### OpenSdkCmsConstants.AESKey

密钥配置常量

| # | 字段名 | 类型 | 说明 | 值 |
| --- | --- | --- | --- | --- |
| 1 | `MONITOR_SRVCODE` | String | 监控客户端默认服务编号 | `000000000000000` |
| 2 | `MONITOR_TYPECODE` | String | 监控客户端默认类型编号 | `0` |
| 3 | `DEFAULT_KEY` | String |  | `RCS#2000RCS#2000` |

<a id="opensdkcmsconstants-rcscollectstatus"></a>
### OpenSdkCmsConstants.RcsCollectStatus

rcs服务是否开启信息采集

| # | 字段名 | 类型 | 说明 | 值 |
| --- | --- | --- | --- | --- |
| 1 | `ENABLE` | Integer | 是 | `1` |
| 2 | `DISABLE` | Integer | 否 | `0` |

<a id="opensdkcmsconstants-syncstatus"></a>
### OpenSdkCmsConstants.SyncStatus

数据同步状态

| # | 字段名 | 类型 | 说明 | 值 |
| --- | --- | --- | --- | --- |
| 1 | `SEND_SUCCESS` | Integer | 发送成功 | `1` |
| 2 | `RECEIVE_SUCCESS` | Integer | 接收成功 | `0` |
| 3 | `SEND_FAIL` | Integer | 发送失败 | `3` |
| 4 | `RECEIVE_FAIL` | Integer | 接收失败 | `4` |

<a id="opensdkcmsconstants-syncmode"></a>
### OpenSdkCmsConstants.SyncMode

| # | 字段名 | 类型 | 说明 | 值 |
| --- | --- | --- | --- | --- |
| 1 | `RABBIT_MQ` | String | rabbitmq | `1` |
| 2 | `REST` | String | rest | `2` |

<a id="opensdkcmsconstants-opertype"></a>
### OpenSdkCmsConstants.OperType

操作类型

| # | 字段名 | 类型 | 说明 | 值 |
| --- | --- | --- | --- | --- |
| 1 | `ADD` | String |  | `ADD` |
| 2 | `UPDATE` | String |  | `UPDATE` |
| 3 | `DELETE` | String |  | `DELETE` |

<a id="opensdkcmsconstants-beeperconstants"></a>
### OpenSdkCmsConstants.BeeperConstants

| # | 字段名 | 类型 | 说明 | 值 |
| --- | --- | --- | --- | --- |
| 1 | `DEV_PORT` | String |  | `9000` |

<a id="opensdkcmsconstants-carriercrossbeamangel"></a>
### OpenSdkCmsConstants.CarrierCrossBeamAngel

| # | 字段名 | 类型 | 说明 | 值 |
| --- | --- | --- | --- | --- |
| 1 | `ANGEL_0` | String |  | `A` |
| 2 | `ANGEL_N90` | String |  | `B` |
| 3 | `ANGEL_180` | String |  | `C` |
| 4 | `ANGEL_90` | String |  | `D` |

<a id="opensdkcmsconstants-sitefieldextname"></a>
### OpenSdkCmsConstants.SiteFieldExtName

站点扩展字段名

| # | 字段名 | 类型 | 说明 | 值 |
| --- | --- | --- | --- | --- |
| 1 | `SEQ_MAX` | String | 最大排队数 | `seqMax` |
| 2 | `OVER_SEQ` | String | 超排队数，可超出分配该数量的任务，车将在起点举升等终点排队数释放后去做任务 | `overLen` |
| 3 | `RESV_SEQ` | String | 预留排队数，算法给同货架任务预留的数量 | `resvLen` |
| 4 | `REL_SCHEDULE_POINT` | String | 关联预调度点 | `relSchedulePoint` |
| 5 | `WORK_BENCH_DIR` | String | 工作台方向 | `workBenchDir` |
| 6 | `ASSOCIATION_POINT` | String | 关联目标点 | `associationPoint` |
| 7 | `CTU_MECHA_HEIGHT` | String | CTU执行机构高度 | `ctuMechHeight` |
| 8 | `CTU_WS_STANCE` | String | 进工作站方向 | `wsStance` |
| 9 | `CHARGE_RELATE_AMR_TYPE` | String | 充电桩关联车型 | `chargeRelateAmrType` |
| 10 | `PRE_AMR_CATEGORY` | String | 预调度车类 | `preAmrCategory` |
| 11 | `PRE_AMR_TYPE` | String | 预调度车型 | `preAmrType` |
| 12 | `SHARE_CODE` | String | 拼单编号 | `shareCode` |
| 13 | `CTU_GET_DIR` | String | 取货方向 | `startDockingPodDir` |
| 14 | `CTU_PUT_DIR` | String | 取货方向 | `endDockingPodDir` |
| 15 | `MAX_DETECTION_DISTANCE` | String | 最大检测距离 | `maxDetectionDistance` |
| 16 | `MIN_DETECTION_DISTANCE` | String | 最小检测距离 | `minDetectionDistance` |
| 17 | `SENSOR_GROUP_ID` | String | 传感器组号 | `sensorGroupId` |
| 18 | `QR_SUPPORT` | String | 辅助二维码导航 | `qrSupport` |
| 19 | `ALIGNMENT_DIR` | String | 载具对齐方向 | `alignmentDir` |
| 20 | `CENTER_TO_EDGE_DISTANCE` | String | 地码中心与侧边距离 | `centerToEdgeDistance` |

<a id="opensdkcmsconstants-amrfieldextname"></a>
### OpenSdkCmsConstants.AmrFieldExtName

| # | 字段名 | 类型 | 说明 | 值 |
| --- | --- | --- | --- | --- |
| 1 | `CTU_MECH_CARRY` | String | 执行机构搬运 | `ctuMechCarry` |

<a id="opensdkcmsconstants-defaultservertype"></a>
### OpenSdkCmsConstants.DefaultServerType

历史数据保留数量

| # | 字段名 | 类型 | 说明 | 值 |
| --- | --- | --- | --- | --- |
| 1 | `DEFAULT_WMS_SERVER_TYPE` | String | 默认的wms应用类型，数据备份使用 | `WMS` |
| 2 | `DEFAULT_MCS_SERVER_TYPE` | String | 默认的mcs应用类型，数据备份使用 | `MCS` |

<a id="opensdkcmsconstants-routeinfotype"></a>
### OpenSdkCmsConstants.RouteInfoType

路径类型

| # | 字段名 | 类型 | 说明 | 值 |
| --- | --- | --- | --- | --- |
| 1 | `SITE` | String |  | `SITE` |
| 2 | `AREA` | String |  | `ZONE` |

<a id="opensdkcmsconstants-mapelementtype"></a>
### OpenSdkCmsConstants.MapElementType

地图元素类型

| # | 字段名 | 类型 | 说明 | 值 |
| --- | --- | --- | --- | --- |
| 1 | `WORK_STATION` | String | 工作台 | `10` |
| 2 | `BATTERY_TYPE` | String | 充电桩 | `11` |
| 3 | `WIRELESS_BATTERY_TYPE` | String | 无线充电桩 | `35` |
| 4 | `EXCHANGE_STATION_TYPE` | String | 换电站 | `32` |
| 5 | `PTL_TYPE` | String | 分播墙 | `60` |
| 6 | `STACK_HEAD_TYPE` | String | 巷道头 | `53` |

<a id="opensdkcmsconstants-dictgloballimit"></a>
### OpenSdkCmsConstants.DictGlobalLimit

数据字典中配置的全局限制

| # | 字段名 | 类型 | 说明 | 值 |
| --- | --- | --- | --- | --- |
| 1 | `orgLimit` | String | 组织总数 | `globalLimit.orgLimit.value` |
| 2 | `singleOrgLimitMap` | String | 单个组织下地图数 | `globalLimit.singleOrgLimitMap.value` |
| 3 | `singleOrgLimitAMRData` | String | 单个组织下最大AMR对接数据数 | `globalLimit.singleOrgLimitAmrData.value` |
| 4 | `singleMapLimitAmr` | String | 单个地图下AMR数 | `globalLimit.singleMapLimitAmr.value` |
| 5 | `singleMapLimitSite` | String | 单个地图下站点数 | `globalLimit.singleMapLimitSite.value` |
| 6 | `podLimit` | String | 货架总数 | `globalLimit.podLimit.value` |
| 7 | `boxLimit` | String | 料箱总数 | `globalLimit.boxLimit.value` |
| 8 | `rackLimit` | String | 存储架总数 | `globalLimit.rackLimit.value` |
| 9 | `rackBinLimit` | String | 存储架仓位总数 | `globalLimit.rackBinLimit.value` |
| 10 | `singleWcsLimitEquipment` | String | 单个WCS关联设备数 | `globalLimit.singleWcsLimitEquipment.value` |
| 11 | `singleRcsLimitMap` | String | 单个RCS关联地图数 | `globalLimit.singleRcsLimitMap.value` |
| 12 | `mapMaxHeight` | String | 最大地图高度 | `globalLimit.mapMaxHeight.value` |
| 13 | `mapMaxWidth` | String | 最大地图宽度 | `globalLimit.mapMaxWidth.value` |
| 14 | `singleMapLimitArea` | String | 单个地图下区域数 | `globalLimit.singleMapLimitArea.value` |
| 15 | `singleMapLimitBizArea` | String | 单个地图下调度管控区数 | `globalLimit.singleMapLimitBizArea.value` |
| 16 | `singleMapLimitChargeStation` | String | 单个地图下充电桩数 | `globalLimit.singleMapLimitChargeStation.value` |
| 17 | `singleMapLimitPTL` | String | 单个地图下分播墙数 | `globalLimit.singleMapLimitPTL.value` |
| 18 | `singleMapLimitWorkStation` | String | 单个地图下工作台数 | `globalLimit.singleMapLimitWorkStation.value` |
| 19 | `singleMapLimitStack` | String | 单个地图下最大巷道数 | `globalLimit.singleMapLimitStack.value` |
| 20 | `stackMapLimitSite` | String | 巷道最大巷道点位数 | `globalLimit.stackMapLimitSite.value` |
| 21 | `singleMapLimitAmrCtrlArea` | String | 单个地图下最大车辆管控区数 | `globalLimit.singleMapLimitAmrCtrlArea.value` |
| 22 | `singleMapLimitCleanArea` | String | 单个地图下最大清空区数 | `globalLimit.singleMapLimitCleanArea.value` |
| 23 | `singleMapLimitCtuCtrlArea` | String | 单个地图下最大CTU管控区数 | `globalLimit.singleMapLimitCtuCtrlArea.value` |
| 24 | `singleMapLimitForbiddenThroughArea` | String | 单个地图下最大禁止穿行区数 | `globalLimit.singleMapLimitThroughArea.value` |
| 25 | `singleMapLimitLmrLiftLimitArea` | String | 单个地图下最大潜伏车举升高度限制区域数 | `globalLimit.singleMapLimitLmrLiftLimitArea.value` |
| 26 | `singleMapLimitCtuActuatorLimitArea` | String | 单个地图下最大CTU执行机构限制区域数 | `globalLimit.singleMapLimitCtuActLimitArea.value` |
| 27 | `chargingSwapArea` | String | 单个地图下最大的充电置换区限制数 | `globalLimit.singleMapLimitChargingSwapArea.value` |
| 28 | `singleMapLimitAlarmPushArea` | String | 单个地图下最大的异常推送区域限制数 | `globalLimit.singleMapLimitAlarmPushArea.value` |
| 29 | `limitCarrierTypeCount` | String | 最大载具类型数量 | `globalLimit.limitCarrierTypeCount.value` |
| 30 | `bizSpectacularsLimitCount` | String | 业务看板数量 | `globalLimit.bizSpectaculars.value` |
| 31 | `scheduledJobLimitCount` | String | 定时和理库任务数量 | `globalLimit.scheduledJobLimit.value` |
| 32 | `limitCarrierTypeInfoCount` | String | 货架/料箱结构编号最大值 | `globalLimit.limitCarrierTypeInfoCount` |
| 33 | `tempCarrierCodeMaxLen` | String | 临时载具编号最大长度 | `globalLimit.tempCarrierCodeMaxLen.value` |
| 34 | `stationCompletePlanCooListMaxLen` | String | 收工方案中站点列表最大数量 | `globalLimit.stationCompletePlanCooListMaxLen.value` |

<a id="opensdkcmsconstants-sysparam"></a>
### OpenSdkCmsConstants.SysParam

> 系统参数编号

| # | 字段名 | 类型 | 说明 | 值 |
| --- | --- | --- | --- | --- |
| 1 | `UPLOAD_ACCEPT_FILE_TYPE` | String | 上传文件接受的格式（以','分隔） | `10052` |
| 2 | `NOTIFY_RCS_WALL_INFO` | String | 是否通知RCS分播墙容量信息 | `20023` |
| 3 | `DATA_VIEW_ADDR` | String | dataView地址 | `20024` |
| 4 | `SERVER_RESEND_NUMBER` | String | 默认重发次数 | `20025` |
| 5 | `LIMIT_AMR_DOWNLOAD_ONE_MAP_DATA` | String | 上传文件接受的格式（以','分隔） | `20026` |
| 6 | `CACHE_BIT_UP_WATER` | String | 缓存位上架水位 | `20029` |
| 7 | `CACHE_BIT_DOWM_WATER` | String | 缓存位下架水位 | `20030` |
| 8 | `DOWNLOAD_BANDWITH` | String | 下载带宽参数 | `20031` |
| 9 | `IS_Q1P_SCENE` | String | 是否Q1P场景 | `20032` |
| 10 | `SYNC_PART_SYSTEM` | String | 是否按照配置的同步系统进行同步 | `20033` |
| 11 | `AUTO_UPDATE_ROMS_INTERVAL` | String | ROMS更新时间 | `20033` |
| 12 | `AUTO_UPDATE_ROMS_LAST_TIME` | String | 是否Q1P场景 | `20034` |
| 13 | `CARRIER_TYPE_INFO_SUPPORT` | String | 载具结构参数是否分组 | `20035` |
| 14 | `CARRIER_TYPE_INFO_ID_MAX` | String | 载具结构参数是否分组 | `20036` |
| 15 | `CARRIER_TYPE_INFO_GROUP_MAX` | String | 载具结构参数是否分组 | `20037` |
| 16 | `SYSPARAM_BERTH_HEAT_CALCULATE` | String | 是否计算储位热度 | `10071` |
| 17 | `SYSPARAM_BERTH_HEAT_LEVEL` | String | 储位热度级别划分 | `10072` |
| 18 | `SEND_AMR_INFO_MILLS` | String | 推送AMR信息时间间隔 | `10073` |
| 19 | `JWT_EXPIRE_TIME_DAY` | String | JWT过期时间单位：天 | `10074` |
| 20 | `RWCS_ENABLE_STATUS` | String | 是否启用RWCS | `30055` |

<a id="opensdkcmsconstants-license-sale-item"></a>
### OpenSdkCmsConstants.LICENSE_SALE_ITEM

> 路径类型

| # | 字段名 | 类型 | 说明 | 值 |
| --- | --- | --- | --- | --- |
| 1 | `ROBOT_NUM` | String |  | `robot_num` |
| 2 | `MAP_NUM` | String |  | `map_num` |

<a id="opensdkcmsconstants-ctu-ctrl-area-mode"></a>
### OpenSdkCmsConstants.CTU_CTRL_AREA_MODE

> 车数管控区 控制模式：0.最大作业车数，1.最大途径车数；2.两者皆有

| # | 字段名 | 类型 | 说明 | 值 |
| --- | --- | --- | --- | --- |
| 1 | `MAX_WORKING_AMR` | String |  | `0` |
| 2 | `MAX_PASSING_AMR` | String |  | `1` |
| 3 | `BOTH` | String |  | `2` |

<a id="opensdkcmsconstants-ctu-ctrl-area-subtype"></a>
### OpenSdkCmsConstants.CTU_CTRL_AREA_SUBTYPE

> 车数管控区 功能：2:车数控制 3:优先作业 4:车数控制、优先作业(兼有)

| # | 字段名 | 类型 | 说明 | 值 |
| --- | --- | --- | --- | --- |
| 1 | `COUNT_CONTROL` | String |  | `2` |
| 2 | `PRIORITY_WORKING` | String |  | `3` |

<a id="opensdkcmsconstants-task-status"></a>
### OpenSdkCmsConstants.TASK_STATUS

> 热力图任务状态

| # | 字段名 | 类型 | 说明 | 值 |
| --- | --- | --- | --- | --- |
| 1 | `SEND_EXCEPTION` | String |  | `0` |
| 2 | `TASK_START` | String |  | `2` |
| 3 | `TASK_CANCEL` | String |  | `5` |
| 4 | `TASK_END` | String |  | `9` |

<a id="opensdkcmsconstants-amr-docking-data-type"></a>
### OpenSdkCmsConstants.AMR_DOCKING_DATA_TYPE

> AMR对接数据类型

| # | 字段名 | 类型 | 说明 | 值 |
| --- | --- | --- | --- | --- |
| 1 | `STATION` | String |  | `station_property` |
| 2 | `BOX` | String |  | `box_property` |

<a id="opensdkcmsconstants-bin-check-status"></a>
### OpenSdkCmsConstants.BIN_CHECK_STATUS

> 仓位校验状态

| # | 字段名 | 类型 | 说明 | 值 |
| --- | --- | --- | --- | --- |
| 1 | `NONE` | String | 无状态，未执行过任务 | `0` |
| 2 | `NORMAL` | String | 正常状态 | `1` |
| 3 | `EXCEPTION` | String | 异常状态 | `2` |

<a id="opensdkcmsconstants-map-arg-code"></a>
### OpenSdkCmsConstants.MAP_ARG_CODE

> 地图参数

| # | 字段名 | 类型 | 说明 | 值 |
| --- | --- | --- | --- | --- |
| 1 | `AREA_CAT` | String | 地图 | `3.2` |

<a id="opensdkcmsconstants-manualmaintain"></a>
### OpenSdkCmsConstants.ManualMaintain

> 手动维保数据字段节点

| # | 字段名 | 类型 | 说明 | 值 |
| --- | --- | --- | --- | --- |
| 1 | `MAINTENANCE_RELATIONSHIP` | String | 维保系统与部件映射关系 | `dict.manualMaintain.maintenanceRelationship` |

<a id="opensdkcmsconstants-alarm-classification"></a>
### OpenSdkCmsConstants.ALARM_CLASSIFICATION

| # | 字段名 | 类型 | 说明 | 值 |
| --- | --- | --- | --- | --- |
| 1 | `FAULT` | String |  | `0` |
| 2 | `JOURNAL` | String |  | `1` |
| 3 | `ALARM` | String |  | `2` |

<a id="opensdkcmsconstants-maparguments"></a>
### OpenSdkCmsConstants.MapArguments

| # | 字段名 | 类型 | 说明 | 值 |
| --- | --- | --- | --- | --- |
| 1 | `AMRCATEGORY_FOR_AMR_NUM_CTL_AREA` | String | 车数管控区车型固定参数 | `mapArguments.fixed.amrCategoryForArea` |

<a id="opensdkcmsconstants-strategy-type"></a>
### OpenSdkCmsConstants.STRATEGY_TYPE

> 策略类型

| # | 字段名 | 类型 | 说明 | 值 |
| --- | --- | --- | --- | --- |
| 1 | `CROSS_FLOOR` | String | 跨地图充电 | `2` |

<a id="opensdkcmsconstants-network-access"></a>
### OpenSdkCmsConstants.NETWORK_ACCESS

> AMR网络接入方式

| # | 字段名 | 类型 | 说明 | 值 |
| --- | --- | --- | --- | --- |
| 1 | `WIRELESS` | String | 无线 | `WIRELESS` |

<a id="opensdkcmsconstants-route-lable"></a>
### OpenSdkCmsConstants.ROUTE_LABLE

> routeLable固定类型

| # | 字段名 | 类型 | 说明 | 值 |
| --- | --- | --- | --- | --- |
| 1 | `SITE_DEFAULT` | String | 关联位置 | `SITE_DEFAULT` |

<a id="opensdkcmsconstants-mqtt-topic"></a>
### OpenSdkCmsConstants.MQTT_TOPIC

> 对应slamMapVersion的dataType常量 \*

| # | 字段名 | 类型 | 说明 | 值 |
| --- | --- | --- | --- | --- |
| 1 | `STUDIO_RESOURCE_UPDATE` | String | mapstudio地图变更 | `/rcms/studio/resource` |
| 2 | `MONITOR_RESOURCE_UPDATE` | String | 资源变更通知monitor | `/rcms/monitor/resource` |
| 3 | `RTAS_TASK_INFO` | String |  | `/rtas/status/info` |

<a id="opensdkcmsconstants-shut-down-mode"></a>
### OpenSdkCmsConstants.SHUT_DOWN_MODE

> 关机模式(0-收工后关机,2-立即关机)

| # | 字段名 | 类型 | 说明 | 值 |
| --- | --- | --- | --- | --- |
| 1 | `SHUT_DOWN_AFTER_WORK` | Integer |  | `0` |
| 2 | `SHUT_DOWN_IMMEDIATELY` | Integer |  | `2` |

<a id="opensdkcmsconstants-shutdownstrategyexecutionresult"></a>
### OpenSdkCmsConstants.ShutdownStrategyExecutionResult

> 执行结果

| # | 字段名 | 类型 | 说明 | 值 |
| --- | --- | --- | --- | --- |
| 1 | `ONE_KEY_SHUTDOWN_BAT_LOW_E` | String |  | `-7` |
| 2 | `ONE_KEY_SHUTDOWN_BIND_POD_E` | String |  | `-6` |
| 3 | `ONE_KEY_SHUTDOWN_STAY_E` | String |  | `-5` |
| 4 | `ONE_KEY_SHUTDOWN_ACTION_E` | String |  | `-4` |
| 5 | `ONE_KEY_SHUTDOWN_WORKING_E` | String |  | `-3` |
| 6 | `ONE_KEY_SHUTDOWN_LOW_BATTERY_E` | String |  | `-2` |
| 7 | `ONE_KEY_SHUTDOWN_CARGO_E` | String |  | `-1` |
| 8 | `ONE_KEY_SHUTDOWN_DFT` | String |  | `0` |
| 9 | `ONE_KEY_SHUTDOWN_BUILD_CMD` | String |  | `3` |

<a id="opensdkcmsconstants-spitype"></a>
### OpenSdkCmsConstants.SpiType

| # | 字段名 | 类型 | 说明 | 值 |
| --- | --- | --- | --- | --- |
| 1 | `POD_EXPORT` | String |  | `POD_EXPORT` |
| 2 | `POD_IMPORT` | String |  | `POD_IMPORT` |
| 3 | `BOX_EXPORT` | String |  | `BOX_EXPORT` |
| 4 | `BOX_IMPORT` | String |  | `BOX_IMPORT` |
| 5 | `SITE_EXPORT` | String |  | `SITE_EXPORT` |
| 6 | `SITE_IMPORT` | String |  | `SITE_IMPORT` |
| 7 | `BIN_EXPORT` | String |  | `BIN_EXPORT` |
| 8 | `BIN_IMPORT` | String |  | `BIN_IMPORT` |
| 9 | `RACK_EXPORT` | String |  | `RACK_EXPORT` |
| 10 | `RACK_IMPORT` | String |  | `RACK_IMPORT` |
| 11 | `CHANNEL_IMPORT` | String |  | `CHANNEL_IMPORT` |
| 12 | `CHANNEL_GENERATE` | String |  | `CHANNEL_GENERATE` |
| 13 | `STACK_IMPORT` | String |  | `STACK_IMPORT` |
| 14 | `EQP_IMPORT` | String |  | `EQP_IMPORT` |
| 15 | `ALARM_LOG_EXPORT` | String |  | `ALARM_LOG_EXPORT` |
| 16 | `UPDATE_BIN_TYPE` | String |  | `UPDATE_BIN_TYPE` |

<a id="opensdktasbaseconstants"></a>
## OpenSdkTasBaseConstants

基线类：`robot.glory.tas.common.constant.TasBaseConstants`

| 项目 | 内容 |
| --- | --- |
| 字段总数 | 103 |
| 继承来源 | `TasBaseConstants` |

| # | 字段名 | 类型 | 说明 | 值 |
| --- | --- | --- | --- | --- |
| 1 | `YES` | Integer |  | `1` |
| 2 | `NO` | Integer |  | `0` |
| 3 | `DOWNLOAD_BIGDATA_LIMIT_PAGE` | String |  | `300000` |
| 4 | `SPECIAL_PATTERN` | Pattern | 特殊字符匹配 | ``Pattern.compile("^[^`~!@#$^&()=\|{}':;',\\[\\].<>《》/?~！@#￥……&（）——\|{}【】‘；：”“'。，、？]+$")`` |
| 5 | `NUM_OR_LETTER_PATTERN` | Pattern | 特殊字符匹配 | `Pattern.compile("^[A-Za-z0-9]+")` |
| 6 | `NUMBER_PATTERN` | Pattern | 特殊字符匹配 | `Pattern.compile("^-?[0-9]+")` |
| 7 | `CONFIG_FILE_PATH_PREFIX` | String | 特殊字符匹配 | `process/config/` |
| 8 | `MQTT_TOPIC_MONITOR` | String |  | `/rtas/status/info` |
| 9 | `ALL` | String |  | `all` |
| 10 | `KEY_SPLIT_MARK_KEY` | String |  | `@` |
| 11 | `DETECT_GET` | String |  | `1` |
| 12 | `DETECT_PUT` | String |  | `2` |
| 13 | `DETECT_LMR` | String | 潜伏车探测货码 | `2` |
| 14 | `LIFT_NOT_BIND` | String | createTime: 2024/6/24 11:08 | `1` |
| 15 | `TAS_SCHEDULED_JOB_HANDLE` | String | 定时任务执行器 | `TasScheduledJob.handle` |
| 16 | `ADJUST_TASK_STRATEGY_LEFT` | String | CTU冷热度理库存放策略：1.热度从左到右依次降低；2.认读从右往做依次降低; | `1` |
| 17 | `ADJUST_TASK_STRATEGY_RIGHT` | String | CTU冷热度理库存放策略：1.热度从左到右依次降低；2.认读从右往做依次降低; | `2` |
| 18 | `AUTO_ADJUST_PREFIX` | String | CTU冷热度理库存放策略：1.热度从左到右依次降低；2.认读从右往做依次降低; | `AUTO_ADJUST_` |
| 19 | `UPDATE_TASK_TYPE_PICK_STATION` | String | CTU冷热度理库存放策略：1.热度从左到右依次降低；2.认读从右往做依次降低; | `pickStation` |

<a id="opensdktasbaseconstants-rcs-msg-rcv-req-type"></a>
### OpenSdkTasBaseConstants.RCS_MSG_RCV_REQ_TYPE

> RCS上报消息请求类型

| # | 字段名 | 类型 | 说明 | 值 |
| --- | --- | --- | --- | --- |
| 1 | `TASK_START` | String | 任务开始 | `TASK_START` |
| 2 | `GET_CARRIER` | String | 已取货 | `GET_CARRIER` |
| 3 | `LEAVE_START_POS` | String | 走出储位 | `LEAVE_START_POS` |
| 4 | `MOVE_INTO_QUEUE` | String | 进入排队区 | `MOVE_INTO_QUEUE` |
| 5 | `MOVE_INTO_WORKSTATION` | String | 进入工作台 | `MOVE_INTO_WORKSTATION` |
| 6 | `TASK_COMPLETE` | String | 任务完成 | `TASK_COMPLETE` |
| 7 | `TASK_CANCEL` | String | 任务取消 | `TASK_CANCEL` |
| 8 | `TASK_INTERRUPT` | String | 任务打断 | `TASK_INTERRUPT` |
| 9 | `DETECT_CARRIER` | String | 探测上报 | `DETECT_CARRIER` |
| 10 | `AMR_TO_NEW_MAP` | String | 切换地图 | `AMR_TO_NEW_MAP` |
| 11 | `ACTUATOR_ACTION_FINISH` | String | 执行机构完成 | `ACTUATOR_ACTION_FINISH` |
| 12 | `TRAFFIC_APPLICATION` | String | 申请开门/关门 | `TRAFFIC_APPLICATION` |
| 13 | `TRAFFIC_PERMISSION` | String | 交通申请通过 | `TRAFFIC_PERMISSION` |
| 14 | `TASK_APPLY_REPORT` | String | 申请任务继续 | `TASK_APPLY_REPORT` |
| 15 | `TASK_CONTINUE_PERMISSION` | String | 任务继续允许通过 | `TASK_CONTINUE_PERMISSION` |
| 16 | `CTU_WORKSTATION_APPLICATION` | String | 申请工作站 | `CTU_WORKSTATION_APPLICATION` |
| 17 | `CTU_WORKSTATION_PERMISSION` | String | 申请工作站允许通过 | `CTU_WORKSTATION_PERMISSION` |
| 18 | `ALLOC_WALL_APPLY` | String | 申请分播位 | `ALLOC_WALL_APPLY` |
| 19 | `ZONE_BANISH_REPLY` | String | 区域驱离指令回馈 | `ZONE_BANISH_REPLY` |
| 20 | `ZONE_HOMING_REPLY` | String | 区域归巢指令回馈 | `ZONE_HOMING_REPLY` |
| 21 | `TRAFFIC_LIGHT` | String | 红绿灯 | `TRAFFIC_LIGHT` |
| 22 | `RESUME_ACTUATOR_REQ` | String | 恢复执行机构动作 | `RESUME_ACTUATOR_REQ` |
| 23 | `APPLY_BEFORE_GET` | String | 取货前 | `APPLY_BEFORE_GET` |
| 24 | `APPLY_BEFORE_PUT` | String | 放货前 | `APPLY_BEFORE_PUT` |
| 25 | `APPLY_AFTER_GET` | String | 取货后 | `APPLY_AFTER_GET` |
| 26 | `APPLY_AFTER_PUT` | String | 放货后 | `APPLY_AFTER_PUT` |
| 27 | `APPLY_DETECT` | String | 货物探测 | `APPLY_DETECT` |
| 28 | `APPLY_BEGIN_DOCKING` | String | 开始对接 | `APPLY_BEGIN_DOCKING` |
| 29 | `APPLY_END_DOCKING` | String | 完成对接 | `APPLY_END_DOCKING` |

<a id="opensdktasbaseconstants-third-msg-rcv-req-type"></a>
### OpenSdkTasBaseConstants.THIRD_MSG_RCV_REQ_TYPE

> 第三方上报消息请求类型

| # | 字段名 | 类型 | 说明 | 值 |
| --- | --- | --- | --- | --- |
| 1 | `SUBMIT` | String | 任务下发 | `SUBMIT` |
| 2 | `CANCEL` | String | 任务取消 | `CANCEL` |
| 3 | `GROUP` | String | 任务组 | `GROUP` |
| 4 | `CONTINUE` | String | 任务继续 | `CONTINUE` |
| 5 | `MANUAL` | String | 人工完成 | `MANUAL` |
| 6 | `TRIGGER` | String | 消息触发 | `TRIGGER` |
| 7 | `CANCEL_RETURN` | String | 取消回库 | `CANCEL_RETURN` |

<a id="opensdktasbaseconstants-rcs-msg-send-rsp-type"></a>
### OpenSdkTasBaseConstants.RCS_MSG_SEND_RSP_TYPE

> 发送RCS消息请求类型

| # | 字段名 | 类型 | 说明 | 值 |
| --- | --- | --- | --- | --- |
| 1 | `MOVE_CARRIER` | String | 搬运任务 | `MOVE_CARRIER` |
| 2 | `MOVE_AMR` | String | 移动机器人 | `MOVE_AMR` |
| 3 | `MOVE_COLLECT` | String | 移动接料 | `MOVE_COLLECT` |
| 4 | `MOVE_DELIVERY` | String | 移动送料 | `MOVE_DELIVERY` |
| 5 | `MOVE_LOAD` | String | 移载移动 | `MOVE_LOAD` |
| 6 | `AMR_CHANGE_MAP` | String | 切换地图 | `AMR_CHANGE_MAP` |
| 7 | `ACTUATOR_ACTION` | String | 执行机构动作 | `ACTUATOR_ACTION` |
| 8 | `TRAFFIC_PERMISSION_REQ` | String | 交通申请通过 | `TRAFFIC_PERMISSION_REQ` |
| 9 | `CANCEL_TASK` | String | 任务取消 | `CANCEL_TASK` |

<a id="opensdktasbaseconstants-data-type"></a>
### OpenSdkTasBaseConstants.DATA_TYPE

> 数据类型

| # | 字段名 | 类型 | 说明 | 值 |
| --- | --- | --- | --- | --- |
| 1 | `TASK_STATUS` | String | 子任务状态 | `1` |
| 2 | `AREA_LOCK` | String | 区域封锁 | `2` |
| 3 | `SITE_CARRIER_STATUS` | String | 站点载具状态 | `3` |
| 4 | `TASK_CHAIN_INFO` | String | 任务链信息 | `4` |
| 5 | `BIN_CARRIER_STATUS` | String | 仓位载具状态 | `5` |
| 6 | `BIND_BATCH` | String | 批量绑定信息 | `6` |
| 7 | `BIN_STATUS` | String | 仓位状态 | `7` |
| 8 | `MAINTENANCE_AREA` | String | STU维修区 | `8` |
| 9 | `EXTRA_MESSAGE` | String | 扩展信息 | `99` |

<a id="opensdktasbaseconstants-bind-type"></a>
### OpenSdkTasBaseConstants.BIND_TYPE

| # | 字段名 | 类型 | 说明 | 值 |
| --- | --- | --- | --- | --- |
| 1 | `UNBIND` | String | 解绑 | `0` |
| 2 | `BIND` | String | 绑定 | `1` |

<a id="opensdktasbaseconstants-scriptlangtype"></a>
### OpenSdkTasBaseConstants.ScriptLangType

| # | 字段名 | 类型 | 说明 | 值 |
| --- | --- | --- | --- | --- |
| 1 | `GROOVY` | String |  | `groovy` |

<a id="opensdktasbaseconstants-actiontype"></a>
### OpenSdkTasBaseConstants.ActionType

| # | 字段名 | 类型 | 说明 | 值 |
| --- | --- | --- | --- | --- |
| 1 | `MOVE` | String | 设备移动 | `0` |
| 2 | `LIFT` | `Set<String>` | 举升载具 | `Set.of("32", "49")` |
| 3 | `TRANSPORT` | String | 搬货架 | `4` |
| 4 | `DOWN` | `Set<String>` | 放载具 | `Set.of("6", "51")` |

<a id="opensdktasbaseconstants-cancelfromtype"></a>
### OpenSdkTasBaseConstants.CancelFromType

| # | 字段名 | 类型 | 说明 | 值 |
| --- | --- | --- | --- | --- |
| 1 | `SUBTASK` | String | 从子任务取消完成后取消 | `1` |
| 2 | `ORDER` | String | 从任务单完成状态取消 | `2` |

<a id="opensdktasbaseconstants-ctudocktaskstage"></a>
### OpenSdkTasBaseConstants.CtuDockTaskStage

| # | 字段名 | 类型 | 说明 | 值 |
| --- | --- | --- | --- | --- |
| 1 | `Take` | Integer | CTU潜伏接驳取货阶段 | `1` |
| 2 | `Put` | Integer | CTU潜伏接驳放货阶段 | `2` |

<a id="opensdktasbaseconstants-analyse"></a>
### OpenSdkTasBaseConstants.ANALYSE

| # | 字段名 | 类型 | 说明 | 值 |
| --- | --- | --- | --- | --- |
| 1 | `CARRIER` | String | 申请载具 | `analyse.findCarrier` |
| 2 | `SITE` | String | 申请站点 | `analyse.findSite` |
| 3 | `BIN` | String | 申请仓位 | `analyse.findBin` |
| 4 | `STACK` | String | 申请巷道 | `analyse.findStack` |
| 5 | `LINK` | String | 查找交接点 | `analyse.findLink` |

<a id="opensdktasbaseconstants-extravalues"></a>
### OpenSdkTasBaseConstants.ExtraValues

| # | 字段名 | 类型 | 说明 | 值 |
| --- | --- | --- | --- | --- |
| 1 | `ROLL_INFO` | String |  | `rollInfo` |
| 2 | `MULTI_DST_OPT` | String |  | `multiDstOpt` |

<a id="opensdktasbaseconstants-thirdeqpt"></a>
### OpenSdkTasBaseConstants.ThirdEqpt

> 第三方外设通知路径

| # | 字段名 | 类型 | 说明 | 值 |
| --- | --- | --- | --- | --- |
| 1 | `INTER_METHOD_PATH` | String | 接口方法 | `/eqpt` |

<a id="opensdktasbaseconstants-businessnotifytopic"></a>
### OpenSdkTasBaseConstants.BusinessNotifyTopic

| # | 字段名 | 类型 | 说明 | 值 |
| --- | --- | --- | --- | --- |
| 1 | `AMR_ALARM` | String | 机器人告警 | `/rtas/business/notify/amrAlarm` |
| 2 | `TASK_ALARM` | String | 任务告警 | `/rtas/business/notify/taskAlarm` |
| 3 | `CLEAR_CARRIER` | String | 一键抹除载具 | `/rtas/business/notify/clearCarrier` |
| 4 | `ZONE_BANISH` | String | 区域驱离 | `/rtas/business/notify/zoneBanish` |
| 5 | `ZONE_HOMING` | String | 区域归巢 | `/rtas/business/notify/zoneHoming` |
| 6 | `WORKSTATION_CHECK_CARRIER` | String | 工作站料箱入库校验 | `/rtas/business/notify/workstationCheckCarrier` |
| 7 | `ZONE_BLOCK` | String | 区域封锁 | `/rtas/business/notify/zoneBlock` |

<a id="opensdktasbaseconstants-processdefinitiontype"></a>
### OpenSdkTasBaseConstants.ProcessDefinitionType

| # | 字段名 | 类型 | 说明 | 值 |
| --- | --- | --- | --- | --- |
| 1 | `SUB_SCENE` | String | 子场景 | `0` |
| 2 | `SUBPROCESS` | String | 子流程 | `1` |
| 3 | `TEMPLATE` | String | 搬运主流程 | `2` |
| 4 | `WMS_TEMPLATE` | String | WMS主流程 | `3` |

<a id="opensdktasbasecontext"></a>
## OpenSdkTasBaseContext

基线类：`robot.glory.tas.common.constant.TasBaseContext`

| 项目 | 内容 |
| --- | --- |
| 字段总数 | 1 |
| 继承来源 | `TasBaseContext` |

| # | 字段名 | 类型 | 说明 |
| --- | --- | --- | --- |
| 1 | `manager` | TasBaseContext |  |
