---
title: "OpenSdkBinService(仓位表)"
section: "数据库查询"
type: category
source: "https://192.168.6.21/web/rcs/docs/sdk/#opensdkbinservice-仓位表"
items: ["findByParam", "get"]
tags: ["Bin", "Service", "仓位表"]
---

<a id="opensdkbinservice-仓位表"></a>
# OpenSdkBinService(仓位表)

> 分区: 数据库查询 · 条目: 2 · 原页锚点: `opensdkbinservice-仓位表`

## 目录

| 条目 | 说明 |
| --- | --- |
| [`findByParam`](#findbyparam-26) | 条件查询仓位。 |
| [`get`](#get-7) | 根据编号获取仓位。 |

<a id="findbyparam-26"></a>
## findByParam

条件查询仓位。

**sdk调用：** `openSdkBinService.findByParam(param)`

**输入字段**

| 字段名 | 字段类型 | 解释 |
| --- | --- | --- |
| `param` | [OpenSdkBinParam](../06-baseline/param.md#param-opensdkbinparam) | 条件参数 |

**输出字段**

| 字段类型 | 解释 |
| --- | --- |
| List&lt;[OpenSdkBin](../06-baseline/domain-models.md#domain-opensdkbin)&gt; | 仓位集合 |

<a id="get-7"></a>
## get

根据编号获取仓位。

**sdk调用：** `openSdkBinService.get(binCode)`

**输入字段**

| 字段名 | 字段类型 | 解释 |
| --- | --- | --- |
| `binCode` | 字符串 | 仓位编号 |

**输出字段**

| 字段类型 | 解释 |
| --- | --- |
| [OpenSdkBin](../06-baseline/domain-models.md#domain-opensdkbin) | 仓位对象 |
