---
title: "OpenSdkElcMapService(地图信息表)"
section: "数据库查询"
type: category
source: "https://192.168.6.21/web/rcs/docs/sdk/#opensdkelcmapservice-地图信息表"
items: ["findByParam", "get", "findWithOutXml", "findAll"]
tags: ["Elc", "Map", "Service", "地图信息表"]
---

<a id="opensdkelcmapservice-地图信息表"></a>
# OpenSdkElcMapService(地图信息表)

> 分区: 数据库查询 · 条目: 4 · 原页锚点: `opensdkelcmapservice-地图信息表`

## 目录

| 条目 | 说明 |
| --- | --- |
| [`findByParam`](#findbyparam-33) | 条件查询地图。 |
| [`get`](#get-14) | 根据编号获取地图。 |
| [`findWithOutXml`](#findwithoutxml) | 查询地图（不含XML）。 |
| [`findAll`](#findall-2) | 查询所有地图。 |

<a id="findbyparam-33"></a>
## findByParam

条件查询地图。

**sdk调用：** `openSdkElcMapService.findByParam(param)`

**输入字段**

| 字段名 | 字段类型 | 解释 |
| --- | --- | --- |
| `param` | [OpenSdkElcMapParam](../06-baseline/param.md#param-opensdkelcmapparam) | 条件参数 |

**输出字段**

| 字段类型 | 解释 |
| --- | --- |
| List&lt;[OpenSdkElcMap](../06-baseline/domain-models.md#domain-opensdkelcmap)&gt; | 地图集合 |

<a id="get-14"></a>
## get

根据编号获取地图。

**sdk调用：** `openSdkElcMapService.get(mapCode)`

**输入字段**

| 字段名 | 字段类型 | 解释 |
| --- | --- | --- |
| `mapCode` | 字符串 | 地图编号 |

**输出字段**

| 字段类型 | 解释 |
| --- | --- |
| [OpenSdkElcMap](../06-baseline/domain-models.md#domain-opensdkelcmap) | 地图对象 |

<a id="findwithoutxml"></a>
## findWithOutXml

查询地图（不含XML）。

**sdk调用：** `openSdkElcMapService.findWithOutXml(mapCode)`

**输入字段**

| 字段名 | 字段类型 | 解释 |
| --- | --- | --- |
| `mapCode` | 字符串 | 地图编号 |

**输出字段**

| 字段类型 | 解释 |
| --- | --- |
| [OpenSdkElcMap](../06-baseline/domain-models.md#domain-opensdkelcmap) | 地图对象 |

<a id="findall-2"></a>
## findAll

查询所有地图。

**sdk调用：** `openSdkElcMapService.findAll()` 无入参

**输出字段**

| 字段类型 | 解释 |
| --- | --- |
| List&lt;[OpenSdkElcMap](../06-baseline/domain-models.md#domain-opensdkelcmap)&gt; | 地图集合 |
