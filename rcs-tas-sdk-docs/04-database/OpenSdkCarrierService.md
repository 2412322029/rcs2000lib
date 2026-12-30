---
title: "OpenSdkCarrierService(载具表)"
section: "数据库查询"
type: category
source: "https://192.168.6.21/web/rcs/docs/sdk/#opensdkcarrierservice-载具表"
items: ["findByParam", "get"]
tags: ["Carrier", "Service", "载具表"]
---

<a id="opensdkcarrierservice-载具表"></a>
# OpenSdkCarrierService(载具表)

> 分区: 数据库查询 · 条目: 2 · 原页锚点: `opensdkcarrierservice-载具表`

## 目录

| 条目 | 说明 |
| --- | --- |
| [`findByParam`](#findbyparam-28) | 条件查询载具。 |
| [`get`](#get-9) | 根据编号获取载具。 |

<a id="findbyparam-28"></a>
## findByParam

条件查询载具。

**sdk调用：** `openSdkCarrierService.findByParam(param)`

**输入字段**

| 字段名 | 字段类型 | 解释 |
| --- | --- | --- |
| `param` | [OpenSdkCarrierParam](../06-baseline/param.md#param-opensdkcarrierparam) | 条件参数 |

**输出字段**

| 字段类型 | 解释 |
| --- | --- |
| List&lt;[OpenSdkCarrier](../06-baseline/domain-models.md#domain-opensdkcarrier)&gt; | 载具集合 |

<a id="get-9"></a>
## get

根据编号获取载具。

**sdk调用：** `openSdkCarrierService.get(carrierCode)`

**输入字段**

| 字段名 | 字段类型 | 解释 |
| --- | --- | --- |
| `carrierCode` | 字符串 | 载具编号 |

**输出字段**

| 字段类型 | 解释 |
| --- | --- |
| [OpenSdkCarrier](../06-baseline/domain-models.md#domain-opensdkcarrier) | 载具对象 |
