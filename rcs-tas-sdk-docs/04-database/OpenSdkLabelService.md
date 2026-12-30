---
title: "OpenSdkLabelService(标签表)"
section: "数据库查询"
type: category
source: "https://192.168.6.21/web/rcs/docs/sdk/#opensdklabelservice-标签表"
items: ["findByParam", "get"]
tags: ["Label", "Service", "标签表"]
---

<a id="opensdklabelservice-标签表"></a>
# OpenSdkLabelService(标签表)

> 分区: 数据库查询 · 条目: 2 · 原页锚点: `opensdklabelservice-标签表`

## 目录

| 条目 | 说明 |
| --- | --- |
| [`findByParam`](#findbyparam-38) | 条件查询标签。 |
| [`get`](#get-19) | 根据编号获取标签。 |

<a id="findbyparam-38"></a>
## findByParam

条件查询标签。

**sdk调用：** `openSdkLabelService.findByParam(param)`

**输入字段**

| 字段名 | 字段类型 | 解释 |
| --- | --- | --- |
| `param` | [OpenSdkLabelParam](../06-baseline/param.md#param-opensdklabelparam) | 条件参数 |

**输出字段**

| 字段类型 | 解释 |
| --- | --- |
| List&lt;[OpenSdkLabel](../06-baseline/domain-models.md#domain-opensdklabel)&gt; | 标签集合 |

<a id="get-19"></a>
## get

根据编号获取标签。

**sdk调用：** `openSdkLabelService.get(labelCode)`

**输入字段**

| 字段名 | 字段类型 | 解释 |
| --- | --- | --- |
| `labelCode` | 字符串 | 标签编号 |

**输出字段**

| 字段类型 | 解释 |
| --- | --- |
| [OpenSdkLabel](../06-baseline/domain-models.md#domain-opensdklabel) | 标签对象 |
