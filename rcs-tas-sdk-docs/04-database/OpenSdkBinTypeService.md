---
title: "OpenSdkBinTypeService(仓位类型表)"
section: "数据库查询"
type: category
source: "https://192.168.6.21/web/rcs/docs/sdk/#opensdkbintypeservice-仓位类型表"
items: ["findByParam", "get"]
tags: ["Bin", "Type", "Service", "仓位类型表"]
---

<a id="opensdkbintypeservice-仓位类型表"></a>
# OpenSdkBinTypeService(仓位类型表)

> 分区: 数据库查询 · 条目: 2 · 原页锚点: `opensdkbintypeservice-仓位类型表`

## 目录

| 条目 | 说明 |
| --- | --- |
| [`findByParam`](#findbyparam-27) | 条件查询仓位类型。 |
| [`get`](#get-8) | 根据编号获取仓位类型。 |

<a id="findbyparam-27"></a>
## findByParam

条件查询仓位类型。

**sdk调用：** `openSdkBinTypeService.findByParam(param)`

**输入字段**

| 字段名 | 字段类型 | 解释 |
| --- | --- | --- |
| `param` | [OpenSdkBinTypeParam](../06-baseline/param.md#param-opensdkbintypeparam) | 条件参数 |

**输出字段**

| 字段类型 | 解释 |
| --- | --- |
| List&lt;[OpenSdkBinType](../06-baseline/domain-models.md#domain-opensdkbintype)&gt; | 仓位类型集合 |

<a id="get-8"></a>
## get

根据编号获取仓位类型。

**sdk调用：** `openSdkBinTypeService.get(binTypeCode)`

**输入字段**

| 字段名 | 字段类型 | 解释 |
| --- | --- | --- |
| `binTypeCode` | 字符串 | 仓位类型编号 |

**输出字段**

| 字段类型 | 解释 |
| --- | --- |
| [OpenSdkBinType](../06-baseline/domain-models.md#domain-opensdkbintype) | 仓位类型对象 |
