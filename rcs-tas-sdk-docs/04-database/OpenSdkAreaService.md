---
title: "OpenSdkAreaService(区域表)"
section: "数据库查询"
type: category
source: "https://192.168.6.21/web/rcs/docs/sdk/#opensdkareaservice-区域表"
items: ["findByParam", "get"]
tags: ["Area", "Service", "区域表"]
---

<a id="opensdkareaservice-区域表"></a>
# OpenSdkAreaService(区域表)

> 分区: 数据库查询 · 条目: 2 · 原页锚点: `opensdkareaservice-区域表`

## 目录

| 条目 | 说明 |
| --- | --- |
| [`findByParam`](#findbyparam-22) | 条件查询区域。 |
| [`get`](#get-4) | 根据编号获取区域。 |

<a id="findbyparam-22"></a>
## findByParam

条件查询区域。

**sdk调用：** `openSdkAreaService.findByParam(param)`

**输入字段**

| 字段名 | 字段类型 | 解释 |
| --- | --- | --- |
| `param` | [OpenSdkAreaParam](../06-baseline/param.md#param-opensdkareaparam) | 条件参数 |

**输出字段**

| 字段类型 | 解释 |
| --- | --- |
| List&lt;[OpenSdkArea](../06-baseline/domain-models.md#domain-opensdkarea)&gt; | 区域集合 |

<a id="get-4"></a>
## get

根据编号获取区域。

**sdk调用：** `openSdkAreaService.get(areaCode)`

**输入字段**

| 字段名 | 字段类型 | 解释 |
| --- | --- | --- |
| `areaCode` | 字符串 | 区域编号 |

**输出字段**

| 字段类型 | 解释 |
| --- | --- |
| [OpenSdkArea](../06-baseline/domain-models.md#domain-opensdkarea) | 区域对象 |
