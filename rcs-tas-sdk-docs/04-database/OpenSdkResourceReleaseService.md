---
title: "OpenSdkResourceReleaseService(资源释放表表)"
section: "数据库查询"
type: category
source: "https://192.168.6.21/web/rcs/docs/sdk/#opensdkresourcereleaseservice-资源释放表表"
items: ["findByParam", "get"]
tags: ["Resource", "Release", "Service", "资源释放表表"]
---

<a id="opensdkresourcereleaseservice-资源释放表表"></a>
# OpenSdkResourceReleaseService(资源释放表表)

> 分区: 数据库查询 · 条目: 2 · 原页锚点: `opensdkresourcereleaseservice-资源释放表表`

## 目录

| 条目 | 说明 |
| --- | --- |
| [`findByParam`](#findbyparam-59) | 条件查询资源释放。 |
| [`get`](#get-37) | 根据编号获取资源释放。 |

<a id="findbyparam-59"></a>
## findByParam

条件查询资源释放。

**sdk调用：** `openSdkResourceReleaseService.findByParam(param)`

**输入字段**

| 字段名 | 字段类型 | 解释 |
| --- | --- | --- |
| `param` | [OpenSdkResourceReleaseParam](../06-baseline/param.md#param-opensdkresourcereleaseparam) | 条件参数 |

**输出字段**

| 字段类型 | 解释 |
| --- | --- |
| List&lt;[OpenSdkResourceRelease](../06-baseline/domain-models.md#domain-opensdkresourcerelease)&gt; | 资源释放集合 |

<a id="get-37"></a>
## get

根据编号获取资源释放。

**sdk调用：** `openSdkResourceReleaseService.get(resourceReleaseCode)`

**输入字段**

| 字段名 | 字段类型 | 解释 |
| --- | --- | --- |
| `resourceReleaseCode` | 字符串 | 资源释放编号 |

**输出字段**

| 字段类型 | 解释 |
| --- | --- |
| [OpenSdkResourceRelease](../06-baseline/domain-models.md#domain-opensdkresourcerelease) | 资源释放 |
