---
title: "OpenSdkBeeperItemService(呼叫器按钮配置表)"
section: "数据库查询"
type: category
source: "https://192.168.6.21/web/rcs/docs/sdk/#opensdkbeeperitemservice-呼叫器按钮配置表"
items: ["findByParam", "get"]
tags: ["Beeper", "Item", "Service", "呼叫器按钮配置表"]
---

<a id="opensdkbeeperitemservice-呼叫器按钮配置表"></a>
# OpenSdkBeeperItemService(呼叫器按钮配置表)

> 分区: 数据库查询 · 条目: 2 · 原页锚点: `opensdkbeeperitemservice-呼叫器按钮配置表`

## 目录

| 条目 | 说明 |
| --- | --- |
| [`findByParam`](#findbyparam-23) | 条件查询蜂鸣器项。 |
| [`get`](#get-5) | 根据编号获取蜂鸣器项。 |

<a id="findbyparam-23"></a>
## findByParam

条件查询蜂鸣器项。

**sdk调用：** `openSdkBeeperItemService.findByParam(param)`

**输入字段**

| 字段名 | 字段类型 | 解释 |
| --- | --- | --- |
| `param` | [OpenSdkBeeperItemParam](../06-baseline/param.md#param-opensdkbeeperitemparam) | 条件参数 |

**输出字段**

| 字段类型 | 解释 |
| --- | --- |
| List&lt;[OpenSdkBeeperItem](../06-baseline/domain-models.md#domain-opensdkbeeperitem)&gt; | 蜂鸣器项集合 |

<a id="get-5"></a>
## get

根据编号获取蜂鸣器项。

**sdk调用：** `openSdkBeeperItemService.get(beeperCode)`

**输入字段**

| 字段名 | 字段类型 | 解释 |
| --- | --- | --- |
| `beeperCode` | 字符串 | 蜂鸣器编号 |

**输出字段**

| 字段类型 | 解释 |
| --- | --- |
| [OpenSdkBeeperItem](../06-baseline/domain-models.md#domain-opensdkbeeperitem) | 蜂鸣器项对象 |
