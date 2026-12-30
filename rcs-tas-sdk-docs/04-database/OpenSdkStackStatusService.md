---
title: "OpenSdkStackStatusService(巷道状态表)"
section: "数据库查询"
type: category
source: "https://192.168.6.21/web/rcs/docs/sdk/#opensdkstackstatusservice-巷道状态表"
items: ["findByParam", "get"]
tags: ["Stack", "Status", "Service", "巷道状态表"]
---

<a id="opensdkstackstatusservice-巷道状态表"></a>
# OpenSdkStackStatusService(巷道状态表)

> 分区: 数据库查询 · 条目: 2 · 原页锚点: `opensdkstackstatusservice-巷道状态表`

## 目录

| 条目 | 说明 |
| --- | --- |
| [`findByParam`](#findbyparam-63) | 条件查询巷道状态。 |
| [`get`](#get-41) | 根据编号获取巷道状态。 |

<a id="findbyparam-63"></a>
## findByParam

条件查询巷道状态。

**sdk调用：** `openSdkStackStatusService.findByParam(param)`

**输入字段**

| 字段名 | 字段类型 | 解释 |
| --- | --- | --- |
| `param` | [OpenSdkStackStatusParam](../06-baseline/param.md#param-opensdkstackstatusparam) | 条件参数 |

**输出字段**

| 字段类型 | 解释 |
| --- | --- |
| List&lt;[OpenSdkStackStatus](../06-baseline/domain-models.md#domain-opensdkstackstatus)&gt; | 巷道状态集合 |

<a id="get-41"></a>
## get

根据编号获取巷道状态。

**sdk调用：** `openSdkStackStatusService.get(stackCode)`

**输入字段**

| 字段名 | 字段类型 | 解释 |
| --- | --- | --- |
| `stackCode` | 字符串 | 巷道编号 |

**输出字段**

| 字段类型 | 解释 |
| --- | --- |
| [OpenSdkStackStatus](../06-baseline/domain-models.md#domain-opensdkstackstatus) | 巷道状态 |
