---
title: "OpenSdkMsgRcvThirdService(接收其他消息处理表)"
section: "数据库查询"
type: category
source: "https://192.168.6.21/web/rcs/docs/sdk/#opensdkmsgrcvthirdservice-接收其他消息处理表"
items: ["findByParam", "get"]
tags: ["Msg", "Rcv", "Third", "Service", "接收其他消息处理表"]
---

<a id="opensdkmsgrcvthirdservice-接收其他消息处理表"></a>
# OpenSdkMsgRcvThirdService(接收其他消息处理表)

> 分区: 数据库查询 · 条目: 2 · 原页锚点: `opensdkmsgrcvthirdservice-接收其他消息处理表`

## 目录

| 条目 | 说明 |
| --- | --- |
| [`findByParam`](#findbyparam-55) | 条件查询接收第三方消息。 |
| [`get`](#get-33) | 根据编号获取接收第三方消息。 |

<a id="findbyparam-55"></a>
## findByParam

条件查询接收第三方消息。

**sdk调用：** `openSdkMsgRcvThirdService.findByParam(msgRcvThirdParam)`

**输入字段**

| 字段名 | 字段类型 | 解释 |
| --- | --- | --- |
| `msgRcvThirdParam` | [OpenSdkMsgRcvThirdParam](../06-baseline/param.md#param-opensdkmsgrcvthirdparam) | 条件参数 |

**输出字段**

| 字段类型 | 解释 |
| --- | --- |
| List&lt;[OpenSdkMsgRcvThird](../06-baseline/domain-models.md#domain-opensdkmsgrcvthird)&gt; | 消息集合 |

<a id="get-33"></a>
## get

根据编号获取接收第三方消息。

**sdk调用：** `openSdkMsgRcvThirdService.get(reqCode)`

**输入字段**

| 字段名 | 字段类型 | 解释 |
| --- | --- | --- |
| `reqCode` | 字符串 | 请求编号 |

**输出字段**

| 字段类型 | 解释 |
| --- | --- |
| [OpenSdkMsgRcvThird](../06-baseline/domain-models.md#domain-opensdkmsgrcvthird) | 接收消息 |
