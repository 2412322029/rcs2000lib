---
title: "OpenSdkAlarmTypeService(告警类型表)"
section: "数据库查询"
type: category
source: "https://192.168.6.21/web/rcs/docs/sdk/#opensdkalarmtypeservice-告警类型表"
items: ["findByParam", "get"]
tags: ["Alarm", "Type", "Service", "告警类型表"]
---

<a id="opensdkalarmtypeservice-告警类型表"></a>
# OpenSdkAlarmTypeService(告警类型表)

> 分区: 数据库查询 · 条目: 2 · 原页锚点: `opensdkalarmtypeservice-告警类型表`

## 目录

| 条目 | 说明 |
| --- | --- |
| [`findByParam`](#findbyparam-18) | 条件查询告警类型。 |
| [`get`](#get) | 根据ID获取告警类型。 |

<a id="findbyparam-18"></a>
## findByParam

条件查询告警类型。

**sdk调用：** `openSdkAlarmTypeService.findByParam(param)`

**输入字段**

| 字段名 | 字段类型 | 解释 |
| --- | --- | --- |
| `param` | [OpenSdkAlarmTypeParam](../06-baseline/param.md#param-opensdkalarmtypeparam) | 条件参数 |

**输出字段**

| 字段类型 | 解释 |
| --- | --- |
| List&lt;[OpenSdkAlarmType](../06-baseline/domain-models.md#domain-opensdkalarmtype)&gt; | 告警类型集合 |

<a id="get"></a>
## get

根据ID获取告警类型。

**sdk调用：** `openSdkAlarmTypeService.get(id)`

**输入字段**

| 字段名 | 字段类型 | 解释 |
| --- | --- | --- |
| `id` | Integer | 告警类型ID |

**输出字段**

| 字段类型 | 解释 |
| --- | --- |
| [OpenSdkAlarmType](../06-baseline/domain-models.md#domain-opensdkalarmtype) | 告警类型 |
