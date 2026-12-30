---
title: "OpenSdkSiteStatusService(站点状态表)"
section: "数据库查询"
type: category
source: "https://192.168.6.21/web/rcs/docs/sdk/#opensdksitestatusservice-站点状态表"
items: ["findByParam", "findHasCarrierSiteStatus", "get", "findEmptySiteStatus"]
tags: ["Site", "Status", "Service", "站点状态表"]
---

<a id="opensdksitestatusservice-站点状态表"></a>
# OpenSdkSiteStatusService(站点状态表)

> 分区: 数据库查询 · 条目: 4 · 原页锚点: `opensdksitestatusservice-站点状态表`

## 目录

| 条目 | 说明 |
| --- | --- |
| [`findByParam`](#findbyparam-60) | 条件查询站点状态。 |
| [`findHasCarrierSiteStatus`](#findhascarriersitestatus) | 查询有载具的站点状态。 |
| [`get`](#get-38) | 根据编号获取站点状态。 |
| [`findEmptySiteStatus`](#findemptysitestatus) | 查询空的站点状态。 |

<a id="findbyparam-60"></a>
## findByParam

条件查询站点状态。

**sdk调用：** `openSdkSiteStatusService.findByParam(param)`

**输入字段**

| 字段名 | 字段类型 | 解释 |
| --- | --- | --- |
| `param` | [OpenSdkSiteStatusParam](../06-baseline/param.md#param-opensdksitestatusparam) | 条件参数 |

**输出字段**

| 字段类型 | 解释 |
| --- | --- |
| List&lt;[OpenSdkSiteStatus](../06-baseline/domain-models.md#domain-opensdksitestatus)&gt; | 站点状态集合 |

<a id="findhascarriersitestatus"></a>
## findHasCarrierSiteStatus

查询有载具的站点状态。

**sdk调用：** `openSdkSiteStatusService.findHasCarrierSiteStatus(param)`

**输入字段**

| 字段名 | 字段类型 | 解释 |
| --- | --- | --- |
| `param` | [OpenSdkSiteStatusParam](../06-baseline/param.md#param-opensdksitestatusparam) | 条件参数 |

**输出字段**

| 字段类型 | 解释 |
| --- | --- |
| List&lt;[OpenSdkSiteStatus](../06-baseline/domain-models.md#domain-opensdksitestatus)&gt; | 站点状态集合 |

<a id="get-38"></a>
## get

根据编号获取站点状态。

**sdk调用：** `openSdkSiteStatusService.get(siteCode)`

**输入字段**

| 字段名 | 字段类型 | 解释 |
| --- | --- | --- |
| `siteCode` | 字符串 | 站点编号 |

**输出字段**

| 字段类型 | 解释 |
| --- | --- |
| [OpenSdkSiteStatus](../06-baseline/domain-models.md#domain-opensdksitestatus) | 站点状态 |

<a id="findemptysitestatus"></a>
## findEmptySiteStatus

查询空的站点状态。

**sdk调用：** `openSdkSiteStatusService.findEmptySiteStatus(param)`

**输入字段**

| 字段名 | 字段类型 | 解释 |
| --- | --- | --- |
| `param` | [OpenSdkSiteStatusParam](../06-baseline/param.md#param-opensdksitestatusparam) | 条件参数 |

**输出字段**

| 字段类型 | 解释 |
| --- | --- |
| List&lt;[OpenSdkSiteStatus](../06-baseline/domain-models.md#domain-opensdksitestatus)&gt; | 站点状态集合 |
