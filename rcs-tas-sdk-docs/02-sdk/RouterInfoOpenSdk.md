---
title: "RouterInfoOpenSdk(路径SDK)"
section: "SDK"
type: category
source: "https://192.168.6.21/web/rcs/docs/sdk/#routerinfoopensdk-路径sdk"
items: ["getRouterByBin", "findNextRoute", "findPreRoute", "findNextRouteNoError", "findPreRouteNoError", "findByEnd"]
tags: ["Router", "Info", "Open", "Sdk", "路径SDK"]
---

<a id="routerinfoopensdk-路径sdk"></a>
# RouterInfoOpenSdk(路径SDK)

> 分区: SDK · 条目: 6 · 原页锚点: `routerinfoopensdk-路径sdk`

## 目录

| 条目 | 说明 |
| --- | --- |
| [`getRouterByBin`](#getrouterbybin) | 通过仓位编号或者仓位名称查询关联线路数据。 |
| [`findNextRoute`](#findnextroute) | 从路径中获取终点位置信息。(查找不到会抛异常) |
| [`findPreRoute`](#findpreroute) | 从路径中获取起点位置信息。(查找不到会抛异常) |
| [`findNextRouteNoError`](#findnextroutenoerror) | 从路径中获取终点位置信息。(查找不到返回null) |
| [`findPreRouteNoError`](#findpreroutenoerror) | 从路径中获取起点位置信息。(查找不到返回null) |
| [`findByEnd`](#findbyend) | 查找目标站点的缓存路径。 |

<a id="getrouterbybin"></a>
## getRouterByBin

通过仓位编号或者仓位名称查询关联线路数据。

**sdk调用：** `routerInfoOpenSdk.getRouterByBin(binCode, label, type)`

**输入字段**

| 字段名 | 字段类型 | 解释 |
| --- | --- | --- |
| `binCode` | 字符串 | 仓位编号或仓位名称 |
| `label` | 字符串 | 路径标签 |
| `type` | Integer | 1：起点关联点 2：终点关联点 |

**输出字段**

| 字段类型 | 解释 |
| --- | --- |
| [OpenSdkTypeValue](../06-baseline/param.md#param-opensdktypevalue) | 路径信息 |

<a id="findnextroute"></a>
## findNextRoute

从路径中获取终点位置信息。(查找不到会抛异常)

**sdk调用：** `routerInfoOpenSdk.findNextRoute(type, code, label)`

**输入字段**

| 字段名 | 字段类型 | 解释 |
| --- | --- | --- |
| `type` | 字符串 | 起点位置类型(ZONE/SITE) |
| `code` | 字符串 | 起点编号 |
| `label` | 字符串 | 路径标签 |

**输出字段**

| 字段类型 | 解释 |
| --- | --- |
| [OpenSdkTypeValue](../06-baseline/param.md#param-opensdktypevalue) | 终点位置信息 |

<a id="findpreroute"></a>
## findPreRoute

从路径中获取起点位置信息。(查找不到会抛异常)

**sdk调用：** `routerInfoOpenSdk.findPreRoute(type, code, label)`

**输入字段**

| 字段名 | 字段类型 | 解释 |
| --- | --- | --- |
| `type` | 字符串 | 终点位置类型(ZONE/SITE) |
| `code` | 字符串 | 终点编号 |
| `label` | 字符串 | 路径标签 |

**输出字段**

| 字段类型 | 解释 |
| --- | --- |
| [OpenSdkTypeValue](../06-baseline/param.md#param-opensdktypevalue) | 起点位置信息 |

<a id="findnextroutenoerror"></a>
## findNextRouteNoError

从路径中获取终点位置信息。(查找不到返回null)

**sdk调用：** `routerInfoOpenSdk.findNextRouteNoError(type, code, label)`

**输入字段**

| 字段名 | 字段类型 | 解释 |
| --- | --- | --- |
| `type` | 字符串 | 起点位置类型 |
| `code` | 字符串 | 编号 |
| `label` | 字符串 | 路径标签 |

**输出字段**

| 字段类型 | 解释 |
| --- | --- |
| [OpenSdkTypeValue](../06-baseline/param.md#param-opensdktypevalue) |  |

<a id="findpreroutenoerror"></a>
## findPreRouteNoError

从路径中获取起点位置信息。(查找不到返回null)

**sdk调用：** `routerInfoOpenSdk.findPreRouteNoError(type, code, label)`

**输入字段**

| 字段名 | 字段类型 | 解释 |
| --- | --- | --- |
| `type` | 字符串 | 终点位置类型 |
| `code` | 字符串 | 编号 |
| `label` | 字符串 | 路径标签 |

**输出字段**

| 字段类型 | 解释 |
| --- | --- |
| [OpenSdkTypeValue](../06-baseline/param.md#param-opensdktypevalue) |  |

<a id="findbyend"></a>
## findByEnd

查找目标站点的缓存路径。

**sdk调用：** `routerInfoOpenSdk.findByEnd(type, code, label)`

**输入字段**

| 字段名 | 字段类型 | 解释 |
| --- | --- | --- |
| `type` | 字符串 | 目标位置类型 |
| `code` | 字符串 | 目标编号 |
| `label` | 字符串 | 路径标签 |

**输出字段**

| 字段类型 | 解释 |
| --- | --- |
| [OpenSdkRouteInfoNo](../06-baseline/info.md#info-opensdkrouteinfono) | 路径信息 |
