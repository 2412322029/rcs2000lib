---
title: "OpenSdkFieldExtValueService(扩展字段数据表)"
section: "数据库查询"
type: category
source: "https://192.168.6.21/web/rcs/docs/sdk/#opensdkfieldextvalueservice-扩展字段数据表"
items: ["findByParam", "get", "findFieldExtValue"]
tags: ["Field", "Ext", "Value", "Service", "扩展字段数据表"]
---

<a id="opensdkfieldextvalueservice-扩展字段数据表"></a>
# OpenSdkFieldExtValueService(扩展字段数据表)

> 分区: 数据库查询 · 条目: 3 · 原页锚点: `opensdkfieldextvalueservice-扩展字段数据表`

## 目录

| 条目 | 说明 |
| --- | --- |
| [`findByParam`](#findbyparam-36) | 条件查询扩展字段值。 |
| [`get`](#get-17) | 根据ID获取扩展字段值。 |
| [`findFieldExtValue`](#findfieldextvalue) | 根据keyId、字段名、表名查询。 |

<a id="findbyparam-36"></a>
## findByParam

条件查询扩展字段值。

**sdk调用：** `openSdkFieldExtValueService.findByParam(param)`

**输入字段**

| 字段名 | 字段类型 | 解释 |
| --- | --- | --- |
| `param` | [OpenSdkFieldExtValueParam](../06-baseline/param.md#param-opensdkfieldextvalueparam) | 条件参数 |

**输出字段**

| 字段类型 | 解释 |
| --- | --- |
| List&lt;[OpenSdkFieldExtValue](../06-baseline/domain-models.md#domain-opensdkfieldextvalue)&gt; | 扩展字段值集合 |

<a id="get-17"></a>
## get

根据ID获取扩展字段值。

**sdk调用：** `openSdkFieldExtValueService.get(id)`

**输入字段**

| 字段名 | 字段类型 | 解释 |
| --- | --- | --- |
| `id` | Integer | ID |

**输出字段**

| 字段类型 | 解释 |
| --- | --- |
| [OpenSdkFieldExtValue](../06-baseline/domain-models.md#domain-opensdkfieldextvalue) | 扩展字段值 |

<a id="findfieldextvalue"></a>
## findFieldExtValue

根据keyId、字段名、表名查询。

**sdk调用：** `openSdkFieldExtValueService.findFieldExtValue(keyId, extFieldName, tableName)`

**输入字段**

| 字段名 | 字段类型 | 解释 |
| --- | --- | --- |
| `keyId` | 字符串 | keyId |
| `extFieldName` | 字符串 | 扩展字段名 |
| `tableName` | 字符串 | 表名 |

**输出字段**

| 字段类型 | 解释 |
| --- | --- |
| [OpenSdkFieldExtValue](../06-baseline/domain-models.md#domain-opensdkfieldextvalue) | 扩展字段值 |
