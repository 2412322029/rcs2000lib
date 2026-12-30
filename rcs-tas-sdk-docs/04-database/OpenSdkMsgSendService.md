---
title: "OpenSdkMsgSendService(发送RCS消息处理表)"
section: "数据库查询"
type: category
source: "https://192.168.6.21/web/rcs/docs/sdk/#opensdkmsgsendservice-发送rcs消息处理表"
items: ["findByParam", "get"]
tags: ["Msg", "Send", "Service", "发送RCS消息处理表"]
---

<a id="opensdkmsgsendservice-发送rcs消息处理表"></a>
# OpenSdkMsgSendService(发送RCS消息处理表)

> 分区: 数据库查询 · 条目: 2 · 原页锚点: `opensdkmsgsendservice-发送rcs消息处理表`

## 目录

| 条目 | 说明 |
| --- | --- |
| [`findByParam`](#findbyparam-56) | 条件查询发送RCS消息。 |
| [`get`](#get-34) | 根据编号获取发送消息。 |

<a id="findbyparam-56"></a>
## findByParam

条件查询发送RCS消息。

**sdk调用：** `openSdkMsgSendService.findByParam(msgSendParam)`

**输入字段**

| 字段名 | 字段类型 | 解释 |
| --- | --- | --- |
| `msgSendParam` | [OpenSdkMsgSendParam](../06-baseline/param.md#param-opensdkmsgsendparam) | 条件参数 |

**输出字段**

| 字段类型 | 解释 |
| --- | --- |
| List&lt;[OpenSdkMsgSend](../06-baseline/domain-models.md#domain-opensdkmsgsend)&gt; | 消息集合 |

<a id="get-34"></a>
## get

根据编号获取发送消息。

**sdk调用：** `openSdkMsgSendService.get(reqCode)`

**输入字段**

| 字段名 | 字段类型 | 解释 |
| --- | --- | --- |
| `reqCode` | 字符串 | 请求编号 |

**输出字段**

| 字段类型 | 解释 |
| --- | --- |
| [OpenSdkMsgSend](../06-baseline/domain-models.md#domain-opensdkmsgsend) | 发送消息 |
