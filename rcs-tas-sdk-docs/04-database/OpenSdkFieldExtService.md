---
title: "OpenSdkFieldExtService(扩展字段对象表)"
section: "数据库查询"
type: category
source: "https://192.168.6.21/web/rcs/docs/sdk/#opensdkfieldextservice-扩展字段对象表"
items: ["findByParam", "get"]
tags: ["Field", "Ext", "Service", "扩展字段对象表"]
---

<a id="opensdkfieldextservice-扩展字段对象表"></a>
# OpenSdkFieldExtService(扩展字段对象表)

> 分区: 数据库查询 · 条目: 2 · 原页锚点: `opensdkfieldextservice-扩展字段对象表`

## 目录

| 条目 | 说明 |
| --- | --- |
| [`findByParam`](#findbyparam-35) | 条件查询扩展字段。 |
| [`get`](#get-16) | 根据编号获取扩展字段。 |

<a id="findbyparam-35"></a>
## findByParam

条件查询扩展字段。

**sdk调用：** `openSdkFieldExtService.findByParam(param)`

**输入字段**

| 字段名 | 字段类型 | 解释 |
| --- | --- | --- |
| `param` | [OpenSdkFieldExtParam](../06-baseline/param.md#param-opensdkfieldextparam) | 条件参数 |

**输出字段**

| 字段类型 | 解释 |
| --- | --- |
| List&lt;[OpenSdkFieldExt](../06-baseline/domain-models.md#domain-opensdkfieldext)&gt; | 扩展字段集合 |

<a id="get-16"></a>
## get

根据编号获取扩展字段。

**sdk调用：** `openSdkFieldExtService.get(fieldCode)`

**输入字段**

| 字段名 | 字段类型 | 解释 |
| --- | --- | --- |
| `fieldCode` | 字符串 | 字段编号 |

**输出字段**

| 字段类型 | 解释 |
| --- | --- |
| [OpenSdkFieldExt](../06-baseline/domain-models.md#domain-opensdkfieldext) | 扩展字段对象 |
