---
title: "信息对象"
section: "基线类封装"
type: category
source: "https://192.168.6.21/web/rcs/docs/sdk/#信息对象"
items: ["OpenSdkActuatorTask", "OpenSdkAmrModel", "OpenSdkAmrNo", "OpenSdkAmrScriptControlTask", "OpenSdkAngleInfo", "OpenSdkBaseAmrTask", "OpenSdkBaseAmrTask.Carrier", "OpenSdkBaseAmrTask.Task", "OpenSdkBaseAmrTask.Amr", "OpenSdkBaseAmrTask.Bin", "OpenSdkBaseCarrier", "OpenSdkBaseSlot", "OpenSdkCarrierByStrategyDto", "OpenSdkCarrierInfo", "OpenSdkCarrierInfoStructure", "OpenSdkCarrierInfoStructure.OpenSdkCarrierChain", "OpenSdkCarrierInfoStructure.OpenSdkCarrierCrossBeam", "OpenSdkCarrierModel", "OpenSdkCarrierNo", "OpenSdkCarrierNo.OpenSdkSlot", "OpenSdkCarrierNo.OpenSdkStack", "OpenSdkCarrierNo.OpenSdkArea", "OpenSdkChangeMapTask", "OpenSdkChargeTask", "OpenSdkDetectTask", "OpenSdkEqptNo", "OpenSdkEvacuationArea", "OpenSdkEvacuationArea.Data", "OpenSdkEvacuationArea.TargetAreaPos", "OpenSdkEvacuationArea.PosUpLeft", "OpenSdkEvacuationArea.PosDownRight", "OpenSdkEvacuationArea.Attribution", "OpenSdkExtra", "OpenSdkExtra.Bin", "OpenSdkLiftFloorNo", "OpenSdkLiftNo", "OpenSdkLineNo", "OpenSdkLineNo.Segment", "OpenSdkSegmentPoint", "OpenSdkMoveTask", "OpenSdkRouteInfoNo", "OpenSdkSlotBindCarrier", "OpenSdkSlotModel", "OpenSdkSlotNo", "OpenSdkSlotNo.Stack", "OpenSdkSlotNo.Carrier", "OpenSdkSlotNo.Eqpt", "OpenSdkTargetRoute", "OpenSdkTaskChainNo", "OpenSdkTaskReport", "OpenSdkTaskReport.Statistics", "OpenSdkTaskReport.SubTaskInfo", "OpenSdkTaskReport.Work", "OpenSdkTaskReport.ScriptReport", "OpenSdkTaskReport.Interrupt", "OpenSdkTaskReport.Cancel", "OpenSdkTaskReport.FinishInfo", "OpenSdkTaskReport.Carrier", "OpenSdkTaskReport.Task", "OpenSdkTaskReport.Amr", "OpenSdkTaskReport.Bin", "OpenSdkTaskReport.StartPos", "OpenSdkTaskReport.Slot", "OpenSdkTransportTask", "OpenSdkUpdateTask", "OpenSdkUpdateTask.Task", "OpenSdkUpdateTask.Carrier", "OpenSdkUpdateTask.Start", "OpenSdkUpdateTask.End", "OpenSdkUpdateTask.Slot", "OpenSdkUpdateTask.Work", "OpenSdkUpdateTask.TaskApplyReport", "OpenSdkUpdateTask.ApplyReport", "OpenSdkUpdateTask.DenseTask", "OpenSdkUpdateTask.Timestamp", "OpenSdkUpdateTask.CtuPickStation", "OpenSdkUpdateTaskResult", "OpenSdkUpdateTaskResult.Task"]
tags: ["信息对象"]
---

<a id="信息对象"></a>
# 信息对象

> 分区: 基线类封装 · 条目: 78 · 原页锚点: `信息对象`

## 目录

| 条目 | 说明 |
| --- | --- |
| [`OpenSdkActuatorTask`](#opensdkactuatortask) | 基线类：robot.glory.tas.frame.process.node.activity.execution.robotaction.actuator.ActuatorTask |
| [`OpenSdkAmrModel`](#opensdkamrmodel) | 基线类：robot.glory.tas.frame.model.basic.AmrModel |
| [`OpenSdkAmrNo`](#opensdkamrno) | 基线类：robot.glory.tas.frame.model.robot.dto.AmrNo |
| [`OpenSdkAmrScriptControlTask`](#opensdkamrscriptcontroltask) | 基线类：robot.glory.tas.frame.process.node.activity.execution.robotaction.scriptcontrol.AmrScriptControl… |
| [`OpenSdkAngleInfo`](#opensdkangleinfo) | 基线类：robot.glory.tas.frame.model.task.dto.AngleInfo |
| [`OpenSdkBaseAmrTask`](#opensdkbaseamrtask) | 基线类：robot.glory.tas.frame.model.robot.msg.rcs.send.api.task.param.BaseAmrTask |
| [↳ `OpenSdkBaseAmrTask.Carrier`](#opensdkbaseamrtask-carrier) | 字段3个: carrierCategory, carrierType, carrierCode |
| [↳ `OpenSdkBaseAmrTask.Task`](#opensdkbaseamrtask-task) | 字段6个: orderUid, taskUid, unlockOrderUid, unlockTaskUid, taskType, priority |
| [↳ `OpenSdkBaseAmrTask.Amr`](#opensdkbaseamrtask-amr) | 字段6个: amrCategory, amrType, amrCode, bin, capacity, amrCodeList |
| [↳ `OpenSdkBaseAmrTask.Bin`](#opensdkbaseamrtask-bin) | 字段7个: rowCount, colCount, levelCount, direction, operation, binCode, carrier |
| [`OpenSdkBaseCarrier`](#opensdkbasecarrier) | 基线类：robot.glory.tas.frame.model.item.carrier.BaseCarrier |
| [`OpenSdkBaseSlot`](#opensdkbaseslot) | 基线类：robot.glory.tas.frame.model.fixresource.slot.property.BaseSlot |
| [`OpenSdkCarrierByStrategyDto`](#opensdkcarrierbystrategydto) | 基线类：robot.glory.tas.module.strategy.dto.CarrierByStrategyDto |
| [`OpenSdkCarrierInfo`](#opensdkcarrierinfo) | 基线类：robot.glory.tas.frame.model.task.dto.CarrierInfo |
| [`OpenSdkCarrierInfoStructure`](#opensdkcarrierinfostructure) | 基线类：robot.glory.cms.domain.CarrierTypeInfo.CarrierInfoStructure |
| [↳ `OpenSdkCarrierInfoStructure.OpenSdkCarrierChain`](#opensdkcarrierinfostructure-opensdkcarrierchain) | 基线类：robot.glory.cms.domain.CarrierTypeInfo.CarrierChain |
| [↳ `OpenSdkCarrierInfoStructure.OpenSdkCarrierCrossBeam`](#opensdkcarrierinfostructure-opensdkcarriercrossbeam) | 基线类：robot.glory.cms.domain.CarrierTypeInfo.CarrierCrossBeam |
| [`OpenSdkCarrierModel`](#opensdkcarriermodel) | 基线类：robot.glory.tas.frame.model.basic.CarrierModel |
| [`OpenSdkCarrierNo`](#opensdkcarrierno) | 基线类：robot.glory.tas.frame.model.item.carrier.dto.CarrierNo |
| [↳ `OpenSdkCarrierNo.OpenSdkSlot`](#opensdkcarrierno-opensdkslot) | 字段9个: slotCode, slotName, slotType, slotCategory, inOutFlag, singleFlag, channelCode, preSiteCode … |
| [↳ `OpenSdkCarrierNo.OpenSdkStack`](#opensdkcarrierno-opensdkstack) | 字段5个: stackCode, inOutType, headSiteCode, tailSiteCode, waitSiteCode |
| [↳ `OpenSdkCarrierNo.OpenSdkArea`](#opensdkcarrierno-opensdkarea) | 字段3个: areaCode, areaName, areaCategory |
| [`OpenSdkChangeMapTask`](#opensdkchangemaptask) | 基线类：robot.glory.tas.frame.process.node.activity.execution.robotaction.changemap.ChangeMapTask |
| [`OpenSdkChargeTask`](#opensdkchargetask) | 基线类：robot.glory.tas.frame.process.node.activity.execution.robotaction.charge.ChargeTask |
| [`OpenSdkDetectTask`](#opensdkdetecttask) | 基线类：robot.glory.tas.frame.process.node.activity.execution.robotaction.detect.DetectTask |
| [`OpenSdkEqptNo`](#opensdkeqptno) | 基线类：robot.glory.tas.frame.model.eqpt.dto.EqptNo |
| [`OpenSdkEvacuationArea`](#opensdkevacuationarea) | 基线类：robot.glory.tas.frame.model.robot.msg.rcs.receive.spi.clear.param.EvacuationArea |
| [↳ `OpenSdkEvacuationArea.Data`](#opensdkevacuationarea-data) | 字段5个: areaCode, posUpLeft, posDownRight, type, targetAreaPos |
| [↳ `OpenSdkEvacuationArea.TargetAreaPos`](#opensdkevacuationarea-targetareapos) | 字段2个: posUpLeft, posDownRight |
| [↳ `OpenSdkEvacuationArea.PosUpLeft`](#opensdkevacuationarea-posupleft) | 字段2个: cooX, cooY |
| [↳ `OpenSdkEvacuationArea.PosDownRight`](#opensdkevacuationarea-posdownright) | 字段2个: cooX, cooY |
| [↳ `OpenSdkEvacuationArea.Attribution`](#opensdkevacuationarea-attribution) | 字段6个: amrStatusIdle, amrStatusExecTask, amrStatusCharge, amrStatusLock, report, pause |
| [`OpenSdkExtra`](#opensdkextra) | 基线类：robot.glory.tas.frame.model.common.dto.Extra |
| [↳ `OpenSdkExtra.Bin`](#opensdkextra-bin) | 字段6个: rowCount, colCount, levelCount, binCode, binCategory, binType |
| [`OpenSdkLiftFloorNo`](#opensdkliftfloorno) | 基线类：robot.glory.tas.frame.model.eqpt.dto.LiftFloorNo |
| [`OpenSdkLiftNo`](#opensdkliftno) | 基线类：robot.glory.tas.frame.model.eqpt.dto.LiftNo |
| [`OpenSdkLineNo`](#opensdklineno) | 基线类：robot.glory.tas.frame.process.node.activity.logic.findline.LineNo |
| [`OpenSdkLineNo.Segment`](#opensdklineno-segment) | 基线类：robot.glory.tas.frame.process.node.activity.logic.findline.LineNo.Segment |
| [`OpenSdkSegmentPoint`](#opensdksegmentpoint) | 基线类：robot.glory.tas.frame.process.node.activity.logic.findline.SegmentPoint |
| [`OpenSdkMoveTask`](#opensdkmovetask) | 基线类：robot.glory.tas.frame.process.node.activity.execution.robotaction.move.MoveTask |
| [`OpenSdkRouteInfoNo`](#opensdkrouteinfono) | 基线类：robot.glory.tas.frame.model.fixresource.route.dto.RouteInfoNo |
| [`OpenSdkSlotBindCarrier`](#opensdkslotbindcarrier) | 基线类：robot.glory.tas.frame.model.fixresource.slot.dto.param.SlotBindCarrier |
| [`OpenSdkSlotModel`](#opensdkslotmodel) | 基线类：robot.glory.tas.frame.model.basic.SlotModel |
| [`OpenSdkSlotNo`](#opensdkslotno) | 基线类：robot.glory.tas.frame.model.fixresource.slot.dto.SlotNo |
| [↳ `OpenSdkSlotNo.Stack`](#opensdkslotno-stack) | 字段0个:  |
| [↳ `OpenSdkSlotNo.Carrier`](#opensdkslotno-carrier) | 字段0个:  |
| [↳ `OpenSdkSlotNo.Eqpt`](#opensdkslotno-eqpt) | 字段0个:  |
| [`OpenSdkTargetRoute`](#opensdktargetroute) | 基线类：robot.glory.tas.frame.model.task.dto.TargetRoute |
| [`OpenSdkTaskChainNo`](#opensdktaskchainno) | 基线类：robot.glory.tas.frame.model.task.property.TaskChainNo |
| [`OpenSdkTaskReport`](#opensdktaskreport) | 基线类：robot.glory.tas.frame.model.robot.msg.rcs.receive.spi.task.param.TaskReport |
| [↳ `OpenSdkTaskReport.Statistics`](#opensdktaskreport-statistics) | 字段3个: amrRunningDistance, amrBattery, subTaskInfo |
| [↳ `OpenSdkTaskReport.SubTaskInfo`](#opensdktaskreport-subtaskinfo) | 字段3个: sequence, actionType, finishTime |
| [↳ `OpenSdkTaskReport.Work`](#opensdktaskreport-work) | 字段3个: cancel, interrupt, scriptReport |
| [↳ `OpenSdkTaskReport.ScriptReport`](#opensdktaskreport-scriptreport) | 字段2个: status, content |
| [↳ `OpenSdkTaskReport.Interrupt`](#opensdktaskreport-interrupt) | 字段2个: abortTaskUid, interruptTaskUid |
| [↳ `OpenSdkTaskReport.Cancel`](#opensdktaskreport-cancel) | 字段1个: taskStage |
| [↳ `OpenSdkTaskReport.FinishInfo`](#opensdktaskreport-finishinfo) | 字段9个: cooX, cooY, cooZ, slot, amrLock, carrierDir, amrKeepCarrier, amrGetCarrier … |
| [↳ `OpenSdkTaskReport.Carrier`](#opensdktaskreport-carrier) | 字段3个: carrierCategory, carrierType, carrierCode |
| [↳ `OpenSdkTaskReport.Task`](#opensdktaskreport-task) | 字段3个: orderUid, taskUid, taskType |
| [↳ `OpenSdkTaskReport.Amr`](#opensdktaskreport-amr) | 字段5个: amrCategory, amrCode, bin, startPos, cobot |
| [↳ `OpenSdkTaskReport.Bin`](#opensdktaskreport-bin) | 字段7个: rowCount, colCount, levelCount, direction, operation, binCode, carrier |
| [↳ `OpenSdkTaskReport.StartPos`](#opensdktaskreport-startpos) | 字段2个: cooX, cooY |
| [↳ `OpenSdkTaskReport.Slot`](#opensdktaskreport-slot) | 字段2个: slotCategory, slotCode |
| [`OpenSdkTransportTask`](#opensdktransporttask) | 基线类：robot.glory.tas.frame.model.task.property.TransportTask |
| [`OpenSdkUpdateTask`](#opensdkupdatetask) | 基线类：robot.glory.tas.frame.model.robot.msg.rcs.send.api.task.param.UpdateTask |
| [↳ `OpenSdkUpdateTask.Task`](#opensdkupdatetask-task) | 字段4个: taskUid, taskType, priority, timestamp |
| [↳ `OpenSdkUpdateTask.Carrier`](#opensdkupdatetask-carrier) | 字段3个: carrierCategory, carrierType, carrierCode |
| [↳ `OpenSdkUpdateTask.Start`](#opensdkupdatetask-start) | 字段0个:  |
| [↳ `OpenSdkUpdateTask.End`](#opensdkupdatetask-end) | 字段7个: cooX, cooY, cooZ, amrDir, carrierDir, protectDis, mrtaSelect |
| [↳ `OpenSdkUpdateTask.Slot`](#opensdkupdatetask-slot) | 字段5个: binType, slotCategory, slotCode, areaCode, shareType |
| [↳ `OpenSdkUpdateTask.Work`](#opensdkupdatetask-work) | 字段7个: denseTask, taskApplyReport, taskApplyReport, slot, slot, ctuPickStation, ctuPickStation |
| [↳ `OpenSdkUpdateTask.TaskApplyReport`](#opensdkupdatetask-taskapplyreport) | 字段1个: reportList |
| [↳ `OpenSdkUpdateTask.ApplyReport`](#opensdkupdatetask-applyreport) | 字段5个: operation, continuePermission, timing, distance, taskLock |
| [↳ `OpenSdkUpdateTask.DenseTask`](#opensdkupdatetask-densetask) | 字段2个: carrierPos, depthOffset |
| [↳ `OpenSdkUpdateTask.Timestamp`](#opensdkupdatetask-timestamp) | 字段2个: deadline, expectedStartTime |
| [↳ `OpenSdkUpdateTask.CtuPickStation`](#opensdkupdatetask-ctupickstation) | 字段1个: pickStationCode |
| [`OpenSdkUpdateTaskResult`](#opensdkupdatetaskresult) | 基线类：robot.glory.tas.frame.model.robot.msg.rcs.send.api.task.result.UpdateTaskResult |
| [↳ `OpenSdkUpdateTaskResult.Task`](#opensdkupdatetaskresult-task) | 字段2个: taskUid, taskType |

<a id="opensdkactuatortask"></a>
<a id="info-opensdkactuatortask"></a>
## OpenSdkActuatorTask

基线类：`robot.glory.tas.frame.process.node.activity.execution.robotaction.actuator.ActuatorTask`

| 项目 | 内容 |
| --- | --- |
| 字段总数 | 19 |
| 自身字段 | 19 个 |

| # | 字段名 | 类型 | 说明 |
| --- | --- | --- | --- |
| 1 | `taskChainCode` | String | 任务链编号 |
| 2 | `businessKey` | String | 该任务链的业务KEY |
| 3 | `taskCode` | String | 任务编号 |
| 4 | `taskType` | String | 移动机器人任务类型 |
| 5 | `taskStatus` | String | 任务状态(列队中 ， 已下发 ， 运行中 ， 已完成 ， 已打断 ， 已取消) |
| 6 | `priority` | Integer | 任务优先级 |
| 7 | `amrCategory` | String | AMR系列 |
| 8 | `robotCode` | String | 搬运货架的AMR编号 |
| 9 | `orgCode` | String | 组织编号 |
| 10 | `mapCode` | String | 地图编号 |
| 11 | `endMapCode` | String | 该节点任务的终点地图编号 |
| 12 | `carrierCode` | String | 载具 |
| 13 | `carrierCategory` | String | 载具种类 |
| 14 | `carrierType` | String | 载具类型 |
| 15 | `endSiteCode` | String | 目标站点 |
| 16 | `endSlotCategory` | String | 终点槽类型(slot or bin) |
| 17 | `actionType` | String | 动作类型：滚动-ROLL，举升-LIFT，翻盖-RENOVATE |
| 18 | `operationType` | String | 接货OR送货 |
| 19 | `finishMsg` | [OpenSdkTaskReport](#info-opensdktaskreport) | 任务完成消息 |

<a id="opensdkamrmodel"></a>
<a id="info-opensdkamrmodel"></a>
## OpenSdkAmrModel

基线类：`robot.glory.tas.frame.model.basic.AmrModel`

| 项目 | 内容 |
| --- | --- |
| 字段总数 | 5 |
| 继承来源 | `BasicModel`, `AmrModel` |

| # | 字段名 | 类型 | 说明 |
| --- | --- | --- | --- |
| 2 | `amrCategory` | String | AMR系列 |
| 3 | `robotCode` | String | AMR编号 |
| 4 | `robotCodes` | `Collection<String>` | AMR编号集合 |
| 5 | `robotTypes` | `Collection<String>` | AMR类型集合（getRobotTypeList() 获取） |
| 6 | `robotTypePriorities` | Map&lt;String, Object&gt; | 车型值对于优先级 |

<a id="opensdkamrno"></a>
<a id="info-opensdkamrno"></a>
## OpenSdkAmrNo

基线类：`robot.glory.tas.frame.model.robot.dto.AmrNo`

| 项目 | 内容 |
| --- | --- |
| 字段总数 | 6 |
| 继承来源 | `AmrNo` |

| # | 字段名 | 类型 | 说明 |
| --- | --- | --- | --- |
| 1 | `amrCategory` | String | AMR系列 |
| 2 | `robotTypeList` | `List<String>` | 车型列表 |
| 3 | `robotTypes` | String | 车型，多个以逗号隔开 |
| 4 | `robotTypePriorities` | Map&lt;String, Object&gt; | 车型优先级关系 |
| 5 | `robots` | `Set<String>` | 机器人个体列表 |
| 6 | `robotCode` | String | 机器人个体，获取个体列表的第一个 |

<a id="opensdkamrscriptcontroltask"></a>
<a id="info-opensdkamrscriptcontroltask"></a>
## OpenSdkAmrScriptControlTask

基线类：`robot.glory.tas.frame.process.node.activity.execution.robotaction.scriptcontrol.AmrScriptControlTask`

| 项目 | 内容 |
| --- | --- |
| 字段总数 | 11 |
| 自身字段 | 11 个 |

| # | 字段名 | 类型 | 说明 |
| --- | --- | --- | --- |
| 1 | `taskChainCode` | String | 任务链编号 |
| 2 | `businessKey` | String | 该任务链的业务KEY |
| 3 | `taskCode` | String | 任务编号 |
| 4 | `taskType` | String | 移动机器人任务类型 |
| 5 | `taskStatus` | String | 任务状态(列队中 ， 已下发 ， 运行中 ， 已完成 ， 已打断 ， 已取消) |
| 6 | `priority` | Integer | 任务优先级 |
| 7 | `amrCategory` | String | AMR系列 |
| 8 | `robotCode` | String | 搬运货架的AMR编号 |
| 9 | `orgCode` | String | 组织编号 |
| 10 | `mapCode` | String | 地图编号 |
| 11 | `finishMsg` | [OpenSdkTaskReport](#info-opensdktaskreport) | 任务完成消息 |

<a id="opensdkangleinfo"></a>
<a id="info-opensdkangleinfo"></a>
## OpenSdkAngleInfo

基线类：`robot.glory.tas.frame.model.task.dto.AngleInfo`

| 项目 | 内容 |
| --- | --- |
| 字段总数 | 5 |
| 继承来源 | `AngleInfo` |

| # | 字段名 | 类型 | 说明 |
| --- | --- | --- | --- |
| 1 | `RELATIVE` | String | 静态字段，预制枚举值 |
| 2 | `ABSOLUTE` | String | 静态字段，预制枚举值 |
| 3 | `DEGREE` | String | 静态字段，预制枚举值 |
| 4 | `type` | String | 目标类型。可扩展枚举值：<br>RELATIVE：相对角度(与工作站的方向无关)；<br>ABSOLUTE：绝对角度(与工作站的方向有关)；<br>DEGREE：旋转度数 |
| 5 | `code` | String | 与type对应的目标编号<br>{"0", "90", "180", "-90", "360"} |

<a id="opensdkbaseamrtask"></a>
## OpenSdkBaseAmrTask

基线类：`robot.glory.tas.frame.model.robot.msg.rcs.send.api.task.param.BaseAmrTask`

| 项目 | 内容 |
| --- | --- |
| 字段总数 | 4 |
| 自身字段 | 4 个 |

| # | 字段名 | 类型 | 说明 |
| --- | --- | --- | --- |
| 1 | `msgType` | String | TASK_REQ |
| 2 | `mapCode` | String | 地图信息 |
| 3 | `task` | [Task](#opensdkbaseamrtask-task) | 任务信息 |
| 4 | `amr` | [Amr](#opensdkbaseamrtask-amr) | agv信息 |

<a id="opensdkbaseamrtask-carrier"></a>
### OpenSdkBaseAmrTask.Carrier

| # | 字段名 | 类型 | 说明 |
| --- | --- | --- | --- |
| 1 | `carrierCategory` | String | 货物种类 |
| 2 | `carrierType` | String | 业务类型，字符串 |
| 3 | `carrierCode` | String | 货物识别id |

<a id="opensdkbaseamrtask-task"></a>
### OpenSdkBaseAmrTask.Task

| # | 字段名 | 类型 | 说明 |
| --- | --- | --- | --- |
| 1 | `orderUid` | String | 任务单号 |
| 2 | `taskUid` | String | 子任务单号 |
| 3 | `unlockOrderUid` | String | 解锁的任务单号 |
| 4 | `unlockTaskUid` | String | 解锁的子任务号 |
| 5 | `taskType` | String | MOVE_AMR |
| 6 | `priority` | Integer | 任务优先级，越大优先级越高(1~128) |

<a id="opensdkbaseamrtask-amr"></a>
### OpenSdkBaseAmrTask.Amr

| # | 字段名 | 类型 | 说明 |
| --- | --- | --- | --- |
| 1 | `amrCategory` | String | 类型名称 |
| 2 | `amrType` | `List<String>` | 车的人工类型，数组，没有该字段则为所有车型<br>数组成员为所有可分配的agv类型。 |
| 3 | `amrCode` | String | 指定AMR编号 |
| 5 | `bin` | List&lt;[Bin](#opensdkbaseamrtask-bin)&gt; | 指定格子 ctu/cmr使用 |
| 6 | `capacity` | Integer | 指定容量 CTU使用, 和bin字段互斥 |
| 7 | `amrCodeList` | `List<String>` | 复合车型,指定AMR编号集合 |

<a id="opensdkbaseamrtask-bin"></a>
### OpenSdkBaseAmrTask.Bin

| # | 字段名 | 类型 | 说明 |
| --- | --- | --- | --- |
| 1 | `rowCount` | Integer | 行数 |
| 2 | `colCount` | Integer | 列数 |
| 3 | `levelCount` | Integer | 层数 |
| 4 | `direction` | Float | 方向 预留，仓位相对于车的方向，目前不支持 |
| 5 | `operation` | String | 执行机构对接操作：<br>COLLECT-接料<br>DELIVERY-送料 |
| 6 | `binCode` | String | 车位编号 |
| 7 | `carrier` | [Carrier](#opensdkbaseamrtask-carrier) | lmr/fmr/ctu使用，货物信息 |

<a id="opensdkbasecarrier"></a>
<a id="info-opensdkbasecarrier"></a>
## OpenSdkBaseCarrier

基线类：`robot.glory.tas.frame.model.item.carrier.BaseCarrier`

| 项目 | 内容 |
| --- | --- |
| 字段总数 | 18 |
| 继承来源 | `Item`, `BaseCarrier` |

| # | 字段名 | 类型 | 说明 |
| --- | --- | --- | --- |
| 1 | `carrierCode` | String | 搬运对象编号 |
| 2 | `carrierType` | String | 搬运对象类型 |
| 3 | `carrierCategory` | String | 搬运对象种类，如果是载具, 子类型为(货架、托盘、料箱)，如果为普通，子类型为(CAR，包裹) |
| 4 | `carrierDir` | String | 载具方向 |
| 5 | `temporary` | Integer | 临时搬运对象：临时搬运对象在搬运流程的过程中生成，没有平台中提前维护。如停车场的车、快递的包裹都为临时搬运对象、临时的货架、托盘、料箱等。 |
| 6 | `pile` | int | 是否堆叠 |
| 7 | `pileCount` | int | 堆叠层次 |
| 8 | `siteCode` | String | 载具所在站点 |
| 9 | `siteName` | String | 载具所在站点 |
| 10 | `siteType` | String | 载具所在站点 |
| 11 | `slotType` | String | 站点存储单元类型(Bin, Site) |
| 12 | `berthType` | String | 载具所在站点 |
| 13 | `stackCode` | String | 载具所在站点 |
| 14 | `headSiteCode` | String | 载具所在站点 |
| 15 | `areaCode` | String | 载具所在站点 |
| 16 | `mapCode` | String | 载具所在站点 |
| 17 | `empty` | Integer | 载具上的物料唯一字段，为空(NULL,""," ")则说明为空载具 |
| 18 | `robotTypes` | `Set<String>` | 搬运载具的车型 |

<a id="opensdkbaseslot"></a>
## OpenSdkBaseSlot

基线类：`robot.glory.tas.frame.model.fixresource.slot.property.BaseSlot`

| 项目 | 内容 |
| --- | --- |
| 字段总数 | 8 |
| 自身字段 | 8 个 |
| 继承来源 | `Slot` |

| # | 字段名 | 类型 | 说明 |
| --- | --- | --- | --- |
| 1 | `slotCategory` | String | 搬运对象种类 |
| 2 | `slotCode` | String | 站点编号 |
| 3 | `orgCode` | String | 组织编号 |
| 4 | `mapCode` | String | 货架所在地图编号 |
| 5 | `areaCode` | String | 区域编号 |
| 6 | `slotType` | String | 搬运对象类型 |
| 7 | `eqp` | [OpenSdkEqptNo](#info-opensdkeqptno) | 外设对象 |
| 8 | `item` | [OpenSdkCarrierNo](#info-opensdkcarrierno) | 载具对象 |

<a id="opensdkcarrierbystrategydto"></a>
<a id="info-opensdkcarrierbystrategydto"></a>
## OpenSdkCarrierByStrategyDto

基线类：`robot.glory.tas.module.strategy.dto.CarrierByStrategyDto`

| 项目 | 内容 |
| --- | --- |
| 字段总数 | 28 |
| 自身字段 | 28 个 |

| # | 字段名 | 类型 | 说明 |
| --- | --- | --- | --- |
| 1 | `carrierCode` | String | 货架编号 |
| 2 | `carrierTypeCode` | String | 货架类型 |
| 3 | `carrierCategory` | String | 载具类型(1: 货架， 2:托盘， 3: 料箱) |
| 4 | `temporaryCarrier` | Integer | 是否临时搬运对象 |
| 5 | `enableFlag` | Integer | 1冻结0未冻结 冻结标识（用户） |
| 6 | `slotCode` | String | 站点编号 |
| 7 | `slotName` | String | 地图数据名称 |
| 8 | `slotType` | String | 地图数据名称 |
| 9 | `slotCategory` | String | 存储单元种类 BIN or SITE |
| 10 | `inOutFlag` | String | 内层、外层标识 |
| 11 | `inOutType` | String | 进出方式 |
| 12 | `stackCode` | String | 巷道编号 |
| 13 | `bufferSeq` | Integer | 巷道缓存区顺序 |
| 14 | `areaCode` | String | 区域编号 |
| 15 | `mapCode` | String | 货架所在地图编号 |
| 16 | `efStatus` | Integer | 空满状态 |
| 17 | `executeStatus` | String | 执行状态：空闲\|已分配任务\|已举升\|在途\|拣货状态 |
| 18 | `liftStatus` | Integer | 是否被举升状态(AGV上)， 1:是， 0：否 |
| 19 | `interrupt` | Integer | 能否打断 |
| 20 | `lockSource` | String | 货架锁定源 |
| 21 | `subLockSource` | String | 子锁定源 |
| 22 | `carrierDir` | String | 搬运对象方向 |
| 23 | `indLock` | Integer | 锁定 |
| 24 | `inOutLock` | Integer | 标识出库或入库锁定 |
| 25 | `colCount` | Integer | 载具所在的层数 |
| 26 | `singleFlag` | String | 是否内外层标识 |
| 27 | `pileCount` | int | 载具的堆叠个数 |
| 28 | `slotLayers` | List&lt;[OpenSdkSlotLayerDTO](../07-native/dto.md#model-dto-opensdkslotlayerdto)&gt; | 存储对象层信息 |

<a id="opensdkcarrierinfo"></a>
## OpenSdkCarrierInfo

<a id="info-opensdkcarrierinfo"></a>

基线类：`robot.glory.tas.frame.model.task.dto.CarrierInfo`

| 项目 | 内容 |
| --- | --- |
| 字段总数 | 8 |
| 继承来源 | `CarrierInfo` |

| # | 字段名 | 类型 | 说明 |
| --- | --- | --- | --- |
| 1 | `carrierType` | String | 载具类型 |
| 2 | `carrierCode` | String | 载具编号 |
| 3 | `layer` | Integer | 层号： 从0开始、从下往上编号。 |
| 4 | `pileCount` | Integer | 层数 |
| 5 | `binCode` | String | 仓位OR车位 |
| 6 | `binCategory` | String | 所属类型(货架(P)、存储架（R）、AMR(A) |
| 7 | `operation` | String | 机器人到达目标位置后的操作：<br>COLLECT：取货<br>DELIVERY：送货 |
| 8 | `weight` | Integer | 载具重量，单位kg |

<a id="opensdkcarrierinfostructure"></a>
<a id="info-opensdkcarrierinfostructure"></a>
## OpenSdkCarrierInfoStructure

基线类：`robot.glory.cms.domain.CarrierTypeInfo.CarrierInfoStructure`

| 项目 | 内容 |
| --- | --- |
| 字段总数 | 22 |
| 自身字段 | 22 个 |

| # | 字段名 | 类型 | 说明 |
| --- | --- | --- | --- |
| 1 | `podLength` | Integer | 长 |
| 2 | `podWidth` | Integer | 宽 |
| 3 | `podHeight` | Integer | 高 |
| 4 | `legLength` | Integer | 腿长 |
| 5 | `podCodeHeight` | Integer | 货架码离地高度(mm) |
| 6 | `deltaX` | String | 货码运动中心与几何中心x轴偏移 |
| 7 | `deltaY` | String | 货码运动中心与几何中心y轴偏移 |
| 8 | `legWidth` | Integer | 腿宽 |
| 9 | `legHeight` | Integer | 腿高 |
| 10 | `innerLength` | Integer | 内径长 |
| 11 | `innerWidth` | Integer | 内径宽 |
| 12 | `chains` | List&lt;[OpenSdkCarrierChain](#opensdkcarrierinfostructure-opensdkcarrierchain)&gt; | 静电链 |
| 13 | `crossBeams` | List&lt;[OpenSdkCarrierCrossBeam](#opensdkcarrierinfostructure-opensdkcarriercrossbeam)&gt; | 横梁 |
| 14 | `binInfoMap` | Map&lt;String, BinInfo&gt; | 仓位信息 |
| 15 | `holeToLeadingOfPodDistance` | Integer | 牵引孔到货架前沿的距离 |
| 16 | `pickPodOffset` | Integer | 取货偏移 |
| 17 | `isUnionPod` | String | 是否合车货架 |
| 18 | `centerDis` | String | 分中心偏移距离(mm) |
| 19 | `latencyType` | String | 合车方向 |
| 20 | `legNumForFork` | Integer | 腿数(叉车栈板识别) |
| 21 | `casterDiameter` | Integer | 脚轮直径 |
| 22 | `liftPosture` | String | 举升锁定姿态，0默认，1锁定 |

<a id="opensdkcarrierinfostructure-opensdkcarrierchain"></a>
### OpenSdkCarrierInfoStructure.OpenSdkCarrierChain

基线类：`robot.glory.cms.domain.CarrierTypeInfo.CarrierChain`

| # | 字段名 | 类型 | 说明 |
| --- | --- | --- | --- |
| 1 | angle | String | 位置面 |
| 2 | length | String | 静电链长度，必填1-6位正整数 |
| 3 | width | String | 静电链宽度，必填1-4位正整数 |
| 4 | height | String | 静电链高度，必填1-4位正整数 |
| 5 | topDis | String | 静电链距离上面，必填0-4位正整数 |
| 6 | leftDis | String | 静电链距离左侧，必填0-4位正整数 |

<a id="opensdkcarrierinfostructure-opensdkcarriercrossbeam"></a>
### OpenSdkCarrierInfoStructure.OpenSdkCarrierCrossBeam

基线类：`robot.glory.cms.domain.CarrierTypeInfo.CarrierCrossBeam`

| # | 字段名 | 类型 | 说明 |
| --- | --- | --- | --- |
| 1 | angle | String | 位置面 |
| 2 | crossTopMargin | String | 横杆上边距，必填0-4位正整数 |
| 3 | crossHeight | String | 横杆高，必填1-4位正整数 |

<a id="opensdkcarriermodel"></a>
<a id="info-opensdkcarriermodel"></a>
## OpenSdkCarrierModel

基线类：`robot.glory.tas.frame.model.basic.CarrierModel`

| 项目 | 内容 |
| --- | --- |
| 字段总数 | 11 |
| 继承来源 | `BasicModel`, `CarrierModel` |

| # | 字段名 | 类型 | 说明 |
| --- | --- | --- | --- |
| 1 | `carrierCode` | String | 载具编号 |
| 2 | `carrierType` | String | 载具类型 |
| 3 | `carrierCategory` | String | 载具种类 |
| 4 | `carrierDir` | String | 载具角度 |
| 5 | `temporary` | String | 是否临时搬运对象 |
| 6 | `slot` | [OpenSdkSlotModel](#info-opensdkslotmodel) | 储位对象 getSlotInOpenSdk() 获取 |
| 7 | `pile` | String | 是否堆叠 1: 是 0: 否 |
| 8 | `pileCount` | String | 堆叠层数 |
| 9 | `slotLayers` | List&lt;[OpenSdkSlotLayer](domain-models.md#domain-opensdkslotlayer)&gt; | 存储对象层信息 getSlotLayersInOpenSdk() 获取 |

<a id="opensdkcarrierno"></a>
<a id="info-opensdkcarrierno"></a>
## OpenSdkCarrierNo

基线类：`robot.glory.tas.frame.model.item.carrier.dto.CarrierNo`

| 项目 | 内容 |
| --- | --- |
| 字段总数 | 26 |
| 自身字段 | 19 个 |
| 继承来源 | `Item` |

| # | 字段名 | 类型 | 说明 |
| --- | --- | --- | --- |
| 1 | `enableFlag` | Integer | 是否可用状态 |
| 2 | `empty` | Integer | 是否为空 |
| 3 | `startStack` | Integer | 是否临时载具，未在平台中维护的载具为临时载具 |
| 4 | `slot` | [OpenSdkSlot](#opensdkcarrierno-opensdkslot) | 存储对象相关信息 |
| 5 | `stack` | [OpenSdkStack](domain-models.md#domain-opensdkstack) | 巷道相关信息 |
| 6 | `areaCode` | String | 载具当前所在区域 |
| 7 | `area` | [OpenSdkArea](domain-models.md#domain-opensdkarea) | 载具当前所在区域信息 |
| 8 | `mapCode` | String | 载具当前所在地图 |
| 9 | `robotTypes` | `List<String>` | 可搬运载具的机器人组 |
| 10 | `executeStatus` | String | 载具当前状态 |
| 11 | `lockSource` | String | 当前锁定源，即当前执行的任务链 |
| 12 | `subLockSource` | String | 当前子锁定源，即当前执行的子任务号 |
| 13 | `liftStatus` | Integer | 是否被举升状态(在车上)， 1:是， 0：否 |
| 14 | `interrupt` | Integer | 能否被打断 |
| 15 | `slotLayers` | `List<SlotLayer>` | 存储对象层信息 |
| 16 | `taskCount` | int | 未完成不可打断的任务数 |
| 17 | `crossMapTaskCount` | int | 跨楼层任务数 |
| 18 | `notBind` | int | 是否未绑定，1:是，2:否 |
| 19 | `carrierName` | String | 载具别名 |
| 20 | `carrierCode` | String | 搬运对象编号 |
| 21 | `carrierType` | String | 搬运对象类型 |
| 22 | `carrierCategory` | String | 搬运对象种类，如果是载具, 子类型为(货架、托盘、料箱)，如果为普通，子类型为(CAR，包裹) |
| 23 | `carrierDir` | String | 载具方向 |
| 24 | `temporary` | Integer | 临时搬运对象：临时搬运对象在搬运流程的过程中生成，没有平台中提前维护。如停车场的车、快递的包裹都为临时搬运对象、临时的货架、托盘、料箱等。 |
| 25 | `pile` | int | 是否堆叠 |
| 26 | `pileCount` | int | 堆叠层次 |

<a id="opensdkcarrierno-opensdkslot"></a>
### OpenSdkCarrierNo.OpenSdkSlot

| # | 字段名 | 类型 | 说明 |
| --- | --- | --- | --- |
| 1 | `slotCode` | String | 当前存储对象编号 |
| 2 | `slotName` | String | 存储对象别名 |
| 3 | `slotType` | String | 站点类型，与地图的站点类型一致 |
| 4 | `slotCategory` | String | 存储对象种类 |
| 5 | `inOutFlag` | String | 内外层标识(0：普通, 1：外层, 2:内层) |
| 6 | `singleFlag` | String | 是否单层 |
| 7 | `channelCode` | String | 通道编号 |
| 8 | `preSiteCode` | String | 向前关联点 |
| 9 | `backSiteCode` | String | 向后关联点 |

<a id="opensdkcarrierno-opensdkstack"></a>
### OpenSdkCarrierNo.OpenSdkStack

| # | 字段名 | 类型 | 说明 |
| --- | --- | --- | --- |
| 1 | `stackCode` | String | 载具所在巷道编号 |
| 2 | `inOutType` | String | 巷道进出方式 |
| 3 | `headSiteCode` | String | 巷道头站点编号 |
| 4 | `tailSiteCode` | String | 巷道尾站点编号 |
| 5 | `waitSiteCode` | String | 取货申请巷道的站点 |

<a id="opensdkcarrierno-opensdkarea"></a>
### OpenSdkCarrierNo.OpenSdkArea

| # | 字段名 | 类型 | 说明 |
| --- | --- | --- | --- |
| 1 | `areaCode` | String | 载具当前所在区域 |
| 2 | `areaName` | String | 区域名称 |
| 3 | `areaCategory` | String | 区域类别 |

<a id="opensdkchangemaptask"></a>
<a id="info-opensdkchangemaptask"></a>
## OpenSdkChangeMapTask

基线类：`robot.glory.tas.frame.process.node.activity.execution.robotaction.changemap.ChangeMapTask`

| 项目 | 内容 |
| --- | --- |
| 字段总数 | 11 |
| 自身字段 | 11 个 |

| # | 字段名 | 类型 | 说明 |
| --- | --- | --- | --- |
| 1 | `taskChainCode` | String | 任务链编号 |
| 2 | `businessKey` | String | 该任务链的业务KEY |
| 3 | `taskCode` | String | 任务编号 |
| 4 | `taskType` | String | 搬运任务类型(Get_POD, TRANSFER_POD, RETURN_POD, MOVE_POD) |
| 5 | `taskStatus` | String | 任务状态(列队中 ， 已下发 ， 运行中 ， 已完成 ， 已打断 ， 已取消) |
| 6 | `priority` | Integer | 任务优先级 |
| 7 | `robotCode` | String | 搬运货架的AMR编号 |
| 8 | `carrier` | [OpenSdkBaseCarrier](#info-opensdkbasecarrier) | 载具 |
| 9 | `startSite` | [OpenSdkSlotNo](#info-opensdkslotno) | 起始站点 |
| 10 | `endSite` | [OpenSdkSlotNo](#info-opensdkslotno) | 目标站点 |
| 11 | `interrupt` | Integer | 任务能够被打断， 能被打断的任务， 接收到打断消息后， 载具不用背到目标点，任务直接完成。 |

<a id="opensdkchargetask"></a>
<a id="info-opensdkchargetask"></a>
## OpenSdkChargeTask

基线类：`robot.glory.tas.frame.process.node.activity.execution.robotaction.charge.ChargeTask`

| 项目 | 内容 |
| --- | --- |
| 字段总数 | 18 |
| 自身字段 | 18 个 |

| # | 字段名 | 类型 | 说明 |
| --- | --- | --- | --- |
| 1 | `taskChainCode` | String | 任务链编号 |
| 2 | `businessKey` | String | 该任务链的业务KEY |
| 3 | `taskChainType` | String | 任务链类型，对应流程定义编号 |
| 4 | `robotType` | String | 搬运货架的车型 |
| 5 | `taskCode` | String | 子任务编号 |
| 6 | `subTaskGenParam` | String | 子任务生成参数 |
| 7 | `taskType` | String | 移动机器人任务类型 |
| 8 | `taskStatus` | String | 任务状态(列队中，已下发， 运行中， 已完成 已取消) |
| 9 | `priority` | Integer | 任务优先级 |
| 10 | `amrCategory` | String | AMR系列 |
| 11 | `robotCode` | String | 搬运货架的AMR编号 |
| 12 | `orgCode` | String | 组织编号 |
| 13 | `mapCode` | String | 地图编号 |
| 14 | `endMapCode` | String | 该节点任务的终点地图编号 |
| 15 | `endSiteCode` | String | 目标站点 |
| 16 | `endSlotCategory` | String | 终点类型 SITE/BIN |
| 17 | `interrupt` | Integer | 任务能够被打断， 能被打断的任务， 接收到打断消息后， 载具不用背到目标点，任务直接完成 |
| 18 | `finishMsg` | [OpenSdkTaskReport](#info-opensdktaskreport) | 任务完成消息 |

<a id="opensdkdetecttask"></a>
<a id="info-opensdkdetecttask"></a>
## OpenSdkDetectTask

基线类：`robot.glory.tas.frame.process.node.activity.execution.robotaction.detect.DetectTask`

| 项目 | 内容 |
| --- | --- |
| 字段总数 | 21 |
| 自身字段 | 21 个 |

| # | 字段名 | 类型 | 说明 |
| --- | --- | --- | --- |
| 1 | `taskChainCode` | String | 任务链编号 |
| 2 | `businessKey` | String | 该任务链的业务KEY |
| 3 | `taskChainType` | String | 任务链类型，对应流程定义编号 |
| 4 | `robotType` | String | 搬运货架的车型 |
| 5 | `carrierCode` | String | 载具编号 |
| 6 | `taskCode` | String | 子任务编号 |
| 7 | `subTaskGenParam` | String | 子任务生成参数 |
| 8 | `taskType` | String | 移动机器人任务类型 |
| 9 | `taskStatus` | String | 任务状态(列队中 ， 已下发 ， 运行中 ， 已完成 已取消) |
| 10 | `priority` | Integer | 任务优先级 |
| 11 | `amrCategory` | String | AMR系列 |
| 12 | `robotCode` | String | 搬运货架的AMR编号 |
| 13 | `orgCode` | String | 组织编号 |
| 14 | `mapCode` | String | 地图编号 |
| 15 | `endMapCode` | String | 该节点任务的终点地图编号 |
| 16 | `carrierCategory` | String | 载具种类 |
| 17 | `carrierType` | String | 载具类型 |
| 18 | `endSiteCode` | String | 目标站点 |
| 19 | `endSlotCategory` | String | 终点槽类型(slot or bin) |
| 20 | `interrupt` | Integer | 任务能够被打断， 能被打断的任务， 接收到打断消息后， 载具不用背到目标点，任务直接完成。 |
| 21 | `finishMsg` | [OpenSdkTaskReport](#info-opensdktaskreport) | 任务完成消息 |

<a id="opensdkeqptno"></a>
<a id="info-opensdkeqptno"></a>
## OpenSdkEqptNo

基线类：`robot.glory.tas.frame.model.eqpt.dto.EqptNo`

| 项目 | 内容 |
| --- | --- |
| 字段总数 | 14 |
| 继承来源 | `EqptNo` |

| # | 字段名 | 类型 | 说明 |
| --- | --- | --- | --- |
| 1 | `eqpCode` | String |  |
| 2 | `eqptCode` | String | 编号 |
| 3 | `eqpName` | String |  |
| 4 | `eqptType` | String | 外设类型(详见EqpTypeEnum) |
| 5 | `orgCode` | String | 组织编号 |
| 6 | `mapCode` | String | 地图编号 |
| 7 | `enableFlag` | String | 是否启用 |
| 8 | `acquireStatus` | Integer | 外设wcs采集状态(1正常 0异常) |
| 9 | `ip` | String | IP |
| 10 | `port` | String | 端口 |
| 11 | `wcsCode` | String | WCS编号 |
| 12 | `siteCode` | String | 接驳位置 |
| 13 | `protocol` | String | 通信方式 |
| 14 | `extendParam` | String | 扩展参数 |

<a id="opensdkevacuationarea"></a>
## OpenSdkEvacuationArea

基线类：`robot.glory.tas.frame.model.robot.msg.rcs.receive.spi.clear.param.EvacuationArea`

| 项目 | 内容 |
| --- | --- |
| 字段总数 | 5 |
| 自身字段 | 5 个 |

| # | 字段名 | 类型 | 说明 |
| --- | --- | --- | --- |
| 1 | `msgType` | String | EVACUATION_AREA_REQ |
| 2 | `mapCode` | String | 地图信息 |
| 3 | `operation` | String | 添加/删除清空区<br>1：添加清空区<br>0：删除已有的清空区 |
| 4 | `attribution` | [Attribution](#opensdkevacuationarea-attribution) | operation==1时生效, 清空区的属性 |
| 5 | `data` | List&lt;[Data](#opensdkevacuationarea-data)&gt; | 区域列表 |

<a id="opensdkevacuationarea-data"></a>
### OpenSdkEvacuationArea.Data

| # | 字段名 | 类型 | 说明 |
| --- | --- | --- | --- |
| 1 | `areaCode` | String | 区域编号 |
| 2 | `posUpLeft` | [PosUpLeft](#opensdkevacuationarea-posupleft) | 解锁不需要, 左上 |
| 3 | `posDownRight` | [PosDownRight](#opensdkevacuationarea-posdownright) | 解锁不需要, 右下 |
| 4 | `type` | String | 模式，解锁不需要<br> 0：调度到区域外<br>1: 调度到区域外的暂驻区<br>2: 调度到指定区域 |
| 5 | `targetAreaPos` | [TargetAreaPos](#opensdkevacuationarea-targetareapos) | 车通过时的角度，单位度，最大保留3位小数 |

<a id="opensdkevacuationarea-targetareapos"></a>
### OpenSdkEvacuationArea.TargetAreaPos

| # | 字段名 | 类型 | 说明 |
| --- | --- | --- | --- |
| 1 | `posUpLeft` | [PosUpLeft](#opensdkevacuationarea-posupleft) | 左上坐标 |
| 2 | `posDownRight` | [PosDownRight](#opensdkevacuationarea-posdownright) | 右下坐标 |

<a id="opensdkevacuationarea-posupleft"></a>
### OpenSdkEvacuationArea.PosUpLeft

| # | 字段名 | 类型 | 说明 |
| --- | --- | --- | --- |
| 1 | `cooX` | Float | x坐标，单位mm |
| 2 | `cooY` | Float | y坐标，单位mm |

<a id="opensdkevacuationarea-posdownright"></a>
### OpenSdkEvacuationArea.PosDownRight

| # | 字段名 | 类型 | 说明 |
| --- | --- | --- | --- |
| 1 | `cooX` | Float | x坐标，单位mm |
| 2 | `cooY` | Float | y坐标，单位mm |

<a id="opensdkevacuationarea-attribution"></a>
### OpenSdkEvacuationArea.Attribution

| # | 字段名 | 类型 | 说明 |
| --- | --- | --- | --- |
| 1 | `amrStatusIdle` | String | 车状态限制<br>1：清空空闲车<br> 0：不清空空闲车 |
| 2 | `amrStatusExecTask` | String | 车状态限制<br>1:清空正在执行任务的车<br>0:不清空正在执行任务的车 |
| 3 | `amrStatusCharge` | String | 车状态限制<br>1:清空正在充电的车<br>0:不清空正在充电的车 |
| 4 | `amrStatusLock` | String | 车状态限制<br>1:清空锁定的车<br>0:不清空锁定的车 |
| 5 | `report` | String | 清空完毕后上报上层<br>1:清空完毕后上报<br>0:清空完毕后不上报 |
| 6 | `pause` | String | 清空完毕后暂停车<br>1:清空完毕后暂停车<br>0:清空完毕后不暂停车 |

<a id="opensdkextra"></a>
## OpenSdkExtra

<a id="info-opensdkextra"></a>

基线类：`robot.glory.tas.frame.model.common.dto.Extra`

| 项目 | 内容 |
| --- | --- |
| 字段总数 | 18 |
| 自身字段 | 18 个 |

| # | 字段名 | 类型 | 说明 |
| --- | --- | --- | --- |
| 1 | `producer` | String | 生产者对象，用于扩展字段的校验 |
| 2 | `carrierInfo` | List&lt;[OpenSdkCarrierInfo](#info-opensdkcarrierinfo)&gt; | 搬运对象类型 |
| 3 | `angleInfo` | [OpenSdkAngleInfo](#info-opensdkangleinfo) | 角度类型 |
| 4 | `crossVisionDoor` | String | 是否需要视觉门扫描 0: 否 1: 是 |
| 5 | `async` | String | 是否异步 0: 否 1: 是 |
| 6 | `pickStationCode` | String | 拣选站编号 |
| 7 | `seqType` | String | 顺序出库场景必填，类型有以下值<br>1：表示组间组内都有序<br>2：表示组间有序，组内无序<br>3：表示组间无序，组内有序 |
| 8 | `groupId` | Long | 组顺序 |
| 9 | `sequence` | Integer | 组内顺序(数字) |
| 10 | `startOffset` | String | 目标取货点与取货储位中心点偏移值 |
| 11 | `endOffset` | String | 目标放货点与取货储位中心点偏移值 |
| 12 | `values` | Map&lt;String, Object&gt; | 扩展字段值，通过MAP方式传入。 |
| 13 | `report` | Map&lt;String, Object&gt; | 扩展上报字段值，通过MAP方式传入。 |
| 14 | `startAreaCode` | String | 起点区域, 用于统计业务组判断 |
| 15 | `endAreaCode` | String | 终点区域, 用于统计业务组判断 |
| 16 | `taskCode` | String | 额外参数里定义任务单号<br>目前用于软取消生成任务指定任务单号 |
| 17 | `carrierSpeedScale` | Float | 车速倍数，范围(0,1] |
| 18 | `bin` | [Bin](#opensdkbaseamrtask-bin) | 储格信息，存储载具在车的具体储格上的信息 |

<a id="opensdkextra-bin"></a>
### OpenSdkExtra.Bin

| # | 字段名 | 类型 | 说明 |
| --- | --- | --- | --- |
| 1 | `rowCount` | Integer |  |
| 2 | `colCount` | Integer |  |
| 3 | `levelCount` | Integer |  |
| 4 | `binCode` | String | 仓位编号 |
| 5 | `binCategory` | String | 仓位种类(货架(P)、存储架（R）、AMR(A)) |
| 6 | `binType` | String | 仓位类型 |

<a id="opensdkliftfloorno"></a>
<a id="info-opensdkliftfloorno"></a>
## OpenSdkLiftFloorNo

基线类：`robot.glory.tas.frame.model.eqpt.dto.LiftFloorNo`

| 项目 | 内容 |
| --- | --- |
| 字段总数 | 27 |
| 继承来源 | `LiftFloorByStrategyDto`, `LiftFloorNo` |

| # | 字段名 | 类型 | 说明 |
| --- | --- | --- | --- |
| 1 | `liftCode` | String | 电梯编号 |
| 2 | `floor` | Integer | 楼层 |
| 3 | `orgCode` | String | 组织编号 |
| 4 | `mapCode` | String | 地图编号 |
| 5 | `connectionSiteCount` | Integer | 接驳点数量 |
| 6 | `enableFlag` | Integer | 电梯启用状态(1:可用,0:禁用) |
| 7 | `layoutJson` | String | 布局JSON(包括布局/站点编号/安全检测点) |
| 8 | `maxTaskInNum` | Integer | 入电梯任务数阈值 |
| 9 | `maxTaskOutNum` | Integer | 出电梯任务数阈值 |
| 10 | `currentTaskInNum` | Integer |  |
| 11 | `currentTaskOutNum` | Integer |  |
| 12 | `waitSiteType` | String |  |
| 13 | `linkedAreaCode` | String | 关联缓存区 |
| 14 | `semiManual` | String | 是否半人工电梯 |
| 15 | `openDirection` | String | 开门方向 |
| 16 | `multiAmrTypeMutex` | Integer | 多AMR类型互斥 1:是,0:否 |
| 17 | `doorType` | String | 门的类型1:前门，2:后门 |
| 18 | `amrIn` | int |  |
| 19 | `waitSiteCode` | String | 等待点编号 |
| 20 | `waitCount` | Integer | 未执行完毕的任务数 |
| 21 | `distance` | Long | 两点之间的距离 |
| 22 | `releaseSiteCode` | String |  |
| 23 | `connectSiteCode` | String |  |
| 24 | `linkType` | String |  |
| 25 | `linkCode` | String |  |
| 26 | `carrierTypes` | `List<String>` |  |
| 27 | `robotTypes` | `List<String>` |  |

<a id="opensdkliftno"></a>
<a id="info-opensdkliftno"></a>
## OpenSdkLiftNo

基线类：`robot.glory.tas.frame.model.eqpt.dto.LiftNo`

| 项目 | 内容 |
| --- | --- |
| 字段总数 | 12 |
| 继承来源 | `LiftNo` |

| # | 字段名 | 类型 | 说明 |
| --- | --- | --- | --- |
| 1 | `liftCode` | String | 电梯编号 |
| 2 | `liftName` | String | 电梯名称 |
| 3 | `liftType` | String |  |
| 4 | `orgCode` | String | 组织编号 |
| 5 | `liftIp` | String | IP |
| 6 | `liftPort` | String | 端口 |
| 7 | `layer` | Integer | 层数 |
| 8 | `wcsCode` | String | WCS编号 |
| 9 | `amrIn` | String | AMR是否上电梯 |
| 10 | `enableFlag` | Integer | 电梯启用状态(1:可用,0:禁用) |
| 11 | `acquireStatus` | Integer | 电梯wcs采集状态(1正常 0异常) |
| 12 | `layoutType` | String |  |

<a id="opensdklineno"></a>
<a id="info-opensdklineno"></a>
## OpenSdkLineNo

基线类：`robot.glory.tas.frame.process.node.activity.logic.findline.LineNo`

| 项目 | 内容 |
| --- | --- |
| 字段总数 | 1 |

| # | 字段名 | 类型 | 说明 |
| --- | --- | --- | --- |
| 1 | `segments` | List&lt;[Segment](#opensdklineno-segment)&gt; | 线段 |

<a id="opensdklineno-segment"></a>
## OpenSdkLineNo.Segment

基线类：`robot.glory.tas.frame.process.node.activity.logic.findline.LineNo.Segment`

| 项目 | 内容 |
| --- | --- |
| 字段总数 | 2 |

| # | 字段名 | 类型 | 说明 |
| --- | --- | --- | --- |
| 1 | `srcPoint` | [OpenSdkSegmentPoint](#info-opensdksegmentpoint) | 起始端点 |
| 2 | `dstPoint` | [OpenSdkSegmentPoint](#info-opensdksegmentpoint) | 目标端点 |

<a id="opensdksegmentpoint"></a>
<a id="info-opensdksegmentpoint"></a>
## OpenSdkSegmentPoint

基线类：`robot.glory.tas.frame.process.node.activity.logic.findline.SegmentPoint`

| 项目 | 内容 |
| --- | --- |
| 字段总数 | 36 |

| # | 字段名 | 类型 | 说明 |
| --- | --- | --- | --- |
| 1 | uuid | String | UUID |
| 2 | siteCode | String | 站点编号 |
| 3 | siteName | String | 别名(呼叫站点) |
| 4 | enableFlag | Integer | 是否可用，1是可用，0为不可用（用户） |
| 5 | orgCode | String | 组织编号 |
| 6 | mapCode | String | 所属地图编号 |
| 7 | haveHolder | Integer | 是否有支架，默认0 |
| 8 | siteType | String | 站点类型(地图元素类型) |
| 9 | areaCode | String | 区域编号 |
| 10 | maxCapacity | Integer | 最大容量，默认1 |
| 11 | sendSeqMax | Integer | 下发任务数 |
| 12 | mapSwitchCode | String | 地图交接点编号 |
| 13 | releaseSiteCode | String | 出口站点编号 |
| 14 | connectSiteCode | String | 接驳点，设置一个，多个由WCS挑选 |
| 15 | linkType | String | 链接类型 |
| 16 | linkCode | String | 链接编号 |
| 17 | carrierTypes | `List<String>` | 载具类型列表 |
| 18 | robotTypes | `List<String>` | AMR类型列表 |
| 19 | liftCode | String | 电梯编号 |
| 20 | floor | Integer | 楼层 |
| 21 | connectionSiteCount | Integer | 接驳点数量 |
| 22 | layoutJson | String | 布局JSON(包括布局/站点编号/安全检测点) |
| 23 | maxTaskInNum | Integer | 入电梯任务数阈值 |
| 24 | maxTaskOutNum | Integer | 出电梯任务数阈值 |
| 25 | currentTaskInNum | Integer | 当前入电梯任务数 |
| 26 | currentTaskOutNum | Integer | 当前出电梯任务数 |
| 27 | waitSiteType | String | 等待点类型 |
| 28 | linkedAreaCode | String | 关联缓存区 |
| 29 | semiManual | String | 是否半人工电梯 |
| 30 | openDirection | String | 开门方向 |
| 31 | multiAmrTypeMutex | Integer | 多AMR类型互斥，1:是,0:否 |
| 32 | doorType | String | 门的类型，1:前门，2:后门 |
| 33 | amrIn | int | AMR能否上电梯，1:能，0:不能，默认0 |
| 34 | waitSiteCode | String | 等待点编号 |
| 35 | waitCount | Integer | 未执行完毕的任务数，默认0 |
| 36 | distance | Long | 两点之间的距离，默认0 |

<a id="opensdkmovetask"></a>
<a id="info-opensdkmovetask"></a>
## OpenSdkMoveTask

基线类：robot.glory.tas.frame.process.node.activity.execution.robotaction.move.MoveTask

| 项目 | 内容 |
| --- | --- |
| 字段总数 | 15 |
| 自身字段 | 15 个 |

| # | 字段名 | 类型 | 说明 |
| --- | --- | --- | --- |
| 1 | `taskChainCode` | String |  |
| 2 | `businessKey` | String | 该任务链的业务KEY |
| 3 | `taskCode` | String |  |
| 4 | `taskType` | String |  |
| 5 | `taskStatus` | String |  |
| 6 | `priority` | Integer |  |
| 7 | `amrCategory` | String |  |
| 8 | `robotCode` | String |  |
| 9 | `orgCode` | String |  |
| 10 | `mapCode` | String |  |
| 11 | `endMapCode` | String |  |
| 12 | `endSiteCode` | String |  |
| 13 | `endSlotCategory` | String |  |
| 14 | `interrupt` | Integer |  |
| 15 | `finishMsg` | [OpenSdkTaskReport](#info-opensdktaskreport) |  |

<a id="opensdkrouteinfono"></a>
<a id="info-opensdkrouteinfono"></a>
## OpenSdkRouteInfoNo

基线类：`robot.glory.tas.frame.model.fixresource.route.dto.RouteInfoNo`

| 项目 | 内容 |
| --- | --- |
| 字段总数 | 21 |
| 自身字段 | 2 个 |
| 继承来源 | `RouteInfo` |

| # | 字段名 | 类型 | 说明 |
| --- | --- | --- | --- |
| 1 | `startRoute` | [OpenSdkTypeValue](param.md#param-opensdktypevalue) |  |
| 2 | `endRoute` | [OpenSdkTypeValue](param.md#param-opensdktypevalue) |  |
| 3 | `id` | Integer | ID |
| 4 | `routeCode` | String | 路径编号(添加时生成的uuid) |
| 5 | `startRouteType` | String | 起始点类型(SITE:站点, ZONE：区域) |
| 6 | `startRouteCode` | String | 起始点编号 |
| 7 | `startMapCode` | String | 起始点地图编号 |
| 8 | `endRouteType` | String | 目标点类型(SITE:站点, ZONE：区域) |
| 9 | `endRouteCode` | String | 目标点编号 |
| 10 | `endMapCode` | String | 目标点地图编号 |
| 11 | `routeLabel` | String | 线路标签 |
| 12 | `routeName` | String | 线路名称 |
| 13 | `orgCode` | String | 组织编号 |
| 14 | `layer` | Integer | 记录树形结构的层级 |
| 15 | `seqLabel` | Integer | 记录前端展示时的排序编号,仅为排序无层级或顺序关系 |
| 16 | `startRouteSign` | String | 记录高亮标记 |
| 17 | `endRouteSign` | String | 记录高亮标记 |
| 18 | `createUser` | String | 创建人 |
| 19 | `createTime` | OffsetDateTime | 创建时间 |
| 20 | `updateUser` | String | 更新人 |
| 21 | `updateTime` | OffsetDateTime | 更新时间 |

<a id="opensdkslotbindcarrier"></a>
<a id="info-opensdkslotbindcarrier"></a>
## OpenSdkSlotBindCarrier

基线类：`robot.glory.tas.frame.model.fixresource.slot.dto.param.SlotBindCarrier`

| 项目 | 内容 |
| --- | --- |
| 字段总数 | 5 |
| 继承来源 | `SlotBindCarrier` |

| # | 字段名 | 类型 | 说明 |
| --- | --- | --- | --- |
| 1 | `carrierType` | String | 载具类型 |
| 2 | `carrierCategory` | String | 搬运对象种类类型 |
| 3 | `carrierCode` | String | 载具编号 |
| 4 | `colCount` | Integer | 堆叠使用，表示在第几层。 |
| 5 | `cooZ` | Float | Z轴高度 |

<a id="opensdkslotmodel"></a>
<a id="info-opensdkslotmodel"></a>
## OpenSdkSlotModel

基线类：`robot.glory.tas.frame.model.basic.SlotModel`

| 项目 | 内容 |
| --- | --- |
| 字段总数 | 12 |
| 继承来源 | `BasicModel`, `SlotModel` |

| # | 字段名 | 类型 | 说明 |
| --- | --- | --- | --- |
| 1 | `slotCategory` | [OpenSdkSlotCategoryEnum](enums.md#enum-opensdkslotcategoryenum) | 储位种类 （slotCategoryInOpenSdk() 获取） |
| 2 | `orgCode` | String | 组织编码 （orgCode() 获取） |
| 3 | `slotType` | String | 储位类型 （slotType() 获取） |
| 4 | `cooX` | Float | x坐标 |
| 5 | `cooY` | Float | y坐标 |
| 6 | `cooZ` | Float | z坐标 |
| 7 | `binCategory` | String | 仓位种类 |
| 8 | `storageCarrier` | String | 载具编号（getStorageCode() 获取） |
| 9 | `map` | String | 地图编号（mapCode() 获取） |
| 10 | `area` | String | 区域编号（areaCode() 获取） |
| 11 | `eqp` | [OpenSdkEqptNo](#info-opensdkeqptno) | 外设对象 |
| 12 | `carrier` | ItemCarrier | 载具信息（getItem() 获取） |

<a id="opensdkslotno"></a>
<a id="info-opensdkslotno"></a>
## OpenSdkSlotNo

基线类：`robot.glory.tas.frame.model.fixresource.slot.dto.SlotNo`

| 项目 | 内容 |
| --- | --- |
| 字段总数 | 42 |
| 自身字段 | 33 个 |
| 继承来源 | `Slot`, `OpenSdkBaseSlot` |

| # | 字段名 | 类型 | 说明 |
| --- | --- | --- | --- |
| 1 | `pileCount` | int | 载具的堆叠个数 |
| 2 | `slotName` | String |  |
| 3 | `enableFlag` | Integer |  |
| 4 | `maxCapacity` | Integer |  |
| 5 | `maxTaskSend` | Integer | 下发任务数 |
| 6 | `dataLabel` | String | 自定义字段 |
| 7 | `robotTypes` | `List<String>` |  |
| 8 | `carrierDir` | String | 站点配置的货架方向 |
| 9 | `carrierTypes` | `List<String>` | 可存储的载具类型 |
| 10 | `cooX` | Float | X坐标 |
| 11 | `cooY` | Float | Y坐标 |
| 12 | `cooZ` | Float | Z坐标 |
| 13 | `carrier` | [Carrier](#opensdkbaseamrtask-carrier) |  |
| 14 | `siteType` | String |  |
| 15 | `inOutFlag` | String |  |
| 16 | `linkedCodes` | `List<String>` |  |
| 17 | `haveHolder` | Integer | 是否有支架 |
| 18 | `mapSwitchCode` | String |  |
| 19 | `stack` | [Stack](#opensdkslotno-stack) |  |
| 20 | `eqpt` | [Eqpt](#opensdkslotno-eqpt) |  |
| 21 | `binCategory` | String |  |
| 22 | `storageType` | String |  |
| 23 | `storageCode` | String |  |
| 24 | `channelCode` | String |  |
| 25 | `binType` | String |  |
| 26 | `singleFlag` | String |  |
| 27 | `level` | Integer |  |
| 28 | `rowCount` | Integer |  |
| 29 | `colCount` | Integer |  |
| 30 | `dockingFlag` | Integer | 仓位是否接驳仓位 |
| 31 | `mrtaSelect` | Integer | 仓位是否缓存位 |
| 32 | `preSiteCode` | String |  |
| 33 | `backSiteCode` | String |  |
| 34 | `slotCategoryEnum` | SlotCategoryEnum |  |
| 35 | `slotCategory` | String |  |
| 36 | `slotCode` | String |  |
| 37 | `orgCode` | String |  |
| 38 | `mapCode` | String |  |
| 39 | `areaCode` | String |  |
| 40 | `slotType` | String |  |
| 41 | `eqp` | [OpenSdkEqptNo](#info-opensdkeqptno) |  |
| 42 | `item` | [OpenSdkCarrierNo](#info-opensdkcarrierno) |  |

<a id="opensdkslotno-stack"></a>
### OpenSdkSlotNo.Stack

| # | 字段名 | 类型 | 说明 |
| --- | --- | --- | --- |

<a id="opensdkslotno-carrier"></a>
### OpenSdkSlotNo.Carrier

| # | 字段名 | 类型 | 说明 |
| --- | --- | --- | --- |

<a id="opensdkslotno-eqpt"></a>
### OpenSdkSlotNo.Eqpt

| # | 字段名 | 类型 | 说明 |
| --- | --- | --- | --- |

<a id="opensdktargetroute"></a>
<a id="info-opensdktargetroute"></a>
## OpenSdkTargetRoute

基线类：`robot.glory.tas.frame.model.task.dto.TargetRoute`

| 项目 | 内容 |
| --- | --- |
| 字段总数 | 13 |
| 自身字段 | 8 个 |
| 继承来源 | `TypeValue` |

| # | 字段名 | 类型 | 说明 |
| --- | --- | --- | --- |
| 1 | `seq` | Integer |  |
| 2 | `autoStart` | Integer |  |
| 3 | `operation` | String |  |
| 4 | `GROUPS` | String | 要求调度系统仅在当前指定的范围内选择机器人执行该步骤。可能出现任务步骤与车型不匹配的异常， |
| 5 | `ROBOTS` | String | 要求调度系统仅在当前指定的范围内选择机器人执行该步骤。可能出现任务步骤与车型不匹配的异常， |
| 6 | `robotType` | String |  |
| 7 | `robotCode` | `List<String>` |  |
| 8 | `extra` | [OpenSdkExtra](#info-opensdkextra) | targetRoute自定义扩展项 |
| 9 | `type` | String |  |
| 10 | `code` | String |  |
| 11 | `name` | String | 目标别名 |
| 12 | `eqptCode` | String | 外设编号 |
| 13 | `eqptName` | String | 外设名称 |

<a id="opensdktaskchainno"></a>
<a id="info-opensdktaskchainno"></a>
## OpenSdkTaskChainNo

基线类：`robot.glory.tas.frame.model.task.property.TaskChainNo`

| 项目 | 内容 |
| --- | --- |
| 字段总数 | 16 |
| 继承来源 | `TaskChainNo` |

| # | 字段名 | 类型 | 说明 |
| --- | --- | --- | --- |
| 1 | `taskChainCode` | String | 任务链编号, 唯一编号，初始值与businessKey一致 |
| 2 | `businessKey` | String | 业务编号，对应流程实例的业务键，与流程实例编号一一对应 |
| 3 | `taskChainType` | String | 任务链类型，对应流程定义编号(任务流程类型) |
| 4 | `taskGroupCode` | String | 任务组编号，一个任务组，如按组顺序出库 |
| 5 | `groupSeq` | Long | 按组顺序出库 |
| 6 | `seqTask` | Integer | 是否顺序出库 |
| 7 | `parentTaskCode` | String | 顺序出库父编号 |
| 8 | `seqId` | Long | 顺序出库序列 |
| 9 | `amrCode` | String | AMR编号，任务开始时记录设备编号 |
| 10 | `taskStatus` | String | 任务状态(1:已创建，2:已执行， 5：已取消， 9：已完成，10 : 已打断) |
| 11 | `maxTime` | Integer | 流程最大执行时间S (超时时长) |
| 12 | `priority` | Integer | 任务优先级 |
| 13 | `taskGenParam` | String | 任务链生成参数 |
| 14 | `taskCancelParam` | String | 任务取消参数 |
| 15 | `cancelReportConfig` | String | 取消上报的配置 |
| 16 | `mapCode` | String | 地图编号 |

<a id="opensdktaskreport"></a>
<a id="info-opensdktaskreport"></a>
## OpenSdkTaskReport

基线类：`robot.glory.tas.frame.model.robot.msg.rcs.receive.spi.task.param.TaskReport`

| 项目 | 内容 |
| --- | --- |
| 字段总数 | 11 |
| 自身字段 | 8 个 |
| 继承来源 | `RcsReport` |

| # | 字段名 | 类型 | 说明 |
| --- | --- | --- | --- |
| 1 | `task` | [Task](#opensdkbaseamrtask-task) | 任务信息 |
| 2 | `amr` | [Amr](#opensdkbaseamrtask-amr) | agv信息 |
| 3 | `carrier` | [Carrier](#opensdkbaseamrtask-carrier) | lmr/fmr/ctu使用，货物信息 |
| 4 | `report` | String | lmr/fmr/ctu使用，货物信息 |
| 5 | `finishInfo` | [FinishInfo](#opensdktaskreport-finishinfo) | 任务完成信息 |
| 6 | `work` | [Work](#opensdktaskreport-work) | 业务相关内容 |
| 7 | `statistics` | [Statistics](#opensdktaskreport-statistics) | 统计信息 |
| 8 | `extra` | [OpenSdkExtra](#info-opensdkextra) | 上报的额外信息 |
| 9 | `msgType` | String |  |
| 10 | `mapCode` | String |  |
| 11 | `reportType` | String |  |

<a id="opensdktaskreport-statistics"></a>
### OpenSdkTaskReport.Statistics

| # | 字段名 | 类型 | 说明 |
| --- | --- | --- | --- |
| 1 | `amrRunningDistance` | String | 已行驶距离 |
| 2 | `amrBattery` | Integer |  |
| 3 | `subTaskInfo` | List&lt;[SubTaskInfo](#opensdktaskreport-subtaskinfo)&gt; |  |

<a id="opensdktaskreport-subtaskinfo"></a>
### OpenSdkTaskReport.SubTaskInfo

| # | 字段名 | 类型 | 说明 |
| --- | --- | --- | --- |
| 1 | `sequence` | String | 序号 |
| 2 | `actionType` | String | 小车任务状态 0-设备移动；32-举；4-搬货架；6-放货架 |
| 3 | `finishTime` | String | 完成时间 |

<a id="opensdktaskreport-work"></a>
### OpenSdkTaskReport.Work

| # | 字段名 | 类型 | 说明 |
| --- | --- | --- | --- |
| 1 | `cancel` | [Cancel](#opensdktaskreport-cancel) | RCS任务执行阶段，CTU硬取消用 |
| 2 | `interrupt` | [Interrupt](#opensdktaskreport-interrupt) | RCS任务执行阶段，CTU硬取消用 |
| 3 | `scriptReport` | [ScriptReport](#opensdktaskreport-scriptreport) | RCS任务执行阶段，CTU硬取消用 |

<a id="opensdktaskreport-scriptreport"></a>
### OpenSdkTaskReport.ScriptReport

| # | 字段名 | 类型 | 说明 |
| --- | --- | --- | --- |
| 1 | `status` | String | 数字，目前是2和3，2完成，3失败 |
| 2 | `content` | Object | 字符串，目前和小车约定里面是JSON，RCS上报的是JSON字符串，使用时TAS将JSON字符串转成JSON对象使用，如果有错误，保留字符串 |

<a id="opensdktaskreport-interrupt"></a>
### OpenSdkTaskReport.Interrupt

| # | 字段名 | 类型 | 说明 |
| --- | --- | --- | --- |
| 1 | `abortTaskUid` | String | 被打断对象任务ID |
| 2 | `interruptTaskUid` | String | 打断对象任务ID |

<a id="opensdktaskreport-cancel"></a>
### OpenSdkTaskReport.Cancel

| # | 字段名 | 类型 | 说明 |
| --- | --- | --- | --- |
| 1 | `taskStage` | String | RCS任务执行阶段，CTU硬取消用 |

<a id="opensdktaskreport-finishinfo"></a>
### OpenSdkTaskReport.FinishInfo

| # | 字段名 | 类型 | 说明 |
| --- | --- | --- | --- |
| 1 | `cooX` | Float | 对接货架，ctu停靠在货架的哪个方向 |
| 2 | `cooY` | Float | 默认0在货架边的正中间，正数表示向前偏移，负数表示向后偏移 |
| 3 | `cooZ` | Float |  |
| 4 | `slot` | [Slot](#opensdktaskreport-slot) | 任务完成放货的储位 |
| 5 | `amrLock` | Integer |  |
| 6 | `carrierDir` | Float |  |
| 7 | `amrKeepCarrier` | int |  |
| 8 | `amrGetCarrier` | int |  |
| 9 | `statusCode` | Integer | 非必须 |

<a id="opensdktaskreport-carrier"></a>
### OpenSdkTaskReport.Carrier

| # | 字段名 | 类型 | 说明 |
| --- | --- | --- | --- |
| 1 | `carrierCategory` | String | 货物种类 |
| 2 | `carrierType` | String | 货物类型，字符串 |
| 3 | `carrierCode` | String | 货物识别id |

<a id="opensdktaskreport-task"></a>
### OpenSdkTaskReport.Task

| # | 字段名 | 类型 | 说明 |
| --- | --- | --- | --- |
| 1 | `orderUid` | String | 任务单号 |
| 2 | `taskUid` | String | 子任务单号 |
| 3 | `taskType` | String | 任务类型，根据实际情况 |

<a id="opensdktaskreport-amr"></a>
### OpenSdkTaskReport.Amr

| # | 字段名 | 类型 | 说明 |
| --- | --- | --- | --- |
| 1 | `amrCategory` | String | 类型名称 |
| 2 | `amrCode` | String | 指定AMR编号 |
| 3 | `bin` | List&lt;[Bin](#opensdkbaseamrtask-bin)&gt; | 选中的格子 ctu/cmr使用 |
| 4 | `startPos` | [StartPos](#opensdktaskreport-startpos) | CTU/CMR使用，实际执行任务的格子号 |
| 5 | `cobot` | `List<String>` | 合车任务，AMR编号 |

<a id="opensdktaskreport-bin"></a>
### OpenSdkTaskReport.Bin

| # | 字段名 | 类型 | 说明 |
| --- | --- | --- | --- |
| 1 | `rowCount` | String | 行 |
| 2 | `colCount` | String | 列 |
| 3 | `levelCount` | String | 非必须 |
| 4 | `direction` | String |  |
| 5 | `operation` | String | 必须 |
| 6 | `binCode` | String | 车位编号 |
| 7 | `carrier` | [Carrier](#opensdkbaseamrtask-carrier) | lmr/fmr/ctu使用，货物信息 |

<a id="opensdktaskreport-startpos"></a>
### OpenSdkTaskReport.StartPos

| # | 字段名 | 类型 | 说明 |
| --- | --- | --- | --- |
| 1 | `cooX` | String | 对接货架，ctu停靠在货架的哪个方向 |
| 2 | `cooY` | String | 默认0在货架边的正中间，正数表示向前偏移，负数表示向后偏移 |

<a id="opensdktaskreport-slot"></a>
### OpenSdkTaskReport.Slot

| # | 字段名 | 类型 | 说明 |
| --- | --- | --- | --- |
| 1 | `slotCategory` | String | 点位类型 |
| 2 | `slotCode` | String | 点位编号 |

<a id="opensdktransporttask"></a>
<a id="info-opensdktransporttask"></a>
## OpenSdkTransportTask

基线类：`robot.glory.tas.frame.model.task.property.TransportTask`

| 项目 | 内容 |
| --- | --- |
| 字段总数 | 27 |
| 继承来源 | `TransportTask` |

| # | 字段名 | 类型 | 说明 |
| --- | --- | --- | --- |
| 1 | `taskChainCode` | String |  |
| 2 | `taskChainType` | String |  |
| 3 | `businessKey` | String | 该任务链的业务KEY |
| 4 | `taskCode` | String |  |
| 5 | `amrCategory` | String |  |
| 6 | `taskGroupCode` | String |  |
| 7 | `taskType` | String |  |
| 8 | `taskStatus` | String |  |
| 9 | `priority` | Integer |  |
| 10 | `robotCode` | String |  |
| 11 | `robotType` | String |  |
| 12 | `subTaskGenParam` | String | 子任务生成参数 |
| 13 | `carrierCode` | String |  |
| 14 | `carrierCategory` | String |  |
| 15 | `carrierType` | String |  |
| 16 | `temporaryCarrier` | Integer | 是否临时搬运对象 |
| 17 | `startSiteCode` | String |  |
| 18 | `startSlotCategory` | String |  |
| 19 | `orgCode` | String |  |
| 20 | `mapCode` | String |  |
| 21 | `endMapCode` | String |  |
| 22 | `endSiteCode` | String |  |
| 23 | `endSlotCategory` | String |  |
| 24 | `interrupt` | Integer |  |
| 25 | `stuTask` | Integer |  |
| 26 | `cancelCrossChannelDocking` | Integer |  |
| 27 | `amrIn` | Integer |  |

<a id="opensdkupdatetask"></a>
<a id="info-opensdkupdatetask"></a>
## OpenSdkUpdateTask

基线类：`robot.glory.tas.frame.model.robot.msg.rcs.send.api.task.param.UpdateTask`

| 项目 | 内容 |
| --- | --- |
| 字段总数 | 7 |
| 自身字段 | 7 个 |

| # | 字段名 | 类型 | 说明 |
| --- | --- | --- | --- |
| 1 | `msgType` | String | 消息类型，固定值 UPDATE_TASK_REQ |
| 2 | `mapCode` | String | 地图编码 |
| 3 | `task` | [Task](#opensdkbaseamrtask-task) | 任务信息 |
| 4 | `carrier` | [Carrier](#opensdkbaseamrtask-carrier) | 载具信息 |
| 5 | `start` | [Start](#opensdkupdatetask-start) | 起点 |
| 6 | `end` | [End](#opensdkupdatetask-end) | 终点 |
| 7 | `work` | [Work](#opensdktaskreport-work) | 业务相关内容 |

<a id="opensdkupdatetask-task"></a>
### OpenSdkUpdateTask.Task

| # | 字段名 | 类型 | 说明 |
| --- | --- | --- | --- |
| 1 | `taskUid` | String | 子任务单号 |
| 2 | `taskType` | String | MOVE_CARRIER |
| 3 | `priority` | Integer |  |
| 4 | `timestamp` | [Timestamp](#opensdkupdatetask-timestamp) | 时间戳集合，包含截止时间、预期开始时间等 |

<a id="opensdkupdatetask-carrier"></a>
### OpenSdkUpdateTask.Carrier

| # | 字段名 | 类型 | 说明 |
| --- | --- | --- | --- |
| 1 | `carrierCategory` | String | 货物种类 pod-货架 pallet-托盘 box-料箱 |
| 2 | `carrierType` | String | 业务类型 |
| 3 | `carrierCode` | String | 载具编号 |

<a id="opensdkupdatetask-start"></a>
### OpenSdkUpdateTask.Start

| # | 字段名 | 类型 | 说明 |
| --- | --- | --- | --- |

<a id="opensdkupdatetask-end"></a>
### OpenSdkUpdateTask.End

| # | 字段名 | 类型 | 说明 |
| --- | --- | --- | --- |
| 1 | `cooX` | Float |  |
| 2 | `cooY` | Float |  |
| 3 | `cooZ` | Float |  |
| 4 | `amrDir` | Float |  |
| 5 | `carrierDir` | Float |  |
| 6 | `protectDis` | Integer |  |
| 7 | `mrtaSelect` | Integer |  |

<a id="opensdkupdatetask-slot"></a>
### OpenSdkUpdateTask.Slot

| # | 字段名 | 类型 | 说明 |
| --- | --- | --- | --- |
| 1 | `binType` | String | 仓位类型 |
| 2 | `slotCategory` | String | 储位种类 |
| 3 | `slotCode` | String | 编号 |
| 4 | `areaCode` | String | 区域编号，目标点是多工位时 |
| 5 | `shareType` | String | CTU拼单类型 |

<a id="opensdkupdatetask-work"></a>
### OpenSdkUpdateTask.Work

| # | 字段名 | 类型 | 说明 |
| --- | --- | --- | --- |
| 1 | `denseTask` | [DenseTask](#opensdkupdatetask-densetask) |  |
| 2 | `taskApplyReport` | [TaskApplyReport](#opensdkupdatetask-taskapplyreport) | 取放货申请业务 |
| 3 | `taskApplyReport` | return | 取放货申请业务 |
| 4 | `slot` | [Slot](#opensdktaskreport-slot) | 终点信息 |
| 5 | `slot` | return | 终点信息 |
| 6 | `ctuPickStation` | [CtuPickStation](#opensdkupdatetask-ctupickstation) |  |
| 7 | `ctuPickStation` | return |  |

<a id="opensdkupdatetask-taskapplyreport"></a>
### OpenSdkUpdateTask.TaskApplyReport

| # | 字段名 | 类型 | 说明 |
| --- | --- | --- | --- |
| 1 | `reportList` | List&lt;[ApplyReport](#opensdkupdatetask-applyreport)&gt; |  |

<a id="opensdkupdatetask-applyreport"></a>
### OpenSdkUpdateTask.ApplyReport

| # | 字段名 | 类型 | 说明 |
| --- | --- | --- | --- |
| 1 | `operation` | String |  |
| 2 | `continuePermission` | String |  |
| 3 | `timing` | String |  |
| 4 | `distance` | Float |  |
| 5 | `taskLock` | Integer |  |

<a id="opensdkupdatetask-densetask"></a>
### OpenSdkUpdateTask.DenseTask

| # | 字段名 | 类型 | 说明 |
| --- | --- | --- | --- |
| 1 | `carrierPos` | String | 非必须 |
| 2 | `depthOffset` | Integer |  |

<a id="opensdkupdatetask-timestamp"></a>
### OpenSdkUpdateTask.Timestamp

| # | 字段名 | 类型 | 说明 |
| --- | --- | --- | --- |
| 1 | `deadline` | String |  |
| 2 | `expectedStartTime` | String |  |

<a id="opensdkupdatetask-ctupickstation"></a>
### OpenSdkUpdateTask.CtuPickStation

| # | 字段名 | 类型 | 说明 |
| --- | --- | --- | --- |
| 1 | `pickStationCode` | String | 拣选站编号 |

<a id="opensdkupdatetaskresult"></a>
<a id="info-opensdkupdatetaskresult"></a>
## OpenSdkUpdateTaskResult

基线类：`robot.glory.tas.frame.model.robot.msg.rcs.send.api.task.result.UpdateTaskResult`

| 项目 | 内容 |
| --- | --- |
| 字段总数 | 5 |
| 自身字段 | 5 个 |

| # | 字段名 | 类型 | 说明 |
| --- | --- | --- | --- |
| 1 | `msgType` | String | 消息类型 |
| 2 | `mapCode` | String | 地图编码 |
| 3 | `code` | String | 返回状态码 |
| 4 | `message` | String | 预留，对错误信息进行补充 |
| 5 | `task` | [Task](#opensdkbaseamrtask-task) | 任务信息 |

<a id="opensdkupdatetaskresult-task"></a>
### OpenSdkUpdateTaskResult.Task

| # | 字段名 | 类型 | 说明 |
| --- | --- | --- | --- |
| 1 | `taskUid` | String | 子任务单号 |
| 2 | `taskType` | String | MOVE_CARRIER |
