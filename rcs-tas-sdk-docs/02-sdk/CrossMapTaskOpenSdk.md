---
title: "CrossMapTaskOpenSdk(跨地图任务SDK)"
section: "SDK"
type: category
source: "https://192.168.6.21/web/rcs/docs/sdk/#crossmaptaskopensdk-跨地图任务sdk"
items: ["findByParam"]
tags: ["Cross", "Map", "Task", "Open", "Sdk", "跨地图任务SDK"]
---

<a id="crossmaptaskopensdk-跨地图任务sdk"></a>
# CrossMapTaskOpenSdk(跨地图任务SDK)

> 分区: SDK · 条目: 1 · 原页锚点: `crossmaptaskopensdk-跨地图任务sdk`

## 目录

| 条目 | 说明 |
| --- | --- |
| [`findByParam`](#findbyparam-9) | 条件查询跨地图任务。 |

<a id="findbyparam-9"></a>
## findByParam

条件查询跨地图任务。

**sdk调用：** `crossMapTaskOpenSdk.findByParam(param)`

**输入字段**

| 字段名 | 字段类型 | 解释 |
| --- | --- | --- |
| `param` | [OpenSdkCrossMapTaskModelParam](../07-native/param.md#model-param-opensdkcrossmaptaskmodelparam) | 条件参数 |

**输出字段**

| 字段类型 | 解释 |
| --- | --- |
| List&lt;[OpenSdkCrossMapTaskDTO](../07-native/dto.md#model-dto-opensdkcrossmaptaskdto)&gt; | 跨地图任务集合 |
