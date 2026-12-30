---
title: "OpenSdkRackService(存储架表)"
section: "数据库查询"
type: category
source: "https://192.168.6.21/web/rcs/docs/sdk/#opensdkrackservice-存储架表"
items: ["findByParam", "get"]
tags: ["Rack", "Service", "存储架表"]
---

<a id="opensdkrackservice-存储架表"></a>
# OpenSdkRackService(存储架表)

> 分区: 数据库查询 · 条目: 2 · 原页锚点: `opensdkrackservice-存储架表`

## 目录

| 条目 | 说明 |
| --- | --- |
| [`findByParam`](#findbyparam-42) | 条件查询存储架。 |
| [`get`](#get-22) | 根据编号获取存储架。 |

<a id="findbyparam-42"></a>
## findByParam

条件查询存储架。

**sdk调用：** `openSdkRackService.findByParam(param)`

**输入字段**

| 字段名 | 字段类型 | 解释 |
| --- | --- | --- |
| `param` | [OpenSdkRackParam](../06-baseline/param.md#param-opensdkrackparam) | 条件参数 |

**输出字段**

| 字段类型 | 解释 |
| --- | --- |
| List&lt;[OpenSdkRack](../06-baseline/domain-models.md#domain-opensdkrack)&gt; | 存储架集合 |

<a id="get-22"></a>
## get

根据编号获取存储架。

**sdk调用：** `openSdkRackService.get(rackCode)`

**输入字段**

| 字段名 | 字段类型 | 解释 |
| --- | --- | --- |
| `rackCode` | 字符串 | 存储架编号 |

**输出字段**

| 字段类型 | 解释 |
| --- | --- |
| [OpenSdkRack](../06-baseline/domain-models.md#domain-opensdkrack) | 存储架对象 |
