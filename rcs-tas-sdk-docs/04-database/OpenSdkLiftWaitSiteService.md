---
title: "OpenSdkLiftWaitSiteService(电梯等待点详情表)"
section: "数据库查询"
type: category
source: "https://192.168.6.21/web/rcs/docs/sdk/#opensdkliftwaitsiteservice-电梯等待点详情表"
items: ["findByParam", "findById"]
tags: ["Lift", "Wait", "Site", "Service", "电梯等待点详情表"]
---

<a id="opensdkliftwaitsiteservice-电梯等待点详情表"></a>
# OpenSdkLiftWaitSiteService(电梯等待点详情表)

> 分区: 数据库查询 · 条目: 2 · 原页锚点: `opensdkliftwaitsiteservice-电梯等待点详情表`

## 目录

| 条目 | 说明 |
| --- | --- |
| [`findByParam`](#findbyparam-41) | 条件查询电梯等待点。 |
| [`findById`](#findbyid) | 根据ID获取电梯等待点。 |

<a id="findbyparam-41"></a>
## findByParam

条件查询电梯等待点。

**sdk调用：** `openSdkLiftWaitSiteService.findByParam(param)`

**输入字段**

| 字段名 | 字段类型 | 解释 |
| --- | --- | --- |
| `param` | [OpenSdkLiftWaitSiteParam](../06-baseline/param.md#param-opensdkliftwaitsiteparam) | 条件参数 |

**输出字段**

| 字段类型 | 解释 |
| --- | --- |
| List&lt;[OpenSdkLiftWaitSite](../06-baseline/domain-models.md#domain-opensdkliftwaitsite)&gt; | 电梯等待点集合 |

<a id="findbyid"></a>
## findById

根据ID获取电梯等待点。

**sdk调用：** `openSdkLiftWaitSiteService.findById(id)`

**输入字段**

| 字段名 | 字段类型 | 解释 |
| --- | --- | --- |
| `id` | Long | 电梯等待点ID |

**输出字段**

| 字段类型 | 解释 |
| --- | --- |
| [OpenSdkLiftWaitSite](../06-baseline/domain-models.md#domain-opensdkliftwaitsite) | 电梯等待点 |
