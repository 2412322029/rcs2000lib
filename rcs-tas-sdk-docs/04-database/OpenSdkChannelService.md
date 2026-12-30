---
title: "OpenSdkChannelService(通道表)"
section: "数据库查询"
type: category
source: "https://192.168.6.21/web/rcs/docs/sdk/#opensdkchannelservice-通道表"
items: ["findByParam", "get"]
tags: ["Channel", "Service", "通道表"]
---

<a id="opensdkchannelservice-通道表"></a>
# OpenSdkChannelService(通道表)

> 分区: 数据库查询 · 条目: 2 · 原页锚点: `opensdkchannelservice-通道表`

## 目录

| 条目 | 说明 |
| --- | --- |
| [`findByParam`](#findbyparam-31) | 条件查询通道。 |
| [`get`](#get-12) | 根据编号获取通道。 |

<a id="findbyparam-31"></a>
## findByParam

条件查询通道。

**sdk调用：** `openSdkChannelService.findByParam(param)`

**输入字段**

| 字段名 | 字段类型 | 解释 |
| --- | --- | --- |
| `param` | [OpenSdkChannelParam](../06-baseline/param.md#param-opensdkchannelparam) | 条件参数 |

**输出字段**

| 字段类型 | 解释 |
| --- | --- |
| List&lt;[OpenSdkChannel](../06-baseline/domain-models.md#domain-opensdkchannel)&gt; | 通道集合 |

<a id="get-12"></a>
## get

根据编号获取通道。

**sdk调用：** `openSdkChannelService.get(code)`

**输入字段**

| 字段名 | 字段类型 | 解释 |
| --- | --- | --- |
| `code` | 字符串 | 通道编号 |

**输出字段**

| 字段类型 | 解释 |
| --- | --- |
| [OpenSdkChannel](../06-baseline/domain-models.md#domain-opensdkchannel) | 通道对象 |
