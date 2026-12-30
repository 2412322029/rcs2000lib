---
title: "OpenSdkBinRelationService(仓位关联关系表)"
section: "数据库查询"
type: category
source: "https://192.168.6.21/web/rcs/docs/sdk/#opensdkbinrelationservice-仓位关联关系表"
items: ["findByParam"]
tags: ["Bin", "Relation", "Service", "仓位关联关系表"]
---

<a id="opensdkbinrelationservice-仓位关联关系表"></a>
# OpenSdkBinRelationService(仓位关联关系表)

> 分区: 数据库查询 · 条目: 1 · 原页锚点: `opensdkbinrelationservice-仓位关联关系表`

## 目录

| 条目 | 说明 |
| --- | --- |
| [`findByParam`](#findbyparam-25) | 条件查询仓位关联。 |

<a id="findbyparam-25"></a>
## findByParam

条件查询仓位关联。

**sdk调用：** `openSdkBinRelationService.findByParam(binRelationParam)`

**输入字段**

| 字段名 | 字段类型 | 解释 |
| --- | --- | --- |
| `binRelationParam` | [OpenSdkBinRelationParam](../06-baseline/param.md#param-opensdkbinrelationparam) | 条件参数 |

**输出字段**

| 字段类型 | 解释 |
| --- | --- |
| List&lt;[OpenSdkBinRelation](../06-baseline/domain-models.md#domain-opensdkbinrelation)&gt; | 仓位关联集合 |
