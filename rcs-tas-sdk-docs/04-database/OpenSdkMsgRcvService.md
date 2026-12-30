---
title: "OpenSdkMsgRcvService(接收RCS消息处理表)"
section: "数据库查询"
type: category
source: "https://192.168.6.21/web/rcs/docs/sdk/#opensdkmsgrcvservice-接收rcs消息处理表"
items: ["findByParam", "get"]
tags: ["Msg", "Rcv", "Service", "接收RCS消息处理表"]
---

<a id="opensdkmsgrcvservice-接收rcs消息处理表"></a>
# OpenSdkMsgRcvService(接收RCS消息处理表)

> 分区: 数据库查询 · 条目: 2 · 原页锚点: `opensdkmsgrcvservice-接收rcs消息处理表`

## 目录

| 条目 | 说明 |
| --- | --- |
| [`findByParam`](#findbyparam-54) | 条件查询接收RCS消息。 |
| [`get`](#get-32) | 根据编号获取接收消息。 |

<a id="findbyparam-54"></a>
## findByParam

条件查询接收RCS消息。

**sdk调用：** `openSdkMsgRcvService.findByParam(msgRcvParam)`

**输入字段**

| 字段名 | 字段类型 | 解释 |
| --- | --- | --- |
| `msgRcvParam` | [OpenSdkMsgRcvParam](../06-baseline/param.md#param-opensdkmsgrcvparam) | 条件参数 |

**输出字段**

| 字段类型 | 解释 |
| --- | --- |
| List&lt;[OpenSdkMsgRcv](../06-baseline/domain-models.md#domain-opensdkmsgrcv)&gt; | 消息集合 |

<a id="get-32"></a>
## get

根据编号获取接收消息。

**sdk调用：** `openSdkMsgRcvService.get(reqCode)`

**输入字段**

| 字段名 | 字段类型 | 解释 |
| --- | --- | --- |
| `reqCode` | 字符串 | 请求编号 |

**输出字段**

| 字段类型 | 解释 |
| --- | --- |
| [OpenSdkMsgRcv](../06-baseline/domain-models.md#domain-opensdkmsgrcv) | 接收消息 |
