---
title: "OpenSdkRouteInfoService(路径信息表)"
section: "数据库查询"
type: category
source: "https://192.168.6.21/web/rcs/docs/sdk/#opensdkrouteinfoservice-路径信息表"
items: ["findByParam", "saveAll"]
tags: ["Route", "Info", "Service", "路径信息表"]
---

<a id="opensdkrouteinfoservice-路径信息表"></a>
# OpenSdkRouteInfoService(路径信息表)

> 分区: 数据库查询 · 条目: 2 · 原页锚点: `opensdkrouteinfoservice-路径信息表`

## 目录

| 条目 | 说明 |
| --- | --- |
| [`findByParam`](#findbyparam-44) | 条件查询路径信息。 |
| [`saveAll`](#saveall) | 批量保存路径信息。 |

<a id="findbyparam-44"></a>
## findByParam

条件查询路径信息。

**sdk调用：** `openSdkRouteInfoService.findByParam(param)`

**输入字段**

| 字段名 | 字段类型 | 解释 |
| --- | --- | --- |
| `param` | [OpenSdkRouteInfoParam](../06-baseline/param.md#param-opensdkrouteinfoparam) | 条件参数 |

**输出字段**

| 字段类型 | 解释 |
| --- | --- |
| List&lt;[OpenSdkRouteInfo](../06-baseline/domain-models.md#domain-opensdkrouteinfo)&gt; | 路径信息集合 |

<a id="saveall"></a>
## saveAll

批量保存路径信息。

**sdk调用：** `openSdkRouteInfoService.saveAll(list)`

**输入字段**

| 字段名 | 字段类型 | 解释 |
| --- | --- | --- |
| `list` | List&lt;[OpenSdkRouteInfo](../06-baseline/domain-models.md#domain-opensdkrouteinfo)&gt; | 路径信息列表 |

**输出字段**

| 字段类型 | 解释 |
| --- | --- |
| int | 保存条数 |
