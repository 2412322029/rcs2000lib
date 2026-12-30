---
title: "AmrControlOpenSdk(设备控制SDK)"
section: "SDK"
type: category
source: "https://192.168.6.21/web/rcs/docs/sdk/#amrcontrolopensdk-设备控制sdk"
items: ["pauseAmr", "excludeAmr", "removeAmr", "freeAmr"]
tags: ["Amr", "Control", "Open", "Sdk", "设备控制SDK"]
---

<a id="amrcontrolopensdk-设备控制sdk"></a>
# AmrControlOpenSdk(设备控制SDK)

> 分区: SDK · 条目: 4 · 原页锚点: `amrcontrolopensdk-设备控制sdk`

## 目录

| 条目 | 说明 |
| --- | --- |
| [`pauseAmr`](#pauseamr) | 暂停/继续AMR。 |
| [`excludeAmr`](#excludeamr) | 排除/恢复AMR。 |
| [`removeAmr`](#removeamr) | 移除AMR。 |
| [`freeAmr`](#freeamr) | 释放AMR。 |

<a id="pauseamr"></a>
## pauseAmr

暂停/继续AMR。

**sdk调用：** `amrControlOpenSdk.pauseAmr(amrCode, mapCode, model)`

**输入字段**

| 字段名 | 字段类型 | 解释 |
| --- | --- | --- |
| `amrCode` | 字符串 | 车编号 |
| `mapCode` | 字符串 | 地图编号 |
| `model` | 字符串 | 0：继续 1：暂停 |

**输出字段**

| 字段类型 | 解释 |
| --- | --- |
| Boolean | 是否成功 |

<a id="excludeamr"></a>
## excludeAmr

排除/恢复AMR。

**sdk调用：** `amrControlOpenSdk.excludeAmr(amrCode, mapCode, operate)`

**输入字段**

| 字段名 | 字段类型 | 解释 |
| --- | --- | --- |
| `amrCode` | 字符串 | 车编号 |
| `mapCode` | 字符串 | 地图编号 |
| `operate` | 字符串 | 0：恢复 1：排除 |

**输出字段**

| 字段类型 | 解释 |
| --- | --- |
| Boolean | 是否成功 |

<a id="removeamr"></a>
## removeAmr

移除AMR。

**sdk调用：** `amrControlOpenSdk.removeAmr(amrCode, mapCode)`

**输入字段**

| 字段名 | 字段类型 | 解释 |
| --- | --- | --- |
| `amrCode` | 字符串 | 车编号 |
| `mapCode` | 字符串 | 地图编号 |

**输出字段**

| 字段类型 | 解释 |
| --- | --- |
| Boolean | 是否成功 |

<a id="freeamr"></a>
## freeAmr

释放AMR。

**sdk调用：** `amrControlOpenSdk.freeAmr(amrCode, mapCode)`

**输入字段**

| 字段名 | 字段类型 | 解释 |
| --- | --- | --- |
| `amrCode` | 字符串 | 车编号 |
| `mapCode` | 字符串 | 地图编号 |

**输出字段**

| 字段类型 | 解释 |
| --- | --- |
| Boolean | 是否成功 |
