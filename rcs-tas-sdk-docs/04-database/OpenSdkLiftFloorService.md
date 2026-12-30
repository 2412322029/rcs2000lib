---
title: "OpenSdkLiftFloorService(电梯楼层详情表)"
section: "数据库查询"
type: category
source: "https://192.168.6.21/web/rcs/docs/sdk/#opensdkliftfloorservice-电梯楼层详情表"
items: ["findByParam", "get"]
tags: ["Lift", "Floor", "Service", "电梯楼层详情表"]
---

<a id="opensdkliftfloorservice-电梯楼层详情表"></a>
# OpenSdkLiftFloorService(电梯楼层详情表)

> 分区: 数据库查询 · 条目: 2 · 原页锚点: `opensdkliftfloorservice-电梯楼层详情表`

## 目录

| 条目 | 说明 |
| --- | --- |
| [`findByParam`](#findbyparam-39) | 条件查询电梯楼层。 |
| [`get`](#get-20) | 根据ID获取电梯楼层。 |

<a id="findbyparam-39"></a>
## findByParam

条件查询电梯楼层。

**sdk调用：** `openSdkLiftFloorService.findByParam(param)`

**输入字段**

| 字段名 | 字段类型 | 解释 |
| --- | --- | --- |
| `param` | [OpenSdkLiftFloorParam](../06-baseline/param.md#param-opensdkliftfloorparam) | 条件参数 |

**输出字段**

| 字段类型 | 解释 |
| --- | --- |
| List&lt;[OpenSdkLiftFloor](../06-baseline/domain-models.md#domain-opensdkliftfloor)&gt; | 电梯楼层集合 |

<a id="get-20"></a>
## get

根据ID获取电梯楼层。

**sdk调用：** `openSdkLiftFloorService.get(id)`

**输入字段**

| 字段名 | 字段类型 | 解释 |
| --- | --- | --- |
| `id` | Integer | 电梯楼层ID |

**输出字段**

| 字段类型 | 解释 |
| --- | --- |
| [OpenSdkLiftFloor](../06-baseline/domain-models.md#domain-opensdkliftfloor) | 电梯楼层对象 |
