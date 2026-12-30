---
title: "OpenSdkSlamMapService(SLAM地图信息表)"
section: "数据库查询"
type: category
source: "https://192.168.6.21/web/rcs/docs/sdk/#opensdkslammapservice-slam地图信息表"
items: ["findByParam", "get"]
tags: ["Slam", "Map", "Service", "SLAM地图信息表"]
---

<a id="opensdkslammapservice-slam地图信息表"></a>
# OpenSdkSlamMapService(SLAM地图信息表)

> 分区: 数据库查询 · 条目: 2 · 原页锚点: `opensdkslammapservice-slam地图信息表`

## 目录

| 条目 | 说明 |
| --- | --- |
| [`findByParam`](#findbyparam-47) | 条件查询SLAM地图。 |
| [`get`](#get-25) | 根据ID获取SLAM地图。 |

<a id="findbyparam-47"></a>
## findByParam

条件查询SLAM地图。

**sdk调用：** `openSdkSlamMapService.findByParam(param)`

**输入字段**

| 字段名 | 字段类型 | 解释 |
| --- | --- | --- |
| `param` | [OpenSdkSlamMapParam](../06-baseline/param.md#param-opensdkslammapparam) | 条件参数 |

**输出字段**

| 字段类型 | 解释 |
| --- | --- |
| List&lt;[OpenSdkSlamMap](../06-baseline/domain-models.md#domain-opensdkslammap)&gt; | SLAM地图集合 |

<a id="get-25"></a>
## get

根据ID获取SLAM地图。

**sdk调用：** `openSdkSlamMapService.get(id)`

**输入字段**

| 字段名 | 字段类型 | 解释 |
| --- | --- | --- |
| `id` | Integer | SLAM地图ID |

**输出字段**

| 字段类型 | 解释 |
| --- | --- |
| [OpenSdkSlamMap](../06-baseline/domain-models.md#domain-opensdkslammap) | SLAM地图对象 |
