---
title: "OpenSdkStackLineStatusService(巷道行状态表)"
section: "数据库查询"
type: category
source: "https://192.168.6.21/web/rcs/docs/sdk/#opensdkstacklinestatusservice-巷道行状态表"
items: ["findByParam", "get"]
tags: ["Stack", "Line", "Status", "Service", "巷道行状态表"]
---

<a id="opensdkstacklinestatusservice-巷道行状态表"></a>
# OpenSdkStackLineStatusService(巷道行状态表)

> 分区: 数据库查询 · 条目: 2 · 原页锚点: `opensdkstacklinestatusservice-巷道行状态表`

## 目录

| 条目 | 说明 |
| --- | --- |
| [`findByParam`](#findbyparam-62) | 条件查询巷道行状态。 |
| [`get`](#get-40) | 根据站点编号获取巷道行状态。 |

<a id="findbyparam-62"></a>
## findByParam

条件查询巷道行状态。

**sdk调用：** `openSdkStackLineStatusService.findByParam(param)`

**输入字段**

| 字段名 | 字段类型 | 解释 |
| --- | --- | --- |
| `param` | [OpenSdkStackLineStatusParam](../06-baseline/param.md#param-opensdkstacklinestatusparam) | 条件参数 |

**输出字段**

| 字段类型 | 解释 |
| --- | --- |
| List&lt;[OpenSdkStackLineStatus](../06-baseline/domain-models.md#domain-opensdkstacklinestatus)&gt; | 巷道行状态集合 |

<a id="get-40"></a>
## get

根据站点编号获取巷道行状态。

**sdk调用：** `openSdkStackLineStatusService.get(siteCode)`

**输入字段**

| 字段名 | 字段类型 | 解释 |
| --- | --- | --- |
| `siteCode` | 字符串 | 站点编号 |

**输出字段**

| 字段类型 | 解释 |
| --- | --- |
| [OpenSdkStackLineStatus](../06-baseline/domain-models.md#domain-opensdkstacklinestatus) | 巷道行状态 |
