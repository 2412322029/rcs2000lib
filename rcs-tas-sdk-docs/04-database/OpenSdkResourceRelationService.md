---
title: "OpenSdkResourceRelationService(资源关联关系表)"
section: "数据库查询"
type: category
source: "https://192.168.6.21/web/rcs/docs/sdk/#opensdkresourcerelationservice-资源关联关系表"
items: ["findByParam"]
tags: ["Resource", "Relation", "Service", "资源关联关系表"]
---

<a id="opensdkresourcerelationservice-资源关联关系表"></a>
# OpenSdkResourceRelationService(资源关联关系表)

> 分区: 数据库查询 · 条目: 1 · 原页锚点: `opensdkresourcerelationservice-资源关联关系表`

## 目录

| 条目 | 说明 |
| --- | --- |
| [`findByParam`](#findbyparam-43) | 条件查询资源关联。 |

<a id="findbyparam-43"></a>
## findByParam

条件查询资源关联。

**sdk调用：** `openSdkResourceRelationService.findByParam(param)`

**输入字段**

| 字段名 | 字段类型 | 解释 |
| --- | --- | --- |
| `param` | [OpenSdkResourceRelationParam](../06-baseline/param.md#param-opensdkresourcerelationparam) | 条件参数 |

**输出字段**

| 字段类型 | 解释 |
| --- | --- |
| List&lt;[OpenSdkResourceRelation](../06-baseline/domain-models.md#domain-opensdkresourcerelation)&gt; | 资源关联集合 |
