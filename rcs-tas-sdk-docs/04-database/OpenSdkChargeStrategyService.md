---
title: "OpenSdkChargeStrategyService(AMR充电策略表)"
section: "数据库查询"
type: category
source: "https://192.168.6.21/web/rcs/docs/sdk/#opensdkchargestrategyservice-amr充电策略表"
items: ["findByParam", "get"]
tags: ["Charge", "Strategy", "Service", "AMR充电策略表"]
---

<a id="opensdkchargestrategyservice-amr充电策略表"></a>
# OpenSdkChargeStrategyService(AMR充电策略表)

> 分区: 数据库查询 · 条目: 2 · 原页锚点: `opensdkchargestrategyservice-amr充电策略表`

## 目录

| 条目 | 说明 |
| --- | --- |
| [`findByParam`](#findbyparam-32) | 条件查询充电策略。 |
| [`get`](#get-13) | 根据编号获取充电策略。 |

<a id="findbyparam-32"></a>
## findByParam

条件查询充电策略。

**sdk调用：** `openSdkChargeStrategyService.findByParam(param)`

**输入字段**

| 字段名 | 字段类型 | 解释 |
| --- | --- | --- |
| `param` | [OpenSdkChargeStrategyParam](../06-baseline/param.md#param-opensdkchargestrategyparam) | 条件参数 |

**输出字段**

| 字段类型 | 解释 |
| --- | --- |
| List&lt;[OpenSdkChargeStrategy](../06-baseline/domain-models.md#domain-opensdkchargestrategy)&gt; | 充电策略集合 |

<a id="get-13"></a>
## get

根据编号获取充电策略。

**sdk调用：** `openSdkChargeStrategyService.get(strategyCode)`

**输入字段**

| 字段名 | 字段类型 | 解释 |
| --- | --- | --- |
| `strategyCode` | 字符串 | 策略编号 |

**输出字段**

| 字段类型 | 解释 |
| --- | --- |
| [OpenSdkChargeStrategy](../06-baseline/domain-models.md#domain-opensdkchargestrategy) | 充电策略对象 |
