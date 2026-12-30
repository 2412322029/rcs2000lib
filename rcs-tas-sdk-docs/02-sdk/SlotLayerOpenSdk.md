---
title: "SlotLayerOpenSdk(存储单元层次SDK)"
section: "SDK"
type: category
source: "https://192.168.6.21/web/rcs/docs/sdk/#slotlayeropensdk-存储单元层次sdk"
items: ["findByParam", "getSlotLayerInSite"]
tags: ["Slot", "Layer", "Open", "Sdk", "存储单元层次SDK"]
---

<a id="slotlayeropensdk-存储单元层次sdk"></a>
# SlotLayerOpenSdk(存储单元层次SDK)

> 分区: SDK · 条目: 2 · 原页锚点: `slotlayeropensdk-存储单元层次sdk`

## 目录

| 条目 | 说明 |
| --- | --- |
| [`findByParam`](#findbyparam-5) | 条件查询堆叠信息。 |
| [`getSlotLayerInSite`](#getslotlayerinsite) | 查询站点上的堆叠载具信息。 |

<a id="findbyparam-5"></a>
## findByParam

条件查询堆叠信息。

**sdk调用：** `slotLayerOpenSdk.findByParam(param)`

**输入字段**

| 字段名 | 字段类型 | 解释 |
| --- | --- | --- |
| `param` | [OpenSdkSlotLayerModelParam](../07-native/param.md#model-param-opensdkslotlayermodelparam) | 条件参数 |

**输出字段**

| 字段类型 | 解释 |
| --- | --- |
| List&lt;[OpenSdkSlotLayerDTO](../07-native/dto.md#model-dto-opensdkslotlayerdto)&gt; | 堆叠信息集合 |

<a id="getslotlayerinsite"></a>
## getSlotLayerInSite

查询站点上的堆叠载具信息。

**sdk调用：** `slotLayerOpenSdk.getSlotLayerInSite(siteCode, colCount)`

**输入字段**

| 字段名 | 字段类型 | 解释 |
| --- | --- | --- |
| `siteCode` | 字符串 | 站点编号或站点名称 |
| `colCount` | Integer | 层数（可为空） |

**输出字段**

| 字段类型 | 解释 |
| --- | --- |
| List&lt;[OpenSdkSlotLayerDTO](../07-native/dto.md#model-dto-opensdkslotlayerdto)&gt; | 堆叠载具信息集合 |
