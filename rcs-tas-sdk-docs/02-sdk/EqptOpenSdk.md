---
title: "EqptOpenSdk(外设SDK)"
section: "SDK"
type: category
source: "https://192.168.6.21/web/rcs/docs/sdk/#eqptopensdk-外设sdk"
items: ["findByParam", "trafficLightOperation", "getEqptBySlot", "getEqpt", "getEqptBySite", "getEqptBySlotInner", "getEqptBySlotCode", "releaseByEqptCode"]
tags: ["Eqpt", "Open", "Sdk", "外设SDK"]
---

<a id="eqptopensdk-外设sdk"></a>
# EqptOpenSdk(外设SDK)

> 分区: SDK · 条目: 8 · 原页锚点: `eqptopensdk-外设sdk`

## 目录

| 条目 | 说明 |
| --- | --- |
| [`findByParam`](#findbyparam-1) | 条件查询外设信息。 |
| [`trafficLightOperation`](#trafficlightoperation) | 通知红绿灯功能。 |
| [`getEqptBySlot`](#geteqptbyslot) | 根据站点获取外设功能。 |
| [`getEqpt`](#geteqpt) | 获取设备信息。 |
| [`getEqptBySite`](#geteqptbysite) | 通过站点获取外设信息。 |
| [`getEqptBySlotInner`](#geteqptbyslotinner) |  |
| [`getEqptBySlotCode`](#geteqptbyslotcode) |  |
| [`releaseByEqptCode`](#releasebyeqptcode) | 通过外设编号释放外设。 |

<a id="findbyparam-1"></a>
## findByParam

条件查询外设信息。

**sdk调用：** `eqptOpenSdk.findByParam(param)`

**输入字段**

| 字段名 | 字段类型 | 解释 |
| --- | --- | --- |
| `param` | [OpenSdkEqptInfoModelParam](../07-native/param.md#model-param-opensdkeqptinfomodelparam) | 条件参数 |

**输出字段**

| 字段类型 | 解释 |
| --- | --- |
| List&lt;[OpenSdkEqptInfoDTO](../07-native/dto.md#model-dto-opensdkeqptinfodto)&gt; | 外设信息集合 |

<a id="trafficlightoperation"></a>
## trafficLightOperation

通知红绿灯功能。

**sdk调用：** `eqptOpenSdk.trafficLightOperation(eqptCode, operate)`

**输入字段**

| 字段名 | 字段类型 | 解释 |
| --- | --- | --- |
| `eqptCode` | 字符串 | 外设编号 |
| `operate` | 字符串 | red：红灯 green：绿灯 |

**输出字段**

| 字段类型 | 解释 |
| --- | --- |
| Boolean | 是否成功 |

<a id="geteqptbyslot"></a>
## getEqptBySlot

根据站点获取外设功能。

**sdk调用：** `eqptOpenSdk.getEqptBySlot(slotCode, eqptType)`

**输入字段**

| 字段名 | 字段类型 | 解释 |
| --- | --- | --- |
| `slotCode` | 字符串 | 站点编号或站点名称 |
| `eqptType` | 字符串 | 外设类型 |

**输出字段**

| 字段类型 | 解释 |
| --- | --- |
| List&lt;[OpenSdkEqptInfoDTO](../07-native/dto.md#model-dto-opensdkeqptinfodto)&gt; | 外设信息集合 |

<a id="geteqpt"></a>
## getEqpt

获取设备信息。

**sdk调用：** `eqptOpenSdk.getEqpt(eqptCode)`

**输入字段**

| 字段名 | 字段类型 | 解释 |
| --- | --- | --- |
| `eqptCode` | 字符串 | 设备编号 |

**输出字段**

| 字段类型 | 解释 |
| --- | --- |
| [OpenSdkEqptNo](../06-baseline/info.md#info-opensdkeqptno) | 设备对象 |

<a id="geteqptbysite"></a>
## getEqptBySite

通过站点获取外设信息。

**sdk调用：** `eqptOpenSdk.getEqptBySite(siteCode)`

**输入字段**

| 字段名 | 字段类型 | 解释 |
| --- | --- | --- |
| `siteCode` | 字符串 | 站点编号 |

**输出字段**

| 字段类型 | 解释 |
| --- | --- |
| [OpenSdkEqptNo](../06-baseline/info.md#info-opensdkeqptno) | 设备对象 |

<a id="geteqptbyslotinner"></a>
## getEqptBySlotInner

**sdk调用：** `eqptOpenSdk.getEqptBySlotInner(slotCategory, slotCode)`

**输入字段**

| 字段名 | 字段类型 | 解释 |
| --- | --- | --- |
| `slotCategory` | 字符串 | 存储对象类型 |
| `slotCode` | 字符串 | 存储对象编号 |

**输出字段**

| 字段类型 | 解释 |
| --- | --- |
| [OpenSdkEqptNo](../06-baseline/info.md#info-opensdkeqptno) | 设备对象 |

<a id="geteqptbyslotcode"></a>
## getEqptBySlotCode

**sdk调用：** `eqptOpenSdk.getEqptBySlotCode(slotCode)`

**输入字段**

| 字段名 | 字段类型 | 解释 |
| --- | --- | --- |
| `slotCode` | 字符串 | 存储对象编号 |

**输出字段**

| 字段类型 | 解释 |
| --- | --- |
| [OpenSdkEqptNo](../06-baseline/info.md#info-opensdkeqptno) | 设备对象 |

<a id="releasebyeqptcode"></a>
## releaseByEqptCode

通过外设编号释放外设。

**sdk调用：** `eqptOpenSdk.releaseByEqptCode(eqptCode, taskCode)`

**输入字段**

| 字段名 | 字段类型 | 解释 |
| --- | --- | --- |
| `eqptCode` | 字符串 | 设备编号 |
| `taskCode` | 字符串 | 任务编号 |

无返回值
