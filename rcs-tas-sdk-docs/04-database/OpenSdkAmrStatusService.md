---
title: "OpenSdkAmrStatusService(AMR状态表)"
section: "数据库查询"
type: category
source: "https://192.168.6.21/web/rcs/docs/sdk/#opensdkamrstatusservice-amr状态表"
items: ["findByParam", "get"]
tags: ["Amr", "Status", "Service", "AMR状态表"]
---

<a id="opensdkamrstatusservice-amr状态表"></a>
# OpenSdkAmrStatusService(AMR状态表)

> 分区: 数据库查询 · 条目: 2 · 原页锚点: `opensdkamrstatusservice-amr状态表`

## 目录

| 条目 | 说明 |
| --- | --- |
| [`findByParam`](#findbyparam-20) | 条件查询AMR状态。 |
| [`get`](#get-2) | 根据ID获取AMR状态。 |

<a id="findbyparam-20"></a>
## findByParam

条件查询AMR状态。

**sdk调用：** `openSdkAmrStatusService.findByParam(param)`

**输入字段**

| 字段名 | 字段类型 | 解释 |
| --- | --- | --- |
| `param` | [OpenSdkAmrStatusParam](../06-baseline/param.md#param-opensdkamrstatusparam) | 条件参数 |

**输出字段**

| 字段类型 | 解释 |
| --- | --- |
| List&lt;[OpenSdkAmrStatus](../06-baseline/domain-models.md#domain-opensdkamrstatus)&gt; | AMR状态集合 |

<a id="get-2"></a>
## get

根据ID获取AMR状态。

**sdk调用：** `openSdkAmrStatusService.get(id)`

**输入字段**

| 字段名 | 字段类型 | 解释 |
| --- | --- | --- |
| `id` | Integer | AMR状态ID |

**输出字段**

| 字段类型 | 解释 |
| --- | --- |
| [OpenSdkAmrStatus](../06-baseline/domain-models.md#domain-opensdkamrstatus) | AMR状态 |
