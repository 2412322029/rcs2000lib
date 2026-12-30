---
title: "OpenSdkLiftService(电梯表)"
section: "数据库查询"
type: category
source: "https://192.168.6.21/web/rcs/docs/sdk/#opensdkliftservice-电梯表"
items: ["findByParam", "get"]
tags: ["Lift", "Service", "电梯表"]
---

<a id="opensdkliftservice-电梯表"></a>
# OpenSdkLiftService(电梯表)

> 分区: 数据库查询 · 条目: 2 · 原页锚点: `opensdkliftservice-电梯表`

## 目录

| 条目 | 说明 |
| --- | --- |
| [`findByParam`](#findbyparam-40) | 条件查询电梯。 |
| [`get`](#get-21) | 根据编号获取电梯。 |

<a id="findbyparam-40"></a>
## findByParam

条件查询电梯。

**sdk调用：** `openSdkLiftService.findByParam(param)`

**输入字段**

| 字段名 | 字段类型 | 解释 |
| --- | --- | --- |
| `param` | [OpenSdkLiftParam](../06-baseline/param.md#param-opensdkliftparam) | 条件参数 |

**输出字段**

| 字段类型 | 解释 |
| --- | --- |
| List&lt;[OpenSdkLift](../06-baseline/domain-models.md#domain-opensdklift)&gt; | 电梯集合 |

<a id="get-21"></a>
## get

根据编号获取电梯。

**sdk调用：** `openSdkLiftService.get(liftCode)`

**输入字段**

| 字段名 | 字段类型 | 解释 |
| --- | --- | --- |
| `liftCode` | 字符串 | 电梯编号 |

**输出字段**

| 字段类型 | 解释 |
| --- | --- |
| [OpenSdkLift](../06-baseline/domain-models.md#domain-opensdklift) | 电梯对象 |
