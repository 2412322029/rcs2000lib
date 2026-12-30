---
title: "OpenSdkStackService(巷道表)"
section: "数据库查询"
type: category
source: "https://192.168.6.21/web/rcs/docs/sdk/#opensdkstackservice-巷道表"
items: ["findByParam", "get"]
tags: ["Stack", "Service", "巷道表"]
---

<a id="opensdkstackservice-巷道表"></a>
# OpenSdkStackService(巷道表)

> 分区: 数据库查询 · 条目: 2 · 原页锚点: `opensdkstackservice-巷道表`

## 目录

| 条目 | 说明 |
| --- | --- |
| [`findByParam`](#findbyparam-49) | 条件查询巷道。 |
| [`get`](#get-27) | 根据编号获取巷道。 |

<a id="findbyparam-49"></a>
## findByParam

条件查询巷道。

**sdk调用：** `openSdkStackService.findByParam(param)`

**输入字段**

| 字段名 | 字段类型 | 解释 |
| --- | --- | --- |
| `param` | [OpenSdkStackParam](../06-baseline/param.md#param-opensdkstackparam) | 条件参数 |

**输出字段**

| 字段类型 | 解释 |
| --- | --- |
| List&lt;[OpenSdkStack](../06-baseline/domain-models.md#domain-opensdkstack)&gt; | 巷道集合 |

<a id="get-27"></a>
## get

根据编号获取巷道。

**sdk调用：** `openSdkStackService.get(stackCode)`

**输入字段**

| 字段名 | 字段类型 | 解释 |
| --- | --- | --- |
| `stackCode` | 字符串 | 巷道编号 |

**输出字段**

| 字段类型 | 解释 |
| --- | --- |
| [OpenSdkStack](../06-baseline/domain-models.md#domain-opensdkstack) | 巷道对象 |
