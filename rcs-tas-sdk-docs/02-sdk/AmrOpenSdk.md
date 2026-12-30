---
title: "AmrOpenSdk(设备SDK)"
section: "SDK"
type: category
source: "https://192.168.6.21/web/rcs/docs/sdk/#amropensdk-设备sdk"
items: ["getAmrBusinessStatusByDataLabel", "updateDataLabelByAmr", "getSiteAmrCode", "getAmr", "getAmrModel", "findAmr", "freeAmrToRcs", "getAmrSlotCode", "getAmrSlot", "getSlotAmrCode", "getAmrBusinessStatus", "lockAmr", "amrInSlotCode", "getAmrNumControlCount", "queryRobotStatus"]
tags: ["Amr", "Open", "Sdk", "设备SDK"]
---

<a id="amropensdk-设备sdk"></a>
# AmrOpenSdk(设备SDK)

> 分区: SDK · 条目: 15 · 原页锚点: `amropensdk-设备sdk`

## 目录

| 条目 | 说明 |
| --- | --- |
| [`getAmrBusinessStatusByDataLabel`](#getamrbusinessstatusbydatalabel) | 根据扩展字段查询，获取车业务状态。 |
| [`updateDataLabelByAmr`](#updatedatalabelbyamr) | 根据车编号更新扩展值。 |
| [`getSiteAmrCode`](#getsiteamrcode) | 通过点位名称获取点位上记录的车号。 |
| [`getAmr`](#getamr) | 通过Amr编号获取车型对象。 |
| [`getAmrModel`](#getamrmodel) |  |
| [`findAmr`](#findamr) | 确定车型。 |
| [`freeAmrToRcs`](#freeamrtorcs) | 释放小车。 |
| [`getAmrSlotCode`](#getamrslotcode) |  |
| [`getAmrSlot`](#getamrslot) |  |
| [`getSlotAmrCode`](#getslotamrcode) |  |
| [`getAmrBusinessStatus`](#getamrbusinessstatus) |  |
| [`lockAmr`](#lockamr) | 锁定并挑选小车。 |
| [`amrInSlotCode`](#amrinslotcode) | 是否有AMR在指定位置。 |
| [`getAmrNumControlCount`](#getamrnumcontrolcount) | 地图该车类型的水位数 |
| [`queryRobotStatus`](#queryrobotstatus-1) |  |

<a id="getamrbusinessstatusbydatalabel"></a>
## getAmrBusinessStatusByDataLabel

根据扩展字段查询，获取车业务状态。

**sdk调用：** `amrOpenSdk.getAmrBusinessStatusByDataLabel(dataLabel)`

**输入字段**

| 字段名 | 字段类型 | 解释 |
| --- | --- | --- |
| `dataLabel` | 字符串 | 扩展值 |

**输出字段**

| 字段类型 | 解释 |
| --- | --- |
| List&lt;[OpenSdkAmrBusinessStatusDTO](../07-native/dto.md#model-dto-opensdkamrbusinessstatusdto)&gt; | 车业务状态集合 |

<a id="updatedatalabelbyamr"></a>
## updateDataLabelByAmr

根据车编号更新扩展值。

**sdk调用：** `amrOpenSdk.updateDataLabelByAmr(amrCode, dataLabel)`

**输入字段**

| 字段名 | 字段类型 | 解释 |
| --- | --- | --- |
| `amrCode` | 字符串 | 车编号 |
| `dataLabel` | 字符串 | 扩展值 |

**输出字段**

| 字段类型 | 解释 |
| --- | --- |
| Boolean | 是否更新成功 |

<a id="getsiteamrcode"></a>
## getSiteAmrCode

通过点位名称获取点位上记录的车号。

**sdk调用：** `amrOpenSdk.getSiteAmrCode(siteName)`

**输入字段**

| 字段名 | 字段类型 | 解释 |
| --- | --- | --- |
| `siteName` | 字符串 | 站点名称 |

**输出字段**

| 字段类型 | 解释 |
| --- | --- |
| String | 车编号 |

<a id="getamr"></a>
## getAmr

通过Amr编号获取车型对象。

**sdk调用：** `amrOpenSdk.getAmr(amrCode)`

**输入字段**

| 字段名 | 字段类型 | 解释 |
| --- | --- | --- |
| `amrCode` | 字符串 | Amr编号 |

**输出字段**

| 字段类型 | 解释 |
| --- | --- |
| [OpenSdkAmrNo](../06-baseline/info.md#info-opensdkamrno) | 车型对象 |

<a id="getamrmodel"></a>
## getAmrModel

**sdk调用：** `amrOpenSdk.getAmrModel(amrCode, execution)`

**输入字段**

| 字段名 | 字段类型 | 解释 |
| --- | --- | --- |
| `amrCode` | 字符串 | Amr编号 |
| `execution` | DelegateExecution | 流程执行上下文 |

**输出字段**

| 字段类型 | 解释 |
| --- | --- |
| [OpenSdkAmrModel](../06-baseline/info.md#info-opensdkamrmodel) | 车型模型 |

<a id="findamr"></a>
## findAmr

确定车型。

**sdk调用：** `amrOpenSdk.findAmr(findAmrParam)`

**输入字段**

| 字段名 | 字段类型 | 解释 |
| --- | --- | --- |
| `findAmrParam` | [OpenSdkFindAmrParam](../06-baseline/param.md#param-opensdkfindamrparam) | 查找参数 |

**输出字段**

| 字段类型 | 解释 |
| --- | --- |
| [OpenSdkAmrNo](../06-baseline/info.md#info-opensdkamrno) | 车型对象 |

<a id="freeamrtorcs"></a>
## freeAmrToRcs

释放小车。

**sdk调用：** `amrOpenSdk.freeAmrToRcs(amrCode)`

**输入字段**

| 字段名 | 字段类型 | 解释 |
| --- | --- | --- |
| `amrCode` | 字符串 | 车编号 |

**输出字段**

| 字段类型 | 解释 |
| --- | --- |
| boolean | 是否成功 |

<a id="getamrslotcode"></a>
## getAmrSlotCode

**sdk调用：** `amrOpenSdk.getAmrSlotCode(amrCode)`

**输入字段**

| 字段名 | 字段类型 | 解释 |
| --- | --- | --- |
| `amrCode` | 字符串 | 车编号 |

**输出字段**

| 字段类型 | 解释 |
| --- | --- |
| String | 站点/仓位编号 |

<a id="getamrslot"></a>
## getAmrSlot

**sdk调用：** `amrOpenSdk.getAmrSlot(amrCode, cascade)`

**输入字段**

| 字段名 | 字段类型 | 解释 |
| --- | --- | --- |
| `amrCode` | 字符串 | 车编号 |
| `cascade` | 布尔值 | 是否级联 |

**输出字段**

| 字段类型 | 解释 |
| --- | --- |
| [OpenSdkSlotNo](../06-baseline/info.md#info-opensdkslotno) | 存储对象 |

<a id="getslotamrcode"></a>
## getSlotAmrCode

**sdk调用：** `amrOpenSdk.getSlotAmrCode(slotCategory, slotCode)`

**输入字段**

| 字段名 | 字段类型 | 解释 |
| --- | --- | --- |
| `slotCategory` | 字符串 | 存储对象类型 |
| `slotCode` | 字符串 | 存储对象编号 |

**输出字段**

| 字段类型 | 解释 |
| --- | --- |
| String | 车编号 |

<a id="getamrbusinessstatus"></a>
## getAmrBusinessStatus

**sdk调用：** `amrOpenSdk.getAmrBusinessStatus(amrCode)`

**输入字段**

| 字段名 | 字段类型 | 解释 |
| --- | --- | --- |
| `amrCode` | 字符串 | 车编号 |

**输出字段**

| 字段类型 | 解释 |
| --- | --- |
| [OpenSdkAmrBusinessStatus](../06-baseline/domain-models.md#domain-opensdkamrbusinessstatus) | 车业务状态 |

<a id="lockamr"></a>
## lockAmr

锁定并挑选小车。

**sdk调用：** `amrOpenSdk.lockAmr(lockOrderUid, mapCode, amrCategory, amrTypes, amrCode, siteCode, areaCode, includingChargingAmr, battery)`

**输入字段**

| 字段名 | 字段类型 | 解释 |
| --- | --- | --- |
| `lockOrderUid` | 字符串 | 锁定唯一标识 |
| `mapCode` | 字符串 | 地图编号 |
| `amrCategory` | 字符串 | 车种类 |
| `amrTypes` | 字符串 | 车型 |
| `amrCode` | 字符串 | 车编号 |
| `siteCode` | 字符串 | 站点编号 |
| `areaCode` | 字符串 | 区域编号 |
| `includingChargingAmr` | 布尔值 | 是否包含充电中的车 |
| `battery` | 字符串 | 电量 |

**输出字段**

| 字段类型 | 解释 |
| --- | --- |
| String | 选中车编号 |

<a id="amrinslotcode"></a>
## amrInSlotCode

是否有AMR在指定位置。

**sdk调用：** `amrOpenSdk.amrInSlotCode(amrNo, slotCode)`

**输入字段**

| 字段名 | 字段类型 | 解释 |
| --- | --- | --- |
| `amrNo` | [OpenSdkAmrNo](../06-baseline/info.md#info-opensdkamrno) | 车型对象 |
| `slotCode` | 字符串 | 位置编号 |

**输出字段**

| 字段类型 | 解释 |
| --- | --- |
| Boolean | 是否存在 |

<a id="getamrnumcontrolcount"></a>
## getAmrNumControlCount

地图该车类型的水位数

**sdk调用：** `amrOpenSdk.getAmrNumControlCount(amrCode, mapCode)`

**输入字段**

| 字段名 | 字段类型 | 解释 |
| --- | --- | --- |
| `amrCode` | 字符串 | 车编号 |
| `mapCode` | 字符串 | 地图编号 |

**输出字段**

| 字段类型 | 解释 |
| --- | --- |
| int | 控制数量 |

<a id="queryrobotstatus-1"></a>
## queryRobotStatus

**sdk调用：** `amrOpenSdk.queryRobotStatus(amrCode)`

**输入字段**

| 字段名 | 字段类型 | 解释 |
| --- | --- | --- |
| `amrCode` | 字符串 | 车编号 |

**输出字段**

| 字段类型 | 解释 |
| --- | --- |
| [OpenSdkRobotQueryResult](../06-baseline/result.md#result-opensdkrobotqueryresult) | 机器人状态查询结果 |
