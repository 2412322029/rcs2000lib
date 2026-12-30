---
title: "OpenSdkSiteService(站点表)"
section: "数据库查询"
type: category
source: "https://192.168.6.21/web/rcs/docs/sdk/#opensdksiteservice-站点表"
items: ["findByParam", "get", "getSiteByCoordinate", "getSitesByCoordinates", "getByCode"]
tags: ["Site", "Service", "站点表"]
---

<a id="opensdksiteservice-站点表"></a>
# OpenSdkSiteService(站点表)

> 分区: 数据库查询 · 条目: 5 · 原页锚点: `opensdksiteservice-站点表`

## 目录

| 条目 | 说明 |
| --- | --- |
| [`findByParam`](#findbyparam-46) | 条件查询站点。 |
| [`get`](#get-24) | 根据UUID获取站点。 |
| [`getSiteByCoordinate`](#getsitebycoordinate) | 根据坐标获取站点。 |
| [`getSitesByCoordinates`](#getsitesbycoordinates) | 根据坐标列表获取站点列表。 |
| [`getByCode`](#getbycode) | 根据站点编号获取站点。 |

<a id="findbyparam-46"></a>
## findByParam

条件查询站点。

**sdk调用：** `openSdkSiteService.findByParam(param)`

**输入字段**

| 字段名 | 字段类型 | 解释 |
| --- | --- | --- |
| `param` | [OpenSdkSiteParam](../06-baseline/param.md#param-opensdksiteparam) | 条件参数 |

**输出字段**

| 字段类型 | 解释 |
| --- | --- |
| List&lt;[OpenSdkSite](../06-baseline/domain-models.md#domain-opensdksite)&gt; | 站点集合 |

<a id="get-24"></a>
## get

根据UUID获取站点。

**sdk调用：** `openSdkSiteService.get(uuid)`

**输入字段**

| 字段名 | 字段类型 | 解释 |
| --- | --- | --- |
| `uuid` | 字符串 | 站点UUID |

**输出字段**

| 字段类型 | 解释 |
| --- | --- |
| [OpenSdkSite](../06-baseline/domain-models.md#domain-opensdksite) | 站点对象 |

<a id="getsitebycoordinate"></a>
## getSiteByCoordinate

根据坐标获取站点。

**sdk调用：** `openSdkSiteService.getSiteByCoordinate(mapCode, cooX, cooY)`

**输入字段**

| 字段名 | 字段类型 | 解释 |
| --- | --- | --- |
| `mapCode` | 字符串 | 地图编号 |
| `cooX` | Float | X坐标 |
| `cooY` | Float | Y坐标 |

**输出字段**

| 字段类型 | 解释 |
| --- | --- |
| [OpenSdkSite](../06-baseline/domain-models.md#domain-opensdksite) | 站点对象 |

<a id="getsitesbycoordinates"></a>
## getSitesByCoordinates

根据坐标列表获取站点列表。

**sdk调用：** `openSdkSiteService.getSitesByCoordinates(mapCode, cooList)`

**输入字段**

| 字段名 | 字段类型 | 解释 |
| --- | --- | --- |
| `mapCode` | 字符串 | 地图编号 |
| `cooList` | List&lt;[OpenSdkStationPlanParam.Coordinate](../06-baseline/param.md#opensdkstationplanparam-coordinate)&gt; | 坐标列表 |

**输出字段**

| 字段类型 | 解释 |
| --- | --- |
| List&lt;[OpenSdkSite](../06-baseline/domain-models.md#domain-opensdksite)&gt; | 站点集合 |

<a id="getbycode"></a>
## getByCode

根据站点编号获取站点。

**sdk调用：** `openSdkSiteService.getByCode(siteCode)`

**输入字段**

| 字段名 | 字段类型 | 解释 |
| --- | --- | --- |
| `siteCode` | 字符串 | 站点编号 |

**输出字段**

| 字段类型 | 解释 |
| --- | --- |
| [OpenSdkSite](../06-baseline/domain-models.md#domain-opensdksite) | 站点对象 |
