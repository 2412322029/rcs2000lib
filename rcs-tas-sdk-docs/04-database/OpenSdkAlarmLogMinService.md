---
title: "OpenSdkAlarmLogMinService(告警日志操作表)"
section: "数据库查询"
type: category
source: "https://192.168.6.21/web/rcs/docs/sdk/#opensdkalarmlogminservice-告警日志操作表"
items: ["findByParam"]
tags: ["Alarm", "Log", "Min", "Service", "告警日志操作表"]
---

<a id="opensdkalarmlogminservice-告警日志操作表"></a>
# OpenSdkAlarmLogMinService(告警日志操作表)

> 分区: 数据库查询 · 条目: 1 · 原页锚点: `opensdkalarmlogminservice-告警日志操作表`

## 目录

| 条目 | 说明 |
| --- | --- |
| [`findByParam`](#findbyparam-17) | 条件查询告警日志。 |

<a id="findbyparam-17"></a>
## findByParam

条件查询告警日志。

**sdk调用：** `openSdkAlarmLogMinService.findByParam(alarmLogMinParam)`

**输入字段**

| 字段名 | 字段类型 | 解释 |
| --- | --- | --- |
| `alarmLogMinParam` | [OpenSdkAlarmLogMinParam](../06-baseline/param.md#param-opensdkalarmlogminparam) | 条件参数 |

**输出字段**

| 字段类型 | 解释 |
| --- | --- |
| List&lt;[OpenSdkAlarmLogMin](../06-baseline/domain-models.md#domain-opensdkalarmlogmin)&gt; | 告警日志集合 |
