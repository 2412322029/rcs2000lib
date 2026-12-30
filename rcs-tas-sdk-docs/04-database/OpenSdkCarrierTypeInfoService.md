---
title: "OpenSdkCarrierTypeInfoService(载具类型参数表)"
section: "数据库查询"
type: category
source: "https://192.168.6.21/web/rcs/docs/sdk/#opensdkcarriertypeinfoservice-载具类型参数表"
items: ["findByParam", "get"]
tags: ["Carrier", "Type", "Info", "Service", "载具类型参数表"]
---

<a id="opensdkcarriertypeinfoservice-载具类型参数表"></a>
# OpenSdkCarrierTypeInfoService(载具类型参数表)

> 分区: 数据库查询 · 条目: 2 · 原页锚点: `opensdkcarriertypeinfoservice-载具类型参数表`

## 目录

| 条目 | 说明 |
| --- | --- |
| [`findByParam`](#findbyparam-29) | 条件查询载具类型信息。 |
| [`get`](#get-10) | 根据ID获取载具类型信息。 |

<a id="findbyparam-29"></a>
## findByParam

条件查询载具类型信息。

**sdk调用：** `openSdkCarrierTypeInfoService.findByParam(param)`

**输入字段**

| 字段名 | 字段类型 | 解释 |
| --- | --- | --- |
| `param` | [OpenSdkCarrierTypeInfoParam](../06-baseline/param.md#param-opensdkcarriertypeinfoparam) | 条件参数 |

**输出字段**

| 字段类型 | 解释 |
| --- | --- |
| List&lt;[OpenSdkCarrierTypeInfo](../06-baseline/domain-models.md#domain-opensdkcarriertypeinfo)&gt; | 载具类型信息集合 |

<a id="get-10"></a>
## get

根据ID获取载具类型信息。

**sdk调用：** `openSdkCarrierTypeInfoService.get(id)`

**输入字段**

| 字段名 | 字段类型 | 解释 |
| --- | --- | --- |
| `id` | 字符串 | ID |

**输出字段**

| 字段类型 | 解释 |
| --- | --- |
| [OpenSdkCarrierTypeInfo](../06-baseline/domain-models.md#domain-opensdkcarriertypeinfo) | 载具类型信息 |
