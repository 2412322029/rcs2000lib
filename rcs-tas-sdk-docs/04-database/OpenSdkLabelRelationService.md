---
title: "OpenSdkLabelRelationService(标签关系表)"
section: "数据库查询"
type: category
source: "https://192.168.6.21/web/rcs/docs/sdk/#opensdklabelrelationservice-标签关系表"
items: ["findByParam", "get"]
tags: ["Label", "Relation", "Service", "标签关系表"]
---

<a id="opensdklabelrelationservice-标签关系表"></a>
# OpenSdkLabelRelationService(标签关系表)

> 分区: 数据库查询 · 条目: 2 · 原页锚点: `opensdklabelrelationservice-标签关系表`

## 目录

| 条目 | 说明 |
| --- | --- |
| [`findByParam`](#findbyparam-37) | 条件查询标签关联。 |
| [`get`](#get-18) | 根据编号获取标签关联。 |

<a id="findbyparam-37"></a>
## findByParam

条件查询标签关联。

**sdk调用：** `openSdkLabelRelationService.findByParam(param)`

**输入字段**

| 字段名 | 字段类型 | 解释 |
| --- | --- | --- |
| `param` | [OpenSdkLabelRelationParam](../06-baseline/param.md#param-opensdklabelrelationparam) | 条件参数 |

**输出字段**

| 字段类型 | 解释 |
| --- | --- |
| List&lt;[OpenSdkLabelRelation](../06-baseline/domain-models.md#domain-opensdklabelrelation)&gt; | 标签关联集合 |

<a id="get-18"></a>
## get

根据编号获取标签关联。

**sdk调用：** `openSdkLabelRelationService.get(labelRelationCode)`

**输入字段**

| 字段名 | 字段类型 | 解释 |
| --- | --- | --- |
| `labelRelationCode` | 字符串 | 标签关联编号 |

**输出字段**

| 字段类型 | 解释 |
| --- | --- |
| [OpenSdkLabelRelation](../06-baseline/domain-models.md#domain-opensdklabelrelation) | 标签关联对象 |
