---
title: "BinOpenSdk(仓位SDK)"
section: "SDK"
type: category
source: "https://192.168.6.21/web/rcs/docs/sdk/#binopensdk-仓位sdk"
items: ["getBinStatusByDataLabel", "updateDataLabelByBin", "findByParam"]
tags: ["Bin", "Open", "Sdk", "仓位SDK"]
---

<a id="binopensdk-仓位sdk"></a>
# BinOpenSdk(仓位SDK)

> 分区: SDK · 条目: 3 · 原页锚点: `binopensdk-仓位sdk`

## 目录

| 条目 | 说明 |
| --- | --- |
| [`getBinStatusByDataLabel`](#getbinstatusbydatalabel) | 根据扩展字段获取仓位状态。 |
| [`updateDataLabelByBin`](#updatedatalabelbybin) | 更新仓位状态扩展值。 |
| [`findByParam`](#findbyparam-3) | 条件查询仓位。 |

<a id="getbinstatusbydatalabel"></a>
## getBinStatusByDataLabel

根据扩展字段获取仓位状态。

**sdk调用：** `binOpenSdk.getBinStatusByDataLabel(dataLabel, likeFlag)`

**输入字段**

| 字段名 | 字段类型 | 解释 |
| --- | --- | --- |
| `dataLabel` | 字符串 | 扩展值 |
| `likeFlag` | Boolean | 模糊查询 |

**输出字段**

| 字段类型 | 解释 |
| --- | --- |
| List&lt;[OpenSdkBinStatusDTO](../07-native/dto.md#model-dto-opensdkbinstatusdto)&gt; | 仓位状态集合 |

<a id="updatedatalabelbybin"></a>
## updateDataLabelByBin

更新仓位状态扩展值。

**sdk调用：** `binOpenSdk.updateDataLabelByBin(binCode, dataLabel)`

**输入字段**

| 字段名 | 字段类型 | 解释 |
| --- | --- | --- |
| `binCode` | 字符串 | 仓位编码或仓位别名 |
| `dataLabel` | 字符串 | 扩展值 |

**输出字段**

| 字段类型 | 解释 |
| --- | --- |
| Boolean | 是否更新成功 |

<a id="findbyparam-3"></a>
## findByParam

条件查询仓位。

**sdk调用：** `binOpenSdk.findByParam(param)`

**输入字段**

| 字段名 | 字段类型 | 解释 |
| --- | --- | --- |
| `param` | [OpenSdkBinModelParam](../07-native/param.md#model-param-opensdkbinmodelparam) | 条件参数 |

**输出字段**

| 字段类型 | 解释 |
| --- | --- |
| List&lt;[OpenSdkBinInfoDTO](../07-native/dto.md#model-dto-opensdkbininfodto)&gt; | 仓位集合 |
