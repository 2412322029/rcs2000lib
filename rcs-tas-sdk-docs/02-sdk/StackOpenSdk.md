---
title: "StackOpenSdk(巷道SDK)"
section: "SDK"
type: category
source: "https://192.168.6.21/web/rcs/docs/sdk/#stackopensdk-巷道sdk"
items: ["findByParam"]
tags: ["Stack", "Open", "Sdk", "巷道SDK"]
---

<a id="stackopensdk-巷道sdk"></a>
# StackOpenSdk(巷道SDK)

> 分区: SDK · 条目: 1 · 原页锚点: `stackopensdk-巷道sdk`

## 目录

| 条目 | 说明 |
| --- | --- |
| [`findByParam`](#findbyparam-7) | 条件查询巷道信息。 |

<a id="findbyparam-7"></a>
## findByParam

条件查询巷道信息。

**sdk调用：** `stackOpenSdk.findByParam(param)`

**输入字段**

| 字段名 | 字段类型 | 解释 |
| --- | --- | --- |
| `param` | [OpenSdkStackModelParam](../07-native/param.md#model-param-opensdkstackmodelparam) | 条件参数 |

**输出字段**

| 字段类型 | 解释 |
| --- | --- |
| List&lt;[OpenSdkStackInfoDTO](../07-native/dto.md#model-dto-opensdkstackinfodto)&gt; | 巷道信息集合 |
