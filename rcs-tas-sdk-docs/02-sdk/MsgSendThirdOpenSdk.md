---
title: "MsgSendThirdOpenSdk(发送其他消息SDK)"
section: "SDK"
type: category
source: "https://192.168.6.21/web/rcs/docs/sdk/#msgsendthirdopensdk-发送其他消息sdk"
items: ["findByParam"]
tags: ["Msg", "Send", "Third", "Open", "Sdk", "发送其他消息SDK"]
---

<a id="msgsendthirdopensdk-发送其他消息sdk"></a>
# MsgSendThirdOpenSdk(发送其他消息SDK)

> 分区: SDK · 条目: 1 · 原页锚点: `msgsendthirdopensdk-发送其他消息sdk`

## 目录

| 条目 | 说明 |
| --- | --- |
| [`findByParam`](#findbyparam-16) | 条件查询发送其他消息。 |

<a id="findbyparam-16"></a>
## findByParam

条件查询发送其他消息。

**sdk调用：** `msgSendThirdOpenSdk.findByParam(param)`

**输入字段**

| 字段名 | 字段类型 | 解释 |
| --- | --- | --- |
| `param` | [OpenSdkMsgSendThirdModelParam](../07-native/param.md#model-param-opensdkmsgsendthirdmodelparam) | 条件参数 |

**输出字段**

| 字段类型 | 解释 |
| --- | --- |
| List&lt;[OpenSdkMsgSendThirdDTO](../07-native/dto.md#model-dto-opensdkmsgsendthirddto)&gt; | 发送其他消息集合 |
