---
title: "SubTaskOpenSdk(子任务SDK)"
section: "SDK"
type: category
source: "https://192.168.6.21/web/rcs/docs/sdk/#subtaskopensdk-子任务sdk"
items: ["findByParam", "getStatusBySubTaskCode", "getSubTask", "getTransportTask", "getMoveTask", "cancelSubTask", "reExecSubTask", "getDetectTask", "getChargeTask", "updateSubTaskEndSlot", "updateTaskToRcs", "getLatestSubTaskCode", "getActuatorTask", "getAmrScriptControlTask", "getChangeMapTask", "softCancelSubTask(单参数)", "softCancelSubTask(双参数)", "softCancelSubTaskSystemAuto(双参数)", "softCancelSubTaskSystemAuto(三参数)", "softCancelSubTaskByTaskChain", "checkNextTask"]
tags: ["Sub", "Task", "Open", "Sdk", "子任务SDK"]
---

<a id="subtaskopensdk-子任务sdk"></a>
# SubTaskOpenSdk(子任务SDK)

> 分区: SDK · 条目: 21 · 原页锚点: `subtaskopensdk-子任务sdk`

## 目录

| 条目 | 说明 |
| --- | --- |
| [`findByParam`](#findbyparam-10) | 条件查询子任务。 |
| [`getStatusBySubTaskCode`](#getstatusbysubtaskcode) | 查询子任务对应任务阶段。 |
| [`getSubTask`](#getsubtask) | 通过子任务编号获取子任务。 |
| [`getTransportTask`](#gettransporttask) | 获取搬运任务。 |
| [`getMoveTask`](#getmovetask) | 获取小车移动任务。 |
| [`cancelSubTask`](#cancelsubtask) | 取消子任务。 |
| [`reExecSubTask`](#reexecsubtask) | 重发子任务。 |
| [`getDetectTask`](#getdetecttask) | 获取探测任务。 |
| [`getChargeTask`](#getchargetask) | 获取充电任务。 |
| [`updateSubTaskEndSlot`](#updatesubtaskendslot) | 更新子任务终点 |
| [`updateTaskToRcs`](#updatetasktorcs) |  |
| [`getLatestSubTaskCode`](#getlatestsubtaskcode) | 获取最新子任务。 |
| [`getActuatorTask`](#getactuatortask) | 获取执行机构动作任务。 |
| [`getAmrScriptControlTask`](#getamrscriptcontroltask) |  |
| [`getChangeMapTask`](#getchangemaptask) | 获取切换地图任务。 |
| [`softCancelSubTask(单参数)`](#softcancelsubtask-单参数) | 软取消结束子任务。 |
| [`softCancelSubTask(双参数)`](#softcancelsubtask-双参数) | 软取消子任务，是否强制不生成回库任务。 |
| [`softCancelSubTaskSystemAuto(双参数)`](#softcancelsubtasksystemauto-双参数) | 系统自动软取消子任务。 |
| [`softCancelSubTaskSystemAuto(三参数)`](#softcancelsubtasksystemauto-三参数) | 系统自动软取消子任务（带原因）。 |
| [`softCancelSubTaskByTaskChain`](#softcancelsubtaskbytaskchain) | 按任务链软取消子任务。 |
| [`checkNextTask`](#checknexttask) | 检验同货架同终点是否存在下一个顺序出库任务，如果存在则强制结束 |

<a id="findbyparam-10"></a>
## findByParam

条件查询子任务。

**sdk调用：** `subTaskOpenSdk.findByParam(param)`

**输入字段**

| 字段名 | 字段类型 | 解释 |
| --- | --- | --- |
| `param` | [OpenSdkSubTaskModelParam](../07-native/param.md#model-param-opensdksubtaskmodelparam) | 条件参数 |

**输出字段**

| 字段类型 | 解释 |
| --- | --- |
| List&lt;[OpenSdkSubTaskDTO](../07-native/dto.md#model-dto-opensdksubtaskdto)&gt; | 子任务集合 |

<a id="getstatusbysubtaskcode"></a>
## getStatusBySubTaskCode

查询子任务对应任务阶段。

**sdk调用：** `subTaskOpenSdk.getStatusBySubTaskCode(subTaskCode)`

**输入字段**

| 字段名 | 字段类型 | 解释 |
| --- | --- | --- |
| `subTaskCode` | 字符串 | 子任务编号 |

**输出字段**

| 字段类型 | 解释 |
| --- | --- |
| Integer | 任务阶段（-1不存在/1开始/2走出储位/3完成） |

<a id="getsubtask"></a>
## getSubTask

通过子任务编号获取子任务。

**sdk调用：** `subTaskOpenSdk.getSubTask(subTaskCode)`

**输入字段**

| 字段名 | 字段类型 | 解释 |
| --- | --- | --- |
| `subTaskCode` | 字符串 | 子任务编号 |

**输出字段**

| 字段类型 | 解释 |
| --- | --- |
| [OpenSdkSubTask](../06-baseline/domain-models.md#domain-opensdksubtask) | 子任务对象 |

<a id="gettransporttask"></a>
## getTransportTask

获取搬运任务。

**sdk调用：** `subTaskOpenSdk.getTransportTask(subTaskCode)`

**输入字段**

| 字段名 | 字段类型 | 解释 |
| --- | --- | --- |
| `subTaskCode` | 字符串 | 子任务编号 |

**输出字段**

| 字段类型 | 解释 |
| --- | --- |
| [OpenSdkTransportTask](../06-baseline/info.md#info-opensdktransporttask) | 搬运任务对象 |

<a id="getmovetask"></a>
## getMoveTask

获取小车移动任务。

**sdk调用：** `subTaskOpenSdk.getMoveTask(subTaskCode)`

**输入字段**

| 字段名 | 字段类型 | 解释 |
| --- | --- | --- |
| `subTaskCode` | 字符串 | 子任务编号 |

**输出字段**

| 字段类型 | 解释 |
| --- | --- |
| [OpenSdkMoveTask](../06-baseline/info.md#info-opensdkmovetask) | 移动任务对象 |

<a id="cancelsubtask"></a>
## cancelSubTask

取消子任务。

**sdk调用：** `subTaskOpenSdk.cancelSubTask(subTaskCode)`

**输入字段**

| 字段名 | 字段类型 | 解释 |
| --- | --- | --- |
| `subTaskCode` | 字符串 | 子任务编号 |

无返回值

<a id="reexecsubtask"></a>
## reExecSubTask

重发子任务。

**sdk调用：** `subTaskOpenSdk.reExecSubTask(subTaskCode, amrCode, priority)`

**输入字段**

| 字段名 | 字段类型 | 解释 |
| --- | --- | --- |
| `subTaskCode` | 字符串 | 子任务编号 |
| `amrCode` | 字符串 | 小车编号 |
| `priority` | Integer | 优先级（1~120） |

**输出字段**

| 字段类型 | 解释 |
| --- | --- |
| [OpenSdkSubTask](../06-baseline/domain-models.md#domain-opensdksubtask) | 重发的子任务对象 |

<a id="getdetecttask"></a>
## getDetectTask

获取探测任务。

**sdk调用：** `subTaskOpenSdk.getDetectTask(subTaskCode)`

**输入字段**

| 字段名 | 字段类型 | 解释 |
| --- | --- | --- |
| `subTaskCode` | 字符串 | 子任务编号 |

**输出字段**

| 字段类型 | 解释 |
| --- | --- |
| [OpenSdkDetectTask](../06-baseline/info.md#info-opensdkdetecttask) | 探测任务对象 |

<a id="getchargetask"></a>
## getChargeTask

获取充电任务。

**sdk调用：** `subTaskOpenSdk.getChargeTask(subTaskCode)`

**输入字段**

| 字段名 | 字段类型 | 解释 |
| --- | --- | --- |
| `subTaskCode` | 字符串 | 子任务编号 |

**输出字段**

| 字段类型 | 解释 |
| --- | --- |
| [OpenSdkChargeTask](../06-baseline/info.md#info-opensdkchargetask) | 充电任务对象 |

<a id="updatesubtaskendslot"></a>
## updateSubTaskEndSlot

更新子任务终点

**sdk调用：** `subTaskOpenSdk.updateSubTaskEndSlot(subTaskCode, mrtaSelect, endSlot)`

**输入字段**

| 字段名 | 字段类型 | 解释 |
| --- | --- | --- |
| `subTaskCode` | 字符串 | 子任务编号 |
| `mrtaSelect` | Integer | 终点是否算法挑选 1: 是 0: 否 |
| `endSlot` | [OpenSdkSlotModel](../06-baseline/info.md#info-opensdkslotmodel) | 终点存储对象 |

**输出字段**

| 字段类型 | 解释 |
| --- | --- |
| boolean | 是否成功 |

<a id="updatetasktorcs"></a>
## updateTaskToRcs

**sdk调用：** `subTaskOpenSdk.updateTaskToRcs(updateTask)`

**输入字段**

| 字段名 | 字段类型 | 解释 |
| --- | --- | --- |
| `updateTask` | [OpenSdkUpdateTask](../06-baseline/info.md#info-opensdkupdatetask) | 更新任务参数 |

**输出字段**

| 字段类型 | 解释 |
| --- | --- |
| [OpenSdkUpdateTaskResult](../06-baseline/info.md#info-opensdkupdatetaskresult) | 更新结果 |

<a id="getlatestsubtaskcode"></a>
## getLatestSubTaskCode

获取最新子任务。

**sdk调用：** `subTaskOpenSdk.getLatestSubTaskCode(subTaskCode)`

**输入字段**

| 字段名 | 字段类型 | 解释 |
| --- | --- | --- |
| `subTaskCode` | 字符串 | 子任务编号 |

**输出字段**

| 字段类型 | 解释 |
| --- | --- |
| [OpenSdkSubTask](../06-baseline/domain-models.md#domain-opensdksubtask) | 最新子任务对象 |

<a id="getactuatortask"></a>
## getActuatorTask

获取执行机构动作任务。

**sdk调用：** `subTaskOpenSdk.getActuatorTask(subTaskCode)`

**输入字段**

| 字段名 | 字段类型 | 解释 |
| --- | --- | --- |
| `subTaskCode` | 字符串 | 子任务编号 |

**输出字段**

| 字段类型 | 解释 |
| --- | --- |
| [OpenSdkActuatorTask](../06-baseline/info.md#info-opensdkactuatortask) | 执行机构动作任务对象 |

<a id="getamrscriptcontroltask"></a>
## getAmrScriptControlTask

**sdk调用：** `subTaskOpenSdk.getAmrScriptControlTask(subTaskCode)`

**输入字段**

| 字段名 | 字段类型 | 解释 |
| --- | --- | --- |
| `subTaskCode` | 字符串 | 子任务编号 |

**输出字段**

| 字段类型 | 解释 |
| --- | --- |
| [OpenSdkAmrScriptControlTask](../06-baseline/info.md#info-opensdkamrscriptcontroltask) | 脚本控制任务对象 |

<a id="getchangemaptask"></a>
## getChangeMapTask

获取切换地图任务。

**sdk调用：** `subTaskOpenSdk.getChangeMapTask(subTaskCode)`

**输入字段**

| 字段名 | 字段类型 | 解释 |
| --- | --- | --- |
| `subTaskCode` | 字符串 | 子任务编号 |

**输出字段**

| 字段类型 | 解释 |
| --- | --- |
| [OpenSdkChangeMapTask](../06-baseline/info.md#info-opensdkchangemaptask) | 切换地图任务对象 |

<a id="softcancelsubtask-单参数"></a>
## softCancelSubTask(单参数)

软取消结束子任务。

**sdk调用：** `subTaskOpenSdk.softCancelSubTask(subTaskCode)`

**输入字段**

| 字段名 | 字段类型 | 解释 |
| --- | --- | --- |
| `subTaskCode` | 字符串 | 子任务编号 |

无返回值

<a id="softcancelsubtask-双参数"></a>
## softCancelSubTask(双参数)

软取消子任务，是否强制不生成回库任务。

**sdk调用：** `subTaskOpenSdk.softCancelSubTask(subTaskCode, noGenReturnTask)`

**输入字段**

| 字段名 | 字段类型 | 解释 |
| --- | --- | --- |
| `subTaskCode` | 字符串 | 子任务编号 |
| `noGenReturnTask` | 布尔值 | 是否强制不生成回库任务 |

无返回值

<a id="softcancelsubtasksystemauto-双参数"></a>
## softCancelSubTaskSystemAuto(双参数)

系统自动软取消子任务。

**sdk调用：** `subTaskOpenSdk.softCancelSubTaskSystemAuto(subTaskCode, noGenReturnTask)`

**输入字段**

| 字段名 | 字段类型 | 解释 |
| --- | --- | --- |
| `subTaskCode` | 字符串 | 子任务编号 |
| `noGenReturnTask` | 布尔值 | 是否强制不生成回库任务 |

无返回值

<a id="softcancelsubtasksystemauto-三参数"></a>
## softCancelSubTaskSystemAuto(三参数)

系统自动软取消子任务（带原因）。

**sdk调用：** `subTaskOpenSdk.softCancelSubTaskSystemAuto(subTaskCode, noGenReturnTask, reason)`

**输入字段**

| 字段名 | 字段类型 | 解释 |
| --- | --- | --- |
| `subTaskCode` | 字符串 | 子任务编号 |
| `noGenReturnTask` | 布尔值 | 是否强制不生成回库任务 |
| `reason` | 字符串 | 原因 |

无返回值

<a id="softcancelsubtaskbytaskchain"></a>
## softCancelSubTaskByTaskChain

按任务链软取消子任务。

**sdk调用：** `subTaskOpenSdk.softCancelSubTaskByTaskChain(taskChainCode)`

**输入字段**

| 字段名 | 字段类型 | 解释 |
| --- | --- | --- |
| `taskChainCode` | 字符串 | 任务链编号 |

无返回值

<a id="checknexttask"></a>
## checkNextTask

检验同货架同终点是否存在下一个顺序出库任务，如果存在则强制结束

**sdk调用：** `subTaskOpenSdk.checkNextTask(transportTask, execution)`

**输入字段**

| 字段名 | 字段类型 | 解释 |
| --- | --- | --- |
| `transportTask` | [OpenSdkTransportTask](../06-baseline/info.md#info-opensdktransporttask) | 搬运任务 |
| `execution` | DelegateExecution | 流程执行上下文 |

**输出字段**

| 字段类型 | 解释 |
| --- | --- |
| String | 下一个任务编号 |
