---
title: "结果对象"
section: "基线类封装"
type: category
source: "https://192.168.6.21/web/rcs/docs/sdk/#结果对象"
items: ["OpenSdkBanishResult", "OpenSdkBanishResult.Data", "OpenSdkBaseResult", "OpenSdkBlockadeResult", "OpenSdkBlockadeResult.Data", "OpenSdkCancelResult", "OpenSdkCancelResult.Data", "OpenSdkCarrierQueryResult", "OpenSdkCarrierQueryResult.ResultData", "OpenSdkContinueResult", "OpenSdkContinueResult.Data", "OpenSdkGroupResult", "OpenSdkGroupResult.Data", "OpenSdkHomingResult", "OpenSdkHomingResult.Data", "OpenSdkPauseResult", "OpenSdkPauseResult.Data", "OpenSdkPreTaskResult", "OpenSdkPreTaskResult.Data", "OpenSdkPriorityResult", "OpenSdkPriorityResult.Data", "OpenSdkResult", "OpenSdkResultV3", "OpenSdkRobotQueryResult", "OpenSdkRobotQueryResult.ResultData", "OpenSdkRobotQueryResult.RobotStatus", "OpenSdkRobotQueryResult.Warnings", "OpenSdkRobotResult", "OpenSdkRobotResult.StatusInfo", "OpenSdkRobotResult.Target", "OpenSdkRobotResult.Alarm", "OpenSdkRobotResult.LmrInfo", "OpenSdkRobotResult.FmrInfo", "OpenSdkRobotResult.CtuInfo", "OpenSdkRobotResult.ActuatorInfo", "OpenSdkRobotResult.CmrInfo", "OpenSdkRobotResult.BinList", "OpenSdkRobotResult.Bin", "OpenSdkRobotResult.LoadStatus", "OpenSdkSubmitResult", "OpenSdkSubmitResult.Data", "OpenSdkTaskQueryResult", "OpenSdkTaskQueryResult.ResultData", "OpenSdkTaskQueryResult.Waring", "OpenSdkWcsNotifyResult"]
tags: ["结果对象"]
---

<a id="结果对象"></a>
# 结果对象

> 分区: 基线类封装 · 条目: 45 · 原页锚点: `结果对象`

## 目录

| 条目 | 说明 |
| --- | --- |
| [`OpenSdkBanishResult`](#opensdkbanishresult) | 基线类：robot.glory.tas.frame.model.robot.msg.gbt.zone.dto.result.BanishResult |
| [↳ `OpenSdkBanishResult.Data`](#opensdkbanishresult-data) | 字段2个: banishCode, extra |
| [`OpenSdkBaseResult`](#opensdkbaseresult) | 基线类：robot.glory.framework.core.common.BaseResult |
| [`OpenSdkBlockadeResult`](#opensdkblockaderesult) | 基线类：robot.glory.tas.frame.model.robot.msg.gbt.zone.dto.result.BlockadeResult |
| [↳ `OpenSdkBlockadeResult.Data`](#opensdkblockaderesult-data) | 字段1个: extra |
| [`OpenSdkCancelResult`](#opensdkcancelresult) | 基线类：robot.glory.tas.frame.model.task.dto.result.CancelResult |
| [↳ `OpenSdkCancelResult.Data`](#opensdkcancelresult-data) | 字段2个: robotTaskCode, extra |
| [`OpenSdkCarrierQueryResult`](#opensdkcarrierqueryresult) | 基线类：robot.glory.tas.frame.model.item.msg.gbt.query.dto.result.CarrierQueryResult |
| [↳ `OpenSdkCarrierQueryResult.ResultData`](#opensdkcarrierqueryresult-resultdata) | 字段11个: carrierCode, robotTaskCode, siteCode, siteName, x, y, carrierDir, carrierStatus … |
| [`OpenSdkContinueResult`](#opensdkcontinueresult) | 基线类：robot.glory.tas.frame.model.task.dto.result.ContinueResult |
| [↳ `OpenSdkContinueResult.Data`](#opensdkcontinueresult-data) | 字段3个: robotTaskCode, nextSeq, extra |
| [`OpenSdkGroupResult`](#opensdkgroupresult) | 基线类：robot.glory.tas.frame.model.task.dto.result.GroupResult |
| [↳ `OpenSdkGroupResult.Data`](#opensdkgroupresult-data) | 字段2个: robotTaskCode, extra |
| [`OpenSdkHomingResult`](#opensdkhomingresult) | 基线类：robot.glory.tas.frame.model.robot.msg.gbt.zone.dto.result.HomingResult |
| [↳ `OpenSdkHomingResult.Data`](#opensdkhomingresult-data) | 字段3个: homingCode, robotCount, extra |
| [`OpenSdkPauseResult`](#opensdkpauseresult) | 基线类：robot.glory.tas.frame.model.robot.msg.gbt.zone.dto.result.PauseResult |
| [↳ `OpenSdkPauseResult.Data`](#opensdkpauseresult-data) | 字段1个: extra |
| [`OpenSdkPreTaskResult`](#opensdkpretaskresult) | 基线类：robot.glory.tas.frame.model.task.dto.result.PreTaskResult |
| [↳ `OpenSdkPreTaskResult.Data`](#opensdkpretaskresult-data) | 字段2个: robotTaskCode, extra |
| [`OpenSdkPriorityResult`](#opensdkpriorityresult) | 基线类：robot.glory.tas.frame.model.task.dto.result.PriorityResult |
| [↳ `OpenSdkPriorityResult.Data`](#opensdkpriorityresult-data) | 字段2个: robotTaskCode, extra |
| [`OpenSdkResult`](#opensdkresult) | 基线类：robot.glory.tas.frame.model.common.dto.result.Result |
| [`OpenSdkResultV3`](#opensdkresultv3) | 基线类：robot.glory.tas.frame.msg.v3.api.result.ResultV3 |
| [`OpenSdkRobotQueryResult`](#opensdkrobotqueryresult) | 基线类：robot.glory.tas.frame.model.robot.msg.gbt.query.dto.result.RobotQueryResult |
| [↳ `OpenSdkRobotQueryResult.ResultData`](#opensdkrobotqueryresult-resultdata) | 字段14个: singleRobotCode, robotDir, robotIp, mapCode, battery, x, y, speed … |
| [↳ `OpenSdkRobotQueryResult.RobotStatus`](#opensdkrobotqueryresult-robotstatus) | 字段7个: abnormal, charging, network, taskable, manual, emergency, extra |
| [↳ `OpenSdkRobotQueryResult.Warnings`](#opensdkrobotqueryresult-warnings) | 字段6个: taskWarnCode, singleRobotCode, startTime, errorCode, errorMsg, extra |
| [`OpenSdkRobotResult`](#opensdkrobotresult) | 基线类：robot.glory.tas.frame.model.robot.msg.rcs.send.api.query.result.RobotResult |
| [↳ `OpenSdkRobotResult.StatusInfo`](#opensdkrobotresult-statusinfo) | 字段19个: amrCode, ip, cooX, cooY, direction, battery, speed, signalLevel … |
| [↳ `OpenSdkRobotResult.Target`](#opensdkrobotresult-target) | 字段3个: cooX, cooY, distance |
| [↳ `OpenSdkRobotResult.Alarm`](#opensdkrobotresult-alarm) | 字段2个: mainCode, subCode |
| [↳ `OpenSdkRobotResult.LmrInfo`](#opensdkrobotresult-lmrinfo) | 字段4个: carrierCode, carrierDir, weight, loadStatus |
| [↳ `OpenSdkRobotResult.FmrInfo`](#opensdkrobotresult-fmrinfo) | 字段1个: carrierCode |
| [↳ `OpenSdkRobotResult.CtuInfo`](#opensdkrobotresult-ctuinfo) | 字段2个: actuatorInfo, binList |
| [↳ `OpenSdkRobotResult.ActuatorInfo`](#opensdkrobotresult-actuatorinfo) | 字段4个: height, carrierCode, binCode, actTheta |
| [↳ `OpenSdkRobotResult.CmrInfo`](#opensdkrobotresult-cmrinfo) | 字段1个: binList |
| [↳ `OpenSdkRobotResult.BinList`](#opensdkrobotresult-binlist) | 字段4个: row, column, level, bin |
| [↳ `OpenSdkRobotResult.Bin`](#opensdkrobotresult-bin) | 字段4个: rowCount, colCount, levelCount, carrierCode |
| [↳ `OpenSdkRobotResult.LoadStatus`](#opensdkrobotresult-loadstatus) | 字段2个: storageId, status |
| [`OpenSdkSubmitResult`](#opensdksubmitresult) | 基线类：robot.glory.tas.frame.model.task.dto.result.SubmitResult |
| [↳ `OpenSdkSubmitResult.Data`](#opensdksubmitresult-data) | 字段2个: robotTaskCode, extra |
| [`OpenSdkTaskQueryResult`](#opensdktaskqueryresult) | 基线类：robot.glory.tas.frame.model.task.msg.gbt.api.query.dto.result.TaskQueryResult |
| [↳ `OpenSdkTaskQueryResult.ResultData`](#opensdktaskqueryresult-resultdata) | 字段10个: robotTaskCode, taskType, targetRoute, initPriority, deadline, taskStatus, waring, singleRobot… |
| [↳ `OpenSdkTaskQueryResult.Waring`](#opensdktaskqueryresult-waring) | 字段6个: taskWarnCode, startTime, singleRobotCode, errorCode, errorMsg, extra |
| [`OpenSdkWcsNotifyResult`](#opensdkwcsnotifyresult) | 基线类：robot.glory.tas.frame.model.eqpt.msg.wcs.spi.result.WcsNotifyResult |

<a id="opensdkbanishresult"></a>
<a id="result-opensdkbanishresult"></a>
## OpenSdkBanishResult

基线类：`robot.glory.tas.frame.model.robot.msg.gbt.zone.dto.result.BanishResult`

| # | 字段名 | 字段类型 | 解释 |
| --- | --- | --- | --- |
| 1 | code | String | 专用消息码 |
| 2 | message | String | 消息内容 |
| 3 | data | [Data](#opensdkbanishresult-data) | 返回参数 |

<a id="opensdkbanishresult-data"></a>
### OpenSdkBanishResult.Data

| # | 字段名 | 类型 | 说明 |
| --- | --- | --- | --- |
| 1 | `banishCode` | String | 驱离指令编号 |
| 2 | `extra` | [OpenSdkExtra](info.md#info-opensdkextra) | 自定义扩展字段 |

<a id="opensdkbaseresult"></a>
<a id="result-opensdkbaseresult"></a>
## OpenSdkBaseResult

基线类：`robot.glory.framework.core.common.BaseResult`

| # | 字段名 | 字段类型 | 解释 |
| --- | --- | --- | --- |
| 1 | code | String | 消息码 |
| 2 | errorCode | String | 统一错误编号 |
| 3 | message | String | 提示语 |
| 4 | data | T | 返回数据 |

<a id="opensdkblockaderesult"></a>
<a id="result-opensdkblockaderesult"></a>
## OpenSdkBlockadeResult

基线类：`robot.glory.tas.frame.model.robot.msg.gbt.zone.dto.result.BlockadeResult`

| # | 字段名 | 字段类型 | 解释 |
| --- | --- | --- | --- |
| 1 | code | String | 专用消息码 |
| 2 | message | String | 消息内容 |
| 3 | errorCode | String | 错误编号 |
| 4 | data | [Data](#opensdkblockaderesult-data) | 返回参数 |

<a id="opensdkblockaderesult-data"></a>
### OpenSdkBlockadeResult.Data

| # | 字段名 | 类型 | 说明 |
| --- | --- | --- | --- |
| 1 | `extra` | [OpenSdkExtra](info.md#info-opensdkextra) | 自定义扩展字段 |

<a id="opensdkcancelresult"></a>
<a id="result-opensdkcancelresult"></a>
## OpenSdkCancelResult

基线类：`robot.glory.tas.frame.model.task.dto.result.CancelResult`

| # | 字段名 | 字段类型 | 解释 |
| --- | --- | --- | --- |
| 1 | code | String | 专用消息码 |
| 2 | message | String | 消息内容 |
| 3 | errorCode | String | 错误编号 |
| 4 | data | [Data](#opensdkcancelresult-data) | 返回参数 |

<a id="opensdkcancelresult-data"></a>
### OpenSdkCancelResult.Data

| # | 字段名 | 类型 | 说明 |
| --- | --- | --- | --- |
| 1 | `robotTaskCode` | String | 任务号，全局唯一 |
| 2 | `extra` | [OpenSdkExtra](info.md#info-opensdkextra) | 自定义扩展字段 |

<a id="opensdkcarrierqueryresult"></a>
<a id="result-opensdkcarrierqueryresult"></a>
## OpenSdkCarrierQueryResult

基线类：`robot.glory.tas.frame.model.item.msg.gbt.query.dto.result.CarrierQueryResult`

| # | 字段名 | 字段类型 | 解释 |
| --- | --- | --- | --- |
| 1 | code | String | 消息码 |
| 2 | message | String | 消息内容 |
| 3 | errorCode | String | 错误编号 |
| 4 | data | [ResultData](#opensdkcarrierqueryresult-resultdata) | 返回数据 |

<a id="opensdkcarrierqueryresult-resultdata"></a>
### OpenSdkCarrierQueryResult.ResultData

| # | 字段名 | 字段类型 | 解释 |
| --- | --- | --- | --- |
| 1 | carrierCode | String | 载具编码 |
| 2 | robotTaskCode | String | 机器人任务编码 |
| 3 | siteCode | String | 站点编码 |
| 4 | siteName | String | 站点名称 |
| 5 | x | String | X坐标 |
| 6 | y | String | Y坐标 |
| 7 | carrierDir | Integer | 载具方向 |
| 8 | carrierStatus | String | 载具状态 |
| 9 | binCode | String | 料箱编码 |
| 10 | binName | String | 料箱名称 |
| 11 | robotCode | String | 机器人编码 |

<a id="opensdkcontinueresult"></a>
<a id="result-opensdkcontinueresult"></a>
## OpenSdkContinueResult

基线类：`robot.glory.tas.frame.model.task.dto.result.ContinueResult`

| # | 字段名 | 字段类型 | 解释 | 备注 |
| --- | --- | --- | --- | --- |
| 1 | reqCode | String | 请求编码 |  |
| 2 | messageCode | String | 多语言KEY | @JsonIgnore，用于排查问题 |
| 3 | code | String | 消息码 | @Schema(description = "消息码") |
| 4 | errorCode | String | 统一错误编号 | @Schema(description = "统一错误编号") |
| 5 | message | String | 提示语 | @Schema(description = "提示语") |
| 6 | data | [Data](#opensdkcontinueresult-data) | 返回数据 | @Schema(description = "数据") |

<a id="opensdkcontinueresult-data"></a>
### OpenSdkContinueResult.Data

| # | 字段名 | 类型 | 说明 |
| --- | --- | --- | --- |
| 1 | `robotTaskCode` | String | 任务号，全局唯一 |
| 2 | `nextSeq` | Integer | 执行步骤顺序 |
| 3 | `extra` | [OpenSdkExtra](info.md#info-opensdkextra) | 自定义扩展字段 |

<a id="opensdkgroupresult"></a>
<a id="result-opensdkgroupresult"></a>
## OpenSdkGroupResult

基线类：`robot.glory.tas.frame.model.task.dto.result.GroupResult`

| # | 字段名 | 字段类型 | 解释 |
| --- | --- | --- | --- |
| 1 | code | String | 专用消息码 |
| 2 | message | String | 消息内容 |
| 3 | errorCode | String | 错误编号 |
| 4 | data | [Data](#opensdkgroupresult-data) | 返回参数 |

<a id="opensdkgroupresult-data"></a>
### OpenSdkGroupResult.Data

| # | 字段名 | 类型 | 说明 |
| --- | --- | --- | --- |
| 1 | `robotTaskCode` | String | 任务号，全局唯一 |
| 2 | `extra` | [OpenSdkExtra](info.md#info-opensdkextra) | 自定义扩展字段 |

<a id="opensdkhomingresult"></a>
<a id="result-opensdkhomingresult"></a>
## OpenSdkHomingResult

基线类：`robot.glory.tas.frame.model.robot.msg.gbt.zone.dto.result.HomingResult`

| # | 字段名 | 字段类型 | 解释 |
| --- | --- | --- | --- |
| 1 | code | String | 专用消息码 |
| 2 | message | String | 消息内容 |
| 3 | errorCode | String | 错误编号 |
| 4 | data | [Data](#opensdkhomingresult-data) | 返回参数 |

<a id="opensdkhomingresult-data"></a>
### OpenSdkHomingResult.Data

| # | 字段名 | 类型 | 说明 |
| --- | --- | --- | --- |
| 1 | `homingCode` | String | 归巢指令编号 |
| 2 | `robotCount` | Integer | 接收到归巢指令的AMR数量 |
| 3 | `extra` | [OpenSdkExtra](info.md#info-opensdkextra) | 自定义扩展字段 |

<a id="opensdkpauseresult"></a>
<a id="result-opensdkpauseresult"></a>
## OpenSdkPauseResult

基线类：`robot.glory.tas.frame.model.robot.msg.gbt.zone.dto.result.PauseResult`

| # | 字段名 | 字段类型 | 解释 |
| --- | --- | --- | --- |
| 1 | code | String | 专用消息码 |
| 2 | message | String | 消息内容 |
| 3 | errorCode | String | 错误编号 |
| 4 | data | [Data](#opensdkpauseresult-data) | 返回参数 |

<a id="opensdkpauseresult-data"></a>
### OpenSdkPauseResult.Data

| # | 字段名 | 类型 | 说明 |
| --- | --- | --- | --- |
| 1 | `extra` | [OpenSdkExtra](info.md#info-opensdkextra) | 自定义扩展字段 |

<a id="opensdkpretaskresult"></a>
<a id="result-opensdkpretaskresult"></a>
## OpenSdkPreTaskResult

基线类：`robot.glory.tas.frame.model.task.dto.result.PreTaskResult`

| # | 字段名 | 字段类型 | 解释 |
| --- | --- | --- | --- |
| 1 | code | String | 专用消息码 |
| 2 | message | String | 消息内容 |
| 3 | data | [Data](#opensdkpretaskresult-data) | 返回参数 |

<a id="opensdkpretaskresult-data"></a>
### OpenSdkPreTaskResult.Data

| # | 字段名 | 类型 | 说明 |
| --- | --- | --- | --- |
| 1 | `robotTaskCode` | String | 任务号，全局唯一 |
| 2 | `extra` | [OpenSdkExtra](info.md#info-opensdkextra) | 自定义扩展字段 |

<a id="opensdkpriorityresult"></a>
<a id="result-opensdkpriorityresult"></a>
## OpenSdkPriorityResult

基线类：`robot.glory.tas.frame.model.task.dto.result.PriorityResult`

| # | 字段名 | 字段类型 | 解释 |
| --- | --- | --- | --- |
| 1 | code | String | 专用消息码 |
| 2 | message | String | 消息内容 |
| 3 | errorCode | String | 错误编号 |
| 4 | data | [Data](#opensdkpriorityresult-data) | 返回参数 |

<a id="opensdkpriorityresult-data"></a>
### OpenSdkPriorityResult.Data

| # | 字段名 | 类型 | 说明 |
| --- | --- | --- | --- |
| 1 | `robotTaskCode` | String | 任务号，全局唯一 |
| 2 | `extra` | [OpenSdkExtra](info.md#info-opensdkextra) | 自定义扩展字段 |

<a id="opensdkresult"></a>
<a id="result-opensdkresult"></a>
## OpenSdkResult

基线类：`robot.glory.tas.frame.model.common.dto.result.Result`

| # | 字段名 | 字段类型 | 解释 |
| --- | --- | --- | --- |
| 1 | reqCode | String | 请求编码 |
| 2 | messageCode | String | 多语言KEY，用于排查问题。 |
| 3 | code | String | 消息码 |
| 4 | errorCode | String | 统一错误编号 |
| 5 | message | String | 提示语 |
| 6 | data | T | 返回数据 |

<a id="opensdkresultv3"></a>
## OpenSdkResultV3

基线类：`robot.glory.tas.frame.msg.v3.api.result.ResultV3`

| # | 字段名 | 字段类型 | 解释 |
| --- | --- | --- | --- |
| 1 | reqCode | String | 请求编号，每个请求都要一个唯一编号 |
| 2 | code | String | 返回编号，0：成功，1~N：失败 |
| 3 | message | String | 描述，0：成功，其他的为详细描述 |
| 4 | data | Object | 返回的数据 |

<a id="opensdkrobotqueryresult"></a>
<a id="result-opensdkrobotqueryresult"></a>
## OpenSdkRobotQueryResult

基线类：`robot.glory.tas.frame.model.robot.msg.gbt.query.dto.result.RobotQueryResult`

| # | 字段名 | 字段类型 | 解释 |
| --- | --- | --- | --- |
| 1 | code | String | 消息码 |
| 2 | message | String | 消息内容 |
| 3 | errorCode | String | 错误编号 |
| 4 | data | [ResultData](#opensdkrobotqueryresult-resultdata) | 返回数据 |

<a id="opensdkrobotqueryresult-resultdata"></a>
### OpenSdkRobotQueryResult.ResultData

| # | 字段名 | 字段类型 | 解释 |
| --- | --- | --- | --- |
| 1 | singleRobotCode | String | 机器人编码 |
| 2 | robotDir | Integer | 机器人方向 |
| 3 | robotIp | String | 机器人IP |
| 4 | mapCode | String | 地图编码 |
| 5 | battery | Integer | 电池电量 |
| 6 | x | String | X坐标 |
| 7 | y | String | Y坐标 |
| 8 | speed | Integer | 速度 |
| 9 | robotStatus | [RobotStatus](#opensdkrobotqueryresult-robotstatus) | 机器人状态 |
| 10 | carrierCode | String | 载具编码 |
| 11 | weight | String | 重量 |
| 12 | loadStatus | List&lt;[OpenSdkRobotResult](#result-opensdkrobotresult).[LoadStatus](#opensdkrobotresult-loadstatus)&gt; | 负载状态 |
| 13 | warnings | Collection&lt;[Warnings](#opensdkrobotqueryresult-warnings)&gt; | 告警信息 |
| 14 | extra | Object | 额外参数 |

<a id="opensdkrobotqueryresult-robotstatus"></a>
### OpenSdkRobotQueryResult.RobotStatus

| # | 字段名 | 字段类型 | 解释 |
| --- | --- | --- | --- |
| 1 | abnormal | String | 异常状态 |
| 2 | charging | String | 充电状态 |
| 3 | network | String | 网络状态 |
| 4 | taskable | String | 任务可用状态 |
| 5 | manual | String | 手动模式状态 |
| 6 | emergency | String | 紧急停止状态 |
| 7 | extra | Object | 额外参数 |

<a id="opensdkrobotqueryresult-warnings"></a>
### OpenSdkRobotQueryResult.Warnings

| # | 字段名 | 字段类型 | 解释 |
| --- | --- | --- | --- |
| 1 | taskWarnCode | String | 任务告警编码 |
| 2 | singleRobotCode | String | 机器人编码 |
| 3 | startTime | OffsetDateTime | 开始时间 |
| 4 | errorCode | String | 错误编码 |
| 5 | errorMsg | String | 错误信息 |
| 6 | extra | Object | 额外参数 |

<a id="opensdkrobotresult"></a>
<a id="result-opensdkrobotresult"></a>
## OpenSdkRobotResult

基线类：`robot.glory.tas.frame.model.robot.msg.rcs.send.api.query.result.RobotResult`

| # | 字段名 | 字段类型 | 解释 |
| --- | --- | --- | --- |
| 1 | code | String | 消息码 |
| 2 | message | String | 消息内容 |
| 3 | errorCode | String | 错误编号 |
| 4 | data | List&lt;[StatusInfo](#opensdkrobotresult-statusinfo)&gt; | 状态信息列表 |

<a id="opensdkrobotresult-statusinfo"></a>
### OpenSdkRobotResult.StatusInfo

| # | 字段名 | 字段类型 | 解释 |
| --- | --- | --- | --- |
| 1 | amrCode | String | AMR编码 |
| 2 | ip | String | IP地址 |
| 3 | cooX | String | X坐标 |
| 4 | cooY | String | Y坐标 |
| 5 | direction | String | 方向 |
| 6 | battery | String | 电池电量 |
| 7 | speed | String | 速度 |
| 8 | signalLevel | String | 信号强度 |
| 9 | pause | String | 暂停状态 |
| 10 | reportStatusCode | String | 上报状态编码 |
| 11 | online | String | 在线状态 |
| 12 | operatingMode | String | 操作模式(VDA协议新增) |
| 13 | emergencyStop | String | 紧急停止(VDA协议新增) |
| 14 | target | [Target](#opensdkrobotresult-target) | 目标信息 |
| 15 | alarm | [Alarm](#opensdkrobotresult-alarm) | 告警信息 |
| 16 | lmrInfo | [LmrInfo](#opensdkrobotresult-lmrinfo) | LMR信息 |
| 17 | fmrInfo | [FmrInfo](#opensdkrobotresult-fmrinfo) | FMR信息 |
| 18 | ctuInfo | [CtuInfo](#opensdkrobotresult-ctuinfo) | CTU信息 |
| 19 | cmrInfo | [CmrInfo](#opensdkrobotresult-cmrinfo) | CMR信息 |

<a id="opensdkrobotresult-target"></a>
### OpenSdkRobotResult.Target

| # | 字段名 | 字段类型 | 解释 |
| --- | --- | --- | --- |
| 1 | cooX | String | X坐标 |
| 2 | cooY | String | Y坐标 |
| 3 | distance | String | 距离 |

<a id="opensdkrobotresult-alarm"></a>
### OpenSdkRobotResult.Alarm

| # | 字段名 | 字段类型 | 解释 |
| --- | --- | --- | --- |
| 1 | mainCode | String | 主编码 |
| 2 | subCode | String | 子编码 |

<a id="opensdkrobotresult-lmrinfo"></a>
### OpenSdkRobotResult.LmrInfo

| # | 字段名 | 字段类型 | 解释 |
| --- | --- | --- | --- |
| 1 | carrierCode | String | 载具编码 |
| 2 | carrierDir | String | 载具方向 |
| 3 | weight | String | 重量 |
| 4 | loadStatus | List&lt;[LoadStatus](#opensdkrobotresult-loadstatus)&gt; | 载具状态列表 |

<a id="opensdkrobotresult-fmrinfo"></a>
### OpenSdkRobotResult.FmrInfo

| # | 字段名 | 字段类型 | 解释 |
| --- | --- | --- | --- |
| 1 | carrierCode | String | 载具编码 |

<a id="opensdkrobotresult-ctuinfo"></a>
### OpenSdkRobotResult.CtuInfo

| # | 字段名 | 字段类型 | 解释 |
| --- | --- | --- | --- |
| 1 | actuatorInfo | [ActuatorInfo](#opensdkrobotresult-actuatorinfo) | 执行器信息 |
| 2 | binList | [BinList](#opensdkrobotresult-binlist) | 仓位列表 |

<a id="opensdkrobotresult-actuatorinfo"></a>
### OpenSdkRobotResult.ActuatorInfo

| # | 字段名 | 字段类型 | 解释 |
| --- | --- | --- | --- |
| 1 | height | String | 高度 |
| 2 | carrierCode | String | 载具编码 |
| 3 | binCode | String | 目标货架仓位号 |
| 4 | actTheta | String | 执行机构角度朝向(相对于车体)，单位：deg |

<a id="opensdkrobotresult-cmrinfo"></a>
### OpenSdkRobotResult.CmrInfo

| # | 字段名 | 字段类型 | 解释 |
| --- | --- | --- | --- |
| 1 | binList | [BinList](#opensdkrobotresult-binlist) | 仓位列表 |

<a id="opensdkrobotresult-binlist"></a>
### OpenSdkRobotResult.BinList

| # | 字段名 | 字段类型 | 解释 |
| --- | --- | --- | --- |
| 1 | row | String | 行 |
| 2 | column | String | 列 |
| 3 | level | String | 层 |
| 4 | bin | List&lt;[Bin](info.md#opensdkbaseamrtask-bin)&gt; | 料箱列表 |

<a id="opensdkrobotresult-bin"></a>
### OpenSdkRobotResult.Bin

| # | 字段名 | 字段类型 | 解释 |
| --- | --- | --- | --- |
| 1 | rowCount | String | 行数 |
| 2 | colCount | String | 列数 |
| 3 | levelCount | String | 层数 |
| 4 | carrierCode | String | 载具编码 |

<a id="opensdkrobotresult-loadstatus"></a>
### OpenSdkRobotResult.LoadStatus

| # | 字段名 | 字段类型 | 解释 |
| --- | --- | --- | --- |
| 1 | storageId | String | 仓位ID（单料箱为0，多仓位为0(前)、1(后)以此类推） |
| 2 | status | String | 状态（0-空，1-满） |

<a id="opensdksubmitresult"></a>
<a id="result-opensdksubmitresult"></a>
## OpenSdkSubmitResult

基线类：`robot.glory.tas.frame.model.task.dto.result.SubmitResult`

| # | 字段名 | 字段类型 | 解释 |
| --- | --- | --- | --- |
| 1 | reqCode | String | 请求编码 |
| 2 | messageCode | String | 多语言KEY，用于排查问题 |
| 3 | code | String | 消息码 |
| 4 | errorCode | String | 统一错误编号 |
| 5 | message | String | 提示语 |
| 6 | data | [Data](#opensdksubmitresult-data) | 返回数据 |

<a id="opensdksubmitresult-data"></a>
### OpenSdkSubmitResult.Data

| # | 字段名 | 类型 | 说明 |
| --- | --- | --- | --- |
| 1 | `robotTaskCode` | String | 任务号，全局唯一 |
| 2 | `extra` | [OpenSdkExtra](info.md#info-opensdkextra) | 自定义扩展字段 |

<a id="opensdktaskqueryresult"></a>
<a id="result-opensdktaskqueryresult"></a>
## OpenSdkTaskQueryResult

基线类：`robot.glory.tas.frame.model.task.msg.gbt.api.query.dto.result.TaskQueryResult`

| # | 字段名 | 字段类型 | 解释 |
| --- | --- | --- | --- |
| 1 | code | String | 状态码 |
| 2 | message | String | 消息描述 |
| 3 | errorCode | String | 错误码 |
| 4 | data | [ResultData](#opensdktaskqueryresult-resultdata) | 返回数据对象 |

<a id="opensdktaskqueryresult-resultdata"></a>
### OpenSdkTaskQueryResult.ResultData

| # | 字段名 | 字段类型 | 解释 |
| --- | --- | --- | --- |
| 1 | robotTaskCode | String | 机器人任务号 |
| 2 | taskType | String | 任务类型 |
| 3 | targetRoute | Collection&lt;[OpenSdkTargetRoute](info.md#info-opensdktargetroute)&gt; | 目标路径集合 |
| 4 | initPriority | Integer | 初始优先级 |
| 5 | deadline | OffsetDateTime | 截止时间 |
| 6 | taskStatus | String | 任务状态 |
| 7 | waring | [Waring](#opensdktaskqueryresult-waring) | 告警信息 |
| 8 | singleRobotCode | String | 单机器人编码 |
| 9 | currentSeq | Integer | 当前序号 |
| 10 | extra | Object | 扩展字段 |

<a id="opensdktaskqueryresult-waring"></a>
### OpenSdkTaskQueryResult.Waring

| # | 字段名 | 字段类型 | 解释 |
| --- | --- | --- | --- |
| 1 | taskWarnCode | String | 任务告警编码 |
| 2 | startTime | OffsetDateTime | 开始时间 |
| 3 | singleRobotCode | String | 单机器人编码 |
| 4 | errorCode | String | 错误码 |
| 5 | errorMsg | String | 错误信息 |
| 6 | extra | Object | 扩展字段 |

<a id="opensdkwcsnotifyresult"></a>
<a id="result-opensdkwcsnotifyresult"></a>
## OpenSdkWcsNotifyResult

基线类：`robot.glory.tas.frame.model.eqpt.msg.wcs.spi.result.WcsNotifyResult`

| # | 字段名 | 字段类型 | 解释 |
| --- | --- | --- | --- |
| 1 | reqCode | String | 请求编码 |
| 2 | messageCode | String | 多语言KEY，用于排查问题 |
| 3 | code | String | 消息码 |
| 4 | errorCode | String | 统一错误编号 |
| 5 | message | String | 提示语 |
| 6 | data | T | 返回数据 |
