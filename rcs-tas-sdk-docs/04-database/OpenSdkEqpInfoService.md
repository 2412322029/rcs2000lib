---
title: "OpenSdkEqpInfoService(外设配置表)"
section: "数据库查询"
type: category
source: "https://192.168.6.21/web/rcs/docs/sdk/#opensdkeqpinfoservice-外设配置表"
items: ["findByParam", "get", "getByEqpCodeOrName"]
tags: ["Eqp", "Info", "Service", "外设配置表"]
---

<a id="opensdkeqpinfoservice-外设配置表"></a>
# OpenSdkEqpInfoService(外设配置表)

> 分区: 数据库查询 · 条目: 3 · 原页锚点: `opensdkeqpinfoservice-外设配置表`

## 目录

| 条目 | 说明 |
| --- | --- |
| [`findByParam`](#findbyparam-34) | 条件查询设备信息。 |
| [`get`](#get-15) | 根据编号获取设备信息。 |
| [`getByEqpCodeOrName`](#getbyeqpcodeorname) | 根据编号或名称获取设备信息。 |

<a id="findbyparam-34"></a>
## findByParam

条件查询设备信息。

**sdk调用：** `openSdkEqpInfoService.findByParam(param)`

**输入字段**

| 字段名 | 字段类型 | 解释 |
| --- | --- | --- |
| `param` | [OpenSdkEqpInfoParam](../06-baseline/param.md#param-opensdkeqpinfoparam) | 条件参数 |

**输出字段**

| 字段类型 | 解释 |
| --- | --- |
| List&lt;[OpenSdkEqpInfo](../06-baseline/domain-models.md#domain-opensdkeqpinfo)&gt; | 设备信息集合 |

<a id="get-15"></a>
## get

根据编号获取设备信息。

**sdk调用：** `openSdkEqpInfoService.get(eqpCode)`

**输入字段**

| 字段名 | 字段类型 | 解释 |
| --- | --- | --- |
| `eqpCode` | 字符串 | 设备编号 |

**输出字段**

| 字段类型 | 解释 |
| --- | --- |
| [OpenSdkEqpInfo](../06-baseline/domain-models.md#domain-opensdkeqpinfo) | 设备信息对象 |

<a id="getbyeqpcodeorname"></a>
## getByEqpCodeOrName

根据编号或名称获取设备信息。

**sdk调用：** `openSdkEqpInfoService.getByEqpCodeOrName(eqpCodeOrName)`

**输入字段**

| 字段名 | 字段类型 | 解释 |
| --- | --- | --- |
| `eqpCodeOrName` | 字符串 | 设备编号或名称 |

**输出字段**

| 字段类型 | 解释 |
| --- | --- |
| [OpenSdkEqpInfo](../06-baseline/domain-models.md#domain-opensdkeqpinfo) | 设备信息对象 |
