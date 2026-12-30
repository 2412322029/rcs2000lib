---
title: "OpenSdkTaskChainService(任务链表)"
section: "数据库查询"
type: category
source: "https://192.168.6.21/web/rcs/docs/sdk/#opensdktaskchainservice-任务链表"
items: ["findByParam", "get"]
tags: ["Task", "Chain", "Service", "任务链表"]
---

<a id="opensdktaskchainservice-任务链表"></a>
# OpenSdkTaskChainService(任务链表)

> 分区: 数据库查询 · 条目: 2 · 原页锚点: `opensdktaskchainservice-任务链表`

## 目录

| 条目 | 说明 |
| --- | --- |
| [`findByParam`](#findbyparam-65) | 条件查询任务链。 |
| [`get`](#get-43) | 根据编号获取任务链。 |

<a id="findbyparam-65"></a>
## findByParam

条件查询任务链。

**sdk调用：** `openSdkTaskChainService.findByParam(param)`

**输入字段**

| 字段名 | 字段类型 | 解释 |
| --- | --- | --- |
| `param` | [OpenSdkTaskChainParam](../06-baseline/param.md#param-opensdktaskchainparam) | 条件参数 |

**输出字段**

| 字段类型 | 解释 |
| --- | --- |
| List&lt;[OpenSdkTaskChain](../06-baseline/domain-models.md#domain-opensdktaskchain)&gt; | 任务链集合 |

<a id="get-43"></a>
## get

根据编号获取任务链。

**sdk调用：** `openSdkTaskChainService.get(taskChainCode)`

**输入字段**

| 字段名 | 字段类型 | 解释 |
| --- | --- | --- |
| `taskChainCode` | 字符串 | 任务链编号 |

**输出字段**

| 字段类型 | 解释 |
| --- | --- |
| [OpenSdkTaskChain](../06-baseline/domain-models.md#domain-opensdktaskchain) | 任务链对象 |
