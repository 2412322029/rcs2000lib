---
title: "OpenSdkBeeperService(呼叫器信息表)"
section: "数据库查询"
type: category
source: "https://192.168.6.21/web/rcs/docs/sdk/#opensdkbeeperservice-呼叫器信息表"
items: ["findByParam", "get"]
tags: ["Beeper", "Service", "呼叫器信息表"]
---

<a id="opensdkbeeperservice-呼叫器信息表"></a>
# OpenSdkBeeperService(呼叫器信息表)

> 分区: 数据库查询 · 条目: 2 · 原页锚点: `opensdkbeeperservice-呼叫器信息表`

## 目录

| 条目 | 说明 |
| --- | --- |
| [`findByParam`](#findbyparam-24) | 条件查询蜂鸣器。 |
| [`get`](#get-6) | 根据编号获取蜂鸣器。 |

<a id="findbyparam-24"></a>
## findByParam

条件查询蜂鸣器。

**sdk调用：** `openSdkBeeperService.findByParam(param)`

**输入字段**

| 字段名 | 字段类型 | 解释 |
| --- | --- | --- |
| `param` | [OpenSdkBeeperParam](../06-baseline/param.md#param-opensdkbeeperparam) | 条件参数 |

**输出字段**

| 字段类型 | 解释 |
| --- | --- |
| List&lt;[OpenSdkBeeper](../06-baseline/domain-models.md#domain-opensdkbeeper)&gt; | 蜂鸣器集合 |

<a id="get-6"></a>
## get

根据编号获取蜂鸣器。

**sdk调用：** `openSdkBeeperService.get(beeperCode)`

**输入字段**

| 字段名 | 字段类型 | 解释 |
| --- | --- | --- |
| `beeperCode` | 字符串 | 蜂鸣器编号 |

**输出字段**

| 字段类型 | 解释 |
| --- | --- |
| [OpenSdkBeeper](../06-baseline/domain-models.md#domain-opensdkbeeper) | 蜂鸣器对象 |
