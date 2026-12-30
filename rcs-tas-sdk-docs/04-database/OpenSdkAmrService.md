---
title: "OpenSdkAmrService(AMR配置表)"
section: "数据库查询"
type: category
source: "https://192.168.6.21/web/rcs/docs/sdk/#opensdkamrservice-amr配置表"
items: ["findByParam", "get", "findAll"]
tags: ["Amr", "Service", "AMR配置表"]
---

<a id="opensdkamrservice-amr配置表"></a>
# OpenSdkAmrService(AMR配置表)

> 分区: 数据库查询 · 条目: 3 · 原页锚点: `opensdkamrservice-amr配置表`

## 目录

| 条目 | 说明 |
| --- | --- |
| [`findByParam`](#findbyparam-19) | 条件查询AMR。 |
| [`get`](#get-1) | 根据编号获取AMR。 |
| [`findAll`](#findall) | 查询所有AMR。 |

<a id="findbyparam-19"></a>
## findByParam

条件查询AMR。

**sdk调用：** `openSdkAmrService.findByParam(param)`

**输入字段**

| 字段名 | 字段类型 | 解释 |
| --- | --- | --- |
| `param` | [OpenSdkAmrParam](../06-baseline/param.md#param-opensdkamrparam) | 条件参数 |

**输出字段**

| 字段类型 | 解释 |
| --- | --- |
| List&lt;[OpenSdkAmr](../06-baseline/domain-models.md#domain-opensdkamr)&gt; | AMR集合 |

<a id="get-1"></a>
## get

根据编号获取AMR。

**sdk调用：** `openSdkAmrService.get(amrCode)`

**输入字段**

| 字段名 | 字段类型 | 解释 |
| --- | --- | --- |
| `amrCode` | 字符串 | AMR编号 |

**输出字段**

| 字段类型 | 解释 |
| --- | --- |
| [OpenSdkAmr](../06-baseline/domain-models.md#domain-opensdkamr) | AMR对象 |

<a id="findall"></a>
## findAll

查询所有AMR。

**sdk调用：** `openSdkAmrService.findAll()` 无入参

**输出字段**

| 字段类型 | 解释 |
| --- | --- |
| List&lt;[OpenSdkAmr](../06-baseline/domain-models.md#domain-opensdkamr)&gt; | AMR集合 |
