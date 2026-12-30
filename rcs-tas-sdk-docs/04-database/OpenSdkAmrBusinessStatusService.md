---
title: "OpenSdkAmrBusinessStatusService(AMR业务状态表)"
section: "数据库查询"
type: category
source: "https://192.168.6.21/web/rcs/docs/sdk/#opensdkamrbusinessstatusservice-amr业务状态表"
items: ["findByParam", "get"]
tags: ["Amr", "Business", "Status", "Service", "AMR业务状态表"]
---

<a id="opensdkamrbusinessstatusservice-amr业务状态表"></a>
# OpenSdkAmrBusinessStatusService(AMR业务状态表)

> 分区: 数据库查询 · 条目: 2 · 原页锚点: `opensdkamrbusinessstatusservice-amr业务状态表`

## 目录

| 条目 | 说明 |
| --- | --- |
| [`findByParam`](#findbyparam-50) | 条件查询AMR业务状态。 |
| [`get`](#get-28) | 根据编号获取AMR业务状态。 |

<a id="findbyparam-50"></a>
## findByParam

条件查询AMR业务状态。

**sdk调用：** `openSdkAmrBusinessStatusService.findByParam(param)`

**输入字段**

| 字段名 | 字段类型 | 解释 |
| --- | --- | --- |
| `param` | [OpenSdkAmrBusinessStatusParam](../06-baseline/param.md#param-opensdkamrbusinessstatusparam) | 条件参数 |

**输出字段**

| 字段类型 | 解释 |
| --- | --- |
| List&lt;[OpenSdkAmrBusinessStatus](../06-baseline/domain-models.md#domain-opensdkamrbusinessstatus)&gt; | AMR业务状态集合 |

<a id="get-28"></a>
## get

根据编号获取AMR业务状态。

**sdk调用：** `openSdkAmrBusinessStatusService.get(amrCode)`

**输入字段**

| 字段名 | 字段类型 | 解释 |
| --- | --- | --- |
| `amrCode` | 字符串 | AMR编号 |

**输出字段**

| 字段类型 | 解释 |
| --- | --- |
| [OpenSdkAmrBusinessStatus](../06-baseline/domain-models.md#domain-opensdkamrbusinessstatus) | AMR业务状态 |
