---
title: "OpenSdkLiftFloorStatusService(电梯楼层状态表)"
section: "数据库查询"
type: category
source: "https://192.168.6.21/web/rcs/docs/sdk/#opensdkliftfloorstatusservice-电梯楼层状态表"
items: ["findByParam", "get", "getByFloor"]
tags: ["Lift", "Floor", "Status", "Service", "电梯楼层状态表"]
---

<a id="opensdkliftfloorstatusservice-电梯楼层状态表"></a>
# OpenSdkLiftFloorStatusService(电梯楼层状态表)

> 分区: 数据库查询 · 条目: 3 · 原页锚点: `opensdkliftfloorstatusservice-电梯楼层状态表`

## 目录

| 条目 | 说明 |
| --- | --- |
| [`findByParam`](#findbyparam-53) | 条件查询电梯楼层状态。 |
| [`get`](#get-31) | 根据ID获取电梯楼层状态。 |
| [`getByFloor`](#getbyfloor) | 根据电梯编号和楼层查询。 |

<a id="findbyparam-53"></a>
## findByParam

条件查询电梯楼层状态。

**sdk调用：** `openSdkLiftFloorStatusService.findByParam(param)`

**输入字段**

| 字段名 | 字段类型 | 解释 |
| --- | --- | --- |
| `param` | [OpenSdkLiftFloorStatusParam](../06-baseline/param.md#param-opensdkliftfloorstatusparam) | 条件参数 |

**输出字段**

| 字段类型 | 解释 |
| --- | --- |
| List&lt;[OpenSdkLiftFloorStatus](../06-baseline/domain-models.md#domain-opensdkliftfloorstatus)&gt; | 电梯楼层状态集合 |

<a id="get-31"></a>
## get

根据ID获取电梯楼层状态。

**sdk调用：** `openSdkLiftFloorStatusService.get(id)`

**输入字段**

| 字段名 | 字段类型 | 解释 |
| --- | --- | --- |
| `id` | Integer | 电梯楼层状态ID |

**输出字段**

| 字段类型 | 解释 |
| --- | --- |
| [OpenSdkLiftFloorStatus](../06-baseline/domain-models.md#domain-opensdkliftfloorstatus) | 电梯楼层状态 |

<a id="getbyfloor"></a>
## getByFloor

根据电梯编号和楼层查询。

**sdk调用：** `openSdkLiftFloorStatusService.getByFloor(liftCode, floor)`

**输入字段**

| 字段名 | 字段类型 | 解释 |
| --- | --- | --- |
| `liftCode` | 字符串 | 电梯编号 |
| `floor` | Integer | 楼层 |

**输出字段**

| 字段类型 | 解释 |
| --- | --- |
| LiftFloorStatus | 电梯楼层状态 |
