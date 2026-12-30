---
title: "OpenSdkAmrTypeService(AMR类型表)"
section: "数据库查询"
type: category
source: "https://192.168.6.21/web/rcs/docs/sdk/#opensdkamrtypeservice-amr类型表"
items: ["findByParam", "get"]
tags: ["Amr", "Type", "Service", "AMR类型表"]
---

<a id="opensdkamrtypeservice-amr类型表"></a>
# OpenSdkAmrTypeService(AMR类型表)

> 分区: 数据库查询 · 条目: 2 · 原页锚点: `opensdkamrtypeservice-amr类型表`

## 目录

| 条目 | 说明 |
| --- | --- |
| [`findByParam`](#findbyparam-21) | 条件查询车型。 |
| [`get`](#get-3) | 根据编号获取车型。 |

<a id="findbyparam-21"></a>
## findByParam

条件查询车型。

**sdk调用：** `openSdkAmrTypeService.findByParam(param)`

**输入字段**

| 字段名 | 字段类型 | 解释 |
| --- | --- | --- |
| `param` | [OpenSdkAmrTypeParam](../06-baseline/param.md#param-opensdkamrtypeparam) | 条件参数 |

**输出字段**

| 字段类型 | 解释 |
| --- | --- |
| List&lt;[OpenSdkAmrType](../06-baseline/domain-models.md#domain-opensdkamrtype)&gt; | 车型集合 |

<a id="get-3"></a>
## get

根据编号获取车型。

**sdk调用：** `openSdkAmrTypeService.get(amrTypeCode)`

**输入字段**

| 字段名 | 字段类型 | 解释 |
| --- | --- | --- |
| `amrTypeCode` | 字符串 | 车型编号 |

**输出字段**

| 字段类型 | 解释 |
| --- | --- |
| [OpenSdkAmrType](../06-baseline/domain-models.md#domain-opensdkamrtype) | 车型对象 |
