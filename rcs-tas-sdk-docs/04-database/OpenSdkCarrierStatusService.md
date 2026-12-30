---
title: "OpenSdkCarrierStatusService(载具状态表)"
section: "数据库查询"
type: category
source: "https://192.168.6.21/web/rcs/docs/sdk/#opensdkcarrierstatusservice-载具状态表"
items: ["findByParam", "get", "findByMapCodes"]
tags: ["Carrier", "Status", "Service", "载具状态表"]
---

<a id="opensdkcarrierstatusservice-载具状态表"></a>
# OpenSdkCarrierStatusService(载具状态表)

> 分区: 数据库查询 · 条目: 3 · 原页锚点: `opensdkcarrierstatusservice-载具状态表`

## 目录

| 条目 | 说明 |
| --- | --- |
| [`findByParam`](#findbyparam-52) | 条件查询载具状态。 |
| [`get`](#get-30) | 根据编号获取载具状态。 |
| [`findByMapCodes`](#findbymapcodes) | 根据地图编号集合查询载具状态。 |

<a id="findbyparam-52"></a>
## findByParam

条件查询载具状态。

**sdk调用：** `openSdkCarrierStatusService.findByParam(param)`

**输入字段**

| 字段名 | 字段类型 | 解释 |
| --- | --- | --- |
| `param` | [OpenSdkCarrierStatusParam](../06-baseline/param.md#param-opensdkcarrierstatusparam) | 条件参数 |

**输出字段**

| 字段类型 | 解释 |
| --- | --- |
| List&lt;[OpenSdkCarrierStatus](../06-baseline/domain-models.md#domain-opensdkcarrierstatus)&gt; | 载具状态集合 |

<a id="get-30"></a>
## get

根据编号获取载具状态。

**sdk调用：** `openSdkCarrierStatusService.get(carrierCode)`

**输入字段**

| 字段名 | 字段类型 | 解释 |
| --- | --- | --- |
| `carrierCode` | 字符串 | 载具编号 |

**输出字段**

| 字段类型 | 解释 |
| --- | --- |
| [OpenSdkCarrierStatus](../06-baseline/domain-models.md#domain-opensdkcarrierstatus) | 载具状态 |

<a id="findbymapcodes"></a>
## findByMapCodes

根据地图编号集合查询载具状态。

**sdk调用：** `openSdkCarrierStatusService.findByMapCodes(mapCodes)`

**输入字段**

| 字段名 | 字段类型 | 解释 |
| --- | --- | --- |
| `mapCodes` | `Collection<String>` | 地图编号集合 |

**输出字段**

| 字段类型 | 解释 |
| --- | --- |
| List&lt;[OpenSdkCarrierStatus](../06-baseline/domain-models.md#domain-opensdkcarrierstatus)&gt; | 载具状态集合 |
