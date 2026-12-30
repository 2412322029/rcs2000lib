---
title: "OpenSdkStackDetailService(巷道结构详情表)"
section: "数据库查询"
type: category
source: "https://192.168.6.21/web/rcs/docs/sdk/#opensdkstackdetailservice-巷道结构详情表"
items: ["findByParam", "get"]
tags: ["Stack", "Detail", "Service", "巷道结构详情表"]
---

<a id="opensdkstackdetailservice-巷道结构详情表"></a>
# OpenSdkStackDetailService(巷道结构详情表)

> 分区: 数据库查询 · 条目: 2 · 原页锚点: `opensdkstackdetailservice-巷道结构详情表`

## 目录

| 条目 | 说明 |
| --- | --- |
| [`findByParam`](#findbyparam-48) | 条件查询巷道详情。 |
| [`get`](#get-26) | 根据站点编号获取巷道详情。 |

<a id="findbyparam-48"></a>
## findByParam

条件查询巷道详情。

**sdk调用：** `openSdkStackDetailService.findByParam(param)`

**输入字段**

| 字段名 | 字段类型 | 解释 |
| --- | --- | --- |
| `param` | [OpenSdkStackDetailParam](../06-baseline/param.md#param-opensdkstackdetailparam) | 条件参数 |

**输出字段**

| 字段类型 | 解释 |
| --- | --- |
| List&lt;[OpenSdkStackDetail](../06-baseline/domain-models.md#domain-opensdkstackdetail)&gt; | 巷道详情集合 |

<a id="get-26"></a>
## get

根据站点编号获取巷道详情。

**sdk调用：** `openSdkStackDetailService.get(siteCode)`

**输入字段**

| 字段名 | 字段类型 | 解释 |
| --- | --- | --- |
| `siteCode` | 字符串 | 站点编号 |

**输出字段**

| 字段类型 | 解释 |
| --- | --- |
| [OpenSdkStackDetail](../06-baseline/domain-models.md#domain-opensdkstackdetail) | 巷道详情 |
