---
title: "OpenSdkSlotLayerService(存储单元层次表)"
section: "数据库查询"
type: category
source: "https://192.168.6.21/web/rcs/docs/sdk/#opensdkslotlayerservice-存储单元层次表"
items: ["findByParam", "get"]
tags: ["Slot", "Layer", "Service", "存储单元层次表"]
---

<a id="opensdkslotlayerservice-存储单元层次表"></a>
# OpenSdkSlotLayerService(存储单元层次表)

> 分区: 数据库查询 · 条目: 2 · 原页锚点: `opensdkslotlayerservice-存储单元层次表`

## 目录

| 条目 | 说明 |
| --- | --- |
| [`findByParam`](#findbyparam-61) | 条件查询堆叠层。 |
| [`get`](#get-39) | 根据编号获取堆叠层。 |

<a id="findbyparam-61"></a>
## findByParam

条件查询堆叠层。

**sdk调用：** `openSdkSlotLayerService.findByParam(param)`

**输入字段**

| 字段名 | 字段类型 | 解释 |
| --- | --- | --- |
| `param` | [OpenSdkSlotLayerParam](../06-baseline/param.md#param-opensdkslotlayerparam) | 条件参数 |

**输出字段**

| 字段类型 | 解释 |
| --- | --- |
| List&lt;[OpenSdkSlotLayer](../06-baseline/domain-models.md#domain-opensdkslotlayer)&gt; | 堆叠层集合 |

<a id="get-39"></a>
## get

根据编号获取堆叠层。

**sdk调用：** `openSdkSlotLayerService.get(slotLayerCode)`

**输入字段**

| 字段名 | 字段类型 | 解释 |
| --- | --- | --- |
| `slotLayerCode` | 字符串 | 堆叠层编号 |

**输出字段**

| 字段类型 | 解释 |
| --- | --- |
| [OpenSdkSlotLayer](../06-baseline/domain-models.md#domain-opensdkslotlayer) | 堆叠层对象 |
