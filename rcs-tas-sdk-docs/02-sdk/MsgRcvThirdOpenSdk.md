---
title: "MsgRcvThirdOpenSdk(接收其他消息SDK)"
section: "SDK"
type: category
source: "https://192.168.6.21/web/rcs/docs/sdk/#msgrcvthirdopensdk-接收其他消息sdk"
items: ["findByParam"]
tags: ["Msg", "Rcv", "Third", "Open", "Sdk", "接收其他消息SDK"]
---

<a id="msgrcvthirdopensdk-接收其他消息sdk"></a>
# MsgRcvThirdOpenSdk(接收其他消息SDK)

> 分区: SDK · 条目: 1 · 原页锚点: `msgrcvthirdopensdk-接收其他消息sdk`

## 目录

| 条目 | 说明 |
| --- | --- |
| [`findByParam`](#findbyparam-14) | 条件查询接收其他消息。 |

<a id="findbyparam-14"></a>
## findByParam

条件查询接收其他消息。

**sdk调用：** `msgRcvThirdOpenSdk.findByParam(param)`

**输入字段**

| 字段名 | 字段类型 | 解释 |
| --- | --- | --- |
| `param` | [OpenSdkMsgRcvThirdModelParam](../07-native/param.md#model-param-opensdkmsgrcvthirdmodelparam) | 条件参数 |

**输出字段**

| 字段类型 | 解释 |
| --- | --- |
| List&lt;[OpenSdkMsgRcvThirdDTO](../07-native/dto.md#model-dto-opensdkmsgrcvthirddto)&gt; | 接收其他消息集合 |
