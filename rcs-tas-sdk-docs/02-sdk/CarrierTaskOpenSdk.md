---
title: "CarrierTaskOpenSdk(载具任务SDK)"
section: "SDK"
type: category
source: "https://192.168.6.21/web/rcs/docs/sdk/#carriertaskopensdk-载具任务sdk"
items: ["findByParam"]
tags: ["Carrier", "Task", "Open", "Sdk", "载具任务SDK"]
---

<a id="carriertaskopensdk-载具任务sdk"></a>
# CarrierTaskOpenSdk(载具任务SDK)

> 分区: SDK · 条目: 1 · 原页锚点: `carriertaskopensdk-载具任务sdk`

## 目录

| 条目 | 说明 |
| --- | --- |
| [`findByParam`](#findbyparam-8) | 条件查询搬运对象任务。 |

<a id="findbyparam-8"></a>
## findByParam

条件查询搬运对象任务。

**sdk调用：** `carrierTaskOpenSdk.findByParam(param)`

**输入字段**

| 字段名 | 字段类型 | 解释 |
| --- | --- | --- |
| `param` | [OpenSdkCarrierTaskModelParam](../07-native/param.md#model-param-opensdkcarriertaskmodelparam) | 条件参数 |

**输出字段**

| 字段类型 | 解释 |
| --- | --- |
| List&lt;[OpenSdkCarrierTaskDTO](../07-native/dto.md#model-dto-opensdkcarriertaskdto)&gt; | 搬运对象任务集合 |
