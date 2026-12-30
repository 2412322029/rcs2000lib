---
title: "OpenSdkResourceApplyService(资源申请表)"
section: "数据库查询"
type: category
source: "https://192.168.6.21/web/rcs/docs/sdk/#opensdkresourceapplyservice-资源申请表"
items: ["findByParam", "get"]
tags: ["Resource", "Apply", "Service", "资源申请表"]
---

<a id="opensdkresourceapplyservice-资源申请表"></a>
# OpenSdkResourceApplyService(资源申请表)

> 分区: 数据库查询 · 条目: 2 · 原页锚点: `opensdkresourceapplyservice-资源申请表`

## 目录

| 条目 | 说明 |
| --- | --- |
| [`findByParam`](#findbyparam-58) | 条件查询资源申请。 |
| [`get`](#get-36) | 根据编号获取资源申请。 |

<a id="findbyparam-58"></a>
## findByParam

条件查询资源申请。

**sdk调用：** `openSdkResourceApplyService.findByParam(resourceApplyParam)`

**输入字段**

| 字段名 | 字段类型 | 解释 |
| --- | --- | --- |
| `resourceApplyParam` | [OpenSdkResourceApplyParam](../06-baseline/param.md#param-opensdkresourceapplyparam) | 条件参数 |

**输出字段**

| 字段类型 | 解释 |
| --- | --- |
| List&lt;[OpenSdkResourceApply](../06-baseline/domain-models.md#domain-opensdkresourceapply)&gt; | 资源申请集合 |

<a id="get-36"></a>
## get

根据编号获取资源申请。

**sdk调用：** `openSdkResourceApplyService.get(resourceApplyCode)`

**输入字段**

| 字段名 | 字段类型 | 解释 |
| --- | --- | --- |
| `resourceApplyCode` | 字符串 | 资源申请编号 |

**输出字段**

| 字段类型 | 解释 |
| --- | --- |
| [OpenSdkResourceApply](../06-baseline/domain-models.md#domain-opensdkresourceapply) | 资源申请 |
