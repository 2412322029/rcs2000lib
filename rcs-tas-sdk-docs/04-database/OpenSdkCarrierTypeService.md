---
title: "OpenSdkCarrierTypeService(载具类型表)"
section: "数据库查询"
type: category
source: "https://192.168.6.21/web/rcs/docs/sdk/#opensdkcarriertypeservice-载具类型表"
items: ["findByParam", "get", "findAll"]
tags: ["Carrier", "Type", "Service", "载具类型表"]
---

<a id="opensdkcarriertypeservice-载具类型表"></a>
# OpenSdkCarrierTypeService(载具类型表)

> 分区: 数据库查询 · 条目: 3 · 原页锚点: `opensdkcarriertypeservice-载具类型表`

## 目录

| 条目 | 说明 |
| --- | --- |
| [`findByParam`](#findbyparam-30) | 条件查询载具类型。 |
| [`get`](#get-11) | 根据编号获取载具类型。 |
| [`findAll`](#findall-1) | 查询所有载具类型。 |

<a id="findbyparam-30"></a>
## findByParam

条件查询载具类型。

**sdk调用：** `openSdkCarrierTypeService.findByParam(param)`

**输入字段**

| 字段名 | 字段类型 | 解释 |
| --- | --- | --- |
| `param` | [OpenSdkCarrierTypeParam](../06-baseline/param.md#param-opensdkcarriertypeparam) | 条件参数 |

**输出字段**

| 字段类型 | 解释 |
| --- | --- |
| List&lt;[OpenSdkCarrierType](../06-baseline/domain-models.md#domain-opensdkcarriertype)&gt; | 载具类型集合 |

<a id="get-11"></a>
## get

根据编号获取载具类型。

**sdk调用：** `openSdkCarrierTypeService.get(carrierTypeCode)`

**输入字段**

| 字段名 | 字段类型 | 解释 |
| --- | --- | --- |
| `carrierTypeCode` | 字符串 | 载具类型编号 |

**输出字段**

| 字段类型 | 解释 |
| --- | --- |
| [OpenSdkCarrierType](../06-baseline/domain-models.md#domain-opensdkcarriertype) | 载具类型对象 |

<a id="findall-1"></a>
## findAll

查询所有载具类型。

**sdk调用：** `openSdkCarrierTypeService.findAll()` 无入参

**输出字段**

| 字段类型 | 解释 |
| --- | --- |
| List&lt;[OpenSdkCarrierType](../06-baseline/domain-models.md#domain-opensdkcarriertype)&gt; | 载具类型集合 |
