---
title: "OpenSdkBinStatusService(仓位状态表)"
section: "数据库查询"
type: category
source: "https://192.168.6.21/web/rcs/docs/sdk/#opensdkbinstatusservice-仓位状态表"
items: ["findByParam", "get", "findByModelPage"]
tags: ["Bin", "Status", "Service", "仓位状态表"]
---

<a id="opensdkbinstatusservice-仓位状态表"></a>
# OpenSdkBinStatusService(仓位状态表)

> 分区: 数据库查询 · 条目: 3 · 原页锚点: `opensdkbinstatusservice-仓位状态表`

## 目录

| 条目 | 说明 |
| --- | --- |
| [`findByParam`](#findbyparam-51) | 条件查询仓位状态。 |
| [`get`](#get-29) | 根据编号获取仓位状态。 |
| [`findByModelPage`](#findbymodelpage) | 分页查询仓位状态。 |

<a id="findbyparam-51"></a>
## findByParam

条件查询仓位状态。

**sdk调用：** `openSdkBinStatusService.findByParam(param)`

**输入字段**

| 字段名 | 字段类型 | 解释 |
| --- | --- | --- |
| `param` | [OpenSdkBinStatusParam](../06-baseline/param.md#param-opensdkbinstatusparam) | 条件参数 |

**输出字段**

| 字段类型 | 解释 |
| --- | --- |
| List&lt;[OpenSdkBinStatus](../06-baseline/domain-models.md#domain-opensdkbinstatus)&gt; | 仓位状态集合 |

<a id="get-29"></a>
## get

根据编号获取仓位状态。

**sdk调用：** `openSdkBinStatusService.get(binCode)`

**输入字段**

| 字段名 | 字段类型 | 解释 |
| --- | --- | --- |
| `binCode` | 字符串 | 仓位编号 |

**输出字段**

| 字段类型 | 解释 |
| --- | --- |
| [OpenSdkBinStatus](../06-baseline/domain-models.md#domain-opensdkbinstatus) | 仓位状态 |

<a id="findbymodelpage"></a>
## findByModelPage

分页查询仓位状态。

**sdk调用：** `openSdkBinStatusService.findByModelPage(param)`

**输入字段**

| 字段名 | 字段类型 | 解释 |
| --- | --- | --- |
| `param` | [OpenSdkBinStatusParam](../06-baseline/param.md#param-opensdkbinstatusparam) | 条件参数 |

**输出字段**

| 字段类型 | 解释 |
| --- | --- |
| [OpenSdkBasePageVO](../06-baseline/vo.md#vo-opensdkbasepagevo)&lt;[OpenSdkBinStatusDO](../06-baseline/dto.md#dto-opensdkbinstatusdo)&gt; | 分页结果 |
