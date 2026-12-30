---
title: "OpenSdkSubTaskService(子任务表)"
section: "数据库查询"
type: category
source: "https://192.168.6.21/web/rcs/docs/sdk/#opensdksubtaskservice-子任务表"
items: ["findByParam", "get"]
tags: ["Sub", "Task", "Service", "子任务表"]
---

<a id="opensdksubtaskservice-子任务表"></a>
# OpenSdkSubTaskService(子任务表)

> 分区: 数据库查询 · 条目: 2 · 原页锚点: `opensdksubtaskservice-子任务表`

## 目录

| 条目 | 说明 |
| --- | --- |
| [`findByParam`](#findbyparam-64) | 条件查询子任务。 |
| [`get`](#get-42) | 根据编号获取子任务。 |

<a id="findbyparam-64"></a>
## findByParam

条件查询子任务。

**sdk调用：** `openSdkSubTaskService.findByParam(param)`

**输入字段**

| 字段名 | 字段类型 | 解释 |
| --- | --- | --- |
| `param` | [OpenSdkSubTaskParam](../06-baseline/param.md#param-opensdksubtaskparam) | 条件参数 |

**输出字段**

| 字段类型 | 解释 |
| --- | --- |
| List&lt;[OpenSdkSubTask](../06-baseline/domain-models.md#domain-opensdksubtask)&gt; | 子任务集合 |

<a id="get-42"></a>
## get

根据编号获取子任务。

**sdk调用：** `openSdkSubTaskService.get(subTaskCode)`

**输入字段**

| 字段名 | 字段类型 | 解释 |
| --- | --- | --- |
| `subTaskCode` | 字符串 | 子任务编号 |

**输出字段**

| 字段类型 | 解释 |
| --- | --- |
| [OpenSdkSubTask](../06-baseline/domain-models.md#domain-opensdksubtask) | 子任务对象 |
