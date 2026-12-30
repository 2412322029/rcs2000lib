---
title: "OpenSdkMsgSendThirdService(发送其他消息处理表)"
section: "数据库查询"
type: category
source: "https://192.168.6.21/web/rcs/docs/sdk/#opensdkmsgsendthirdservice-发送其他消息处理表"
items: ["findByParam", "get"]
tags: ["Msg", "Send", "Third", "Service", "发送其他消息处理表"]
---

<a id="opensdkmsgsendthirdservice-发送其他消息处理表"></a>
# OpenSdkMsgSendThirdService(发送其他消息处理表)

> 分区: 数据库查询 · 条目: 2 · 原页锚点: `opensdkmsgsendthirdservice-发送其他消息处理表`

## 目录

| 条目 | 说明 |
| --- | --- |
| [`findByParam`](#findbyparam-57) | 条件查询发送第三方消息。 |
| [`get`](#get-35) | 根据编号获取发送第三方消息。 |

<a id="findbyparam-57"></a>
## findByParam

条件查询发送第三方消息。

**sdk调用：** `openSdkMsgSendThirdService.findByParam(sendThirdParam)`

**输入字段**

| 字段名 | 字段类型 | 解释 |
| --- | --- | --- |
| `sendThirdParam` | [OpenSdkMsgSendThirdParam](../06-baseline/param.md#param-opensdkmsgsendthirdparam) | 条件参数 |

**输出字段**

| 字段类型 | 解释 |
| --- | --- |
| List&lt;[OpenSdkMsgSendThird](../06-baseline/domain-models.md#domain-opensdkmsgsendthird)&gt; | 消息集合 |

<a id="get-35"></a>
## get

根据编号获取发送第三方消息。

**sdk调用：** `openSdkMsgSendThirdService.get(reqCode)`

**输入字段**

| 字段名 | 字段类型 | 解释 |
| --- | --- | --- |
| `reqCode` | 字符串 | 请求编号 |

**输出字段**

| 字段类型 | 解释 |
| --- | --- |
| [OpenSdkMsgSendThird](../06-baseline/domain-models.md#domain-opensdkmsgsendthird) | 发送消息 |
