---
title: "MsgSendOpenSdk(发送RCS消息SDK)"
section: "SDK"
type: category
source: "https://192.168.6.21/web/rcs/docs/sdk/#msgsendopensdk-发送rcs消息sdk"
items: ["findByParam"]
tags: ["Msg", "Send", "Open", "Sdk", "发送RCS消息SDK"]
---

<a id="msgsendopensdk-发送rcs消息sdk"></a>
# MsgSendOpenSdk(发送RCS消息SDK)

> 分区: SDK · 条目: 1 · 原页锚点: `msgsendopensdk-发送rcs消息sdk`

## 目录

| 条目 | 说明 |
| --- | --- |
| [`findByParam`](#findbyparam-15) | 条件查询发送RCS消息。 |

<a id="findbyparam-15"></a>
## findByParam

条件查询发送RCS消息。

**sdk调用：** `msgSendOpenSdk.findByParam(param)`

**输入字段**

| 字段名 | 字段类型 | 解释 |
| --- | --- | --- |
| `param` | [OpenSdkMsgSendModelParam](../07-native/param.md#model-param-opensdkmsgsendmodelparam) | 条件参数 |

**输出字段**

| 字段类型 | 解释 |
| --- | --- |
| List&lt;[OpenSdkMsgSendDTO](../07-native/dto.md#model-dto-opensdkmsgsenddto)&gt; | 发送RCS消息集合 |
