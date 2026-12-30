---
title: "StackLineOpenSdk(巷道行SDK)"
section: "SDK"
type: category
source: "https://192.168.6.21/web/rcs/docs/sdk/#stacklineopensdk-巷道行sdk"
items: ["findByParam"]
tags: ["Stack", "Line", "Open", "Sdk", "巷道行SDK"]
---

<a id="stacklineopensdk-巷道行sdk"></a>
# StackLineOpenSdk(巷道行SDK)

> 分区: SDK · 条目: 1 · 原页锚点: `stacklineopensdk-巷道行sdk`

## 目录

| 条目 | 说明 |
| --- | --- |
| [`findByParam`](#findbyparam-6) | 条件查询巷道行信息。 |

<a id="findbyparam-6"></a>
## findByParam

条件查询巷道行信息。

**sdk调用：** `stackLineOpenSdk.findByParam(param)`

**输入字段**

| 字段名 | 字段类型 | 解释 |
| --- | --- | --- |
| `param` | [OpenSdkStackLineModelParam](../07-native/param.md#model-param-opensdkstacklinemodelparam) | 条件参数 |

**输出字段**

| 字段类型 | 解释 |
| --- | --- |
| List&lt;[OpenSdkStackLineInfoDTO](../07-native/dto.md#model-dto-opensdkstacklineinfodto)&gt; | 巷道行信息集合 |
