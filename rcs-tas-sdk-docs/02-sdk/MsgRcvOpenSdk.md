---
title: "MsgRcvOpenSdk(接收RCS消息SDK)"
section: "SDK"
type: category
source: "https://192.168.6.21/web/rcs/docs/sdk/#msgrcvopensdk-接收rcs消息sdk"
items: ["findByParam"]
tags: ["Msg", "Rcv", "Open", "Sdk", "接收RCS消息SDK"]
---

<a id="msgrcvopensdk-接收rcs消息sdk"></a>
# MsgRcvOpenSdk(接收RCS消息SDK)

> 分区: SDK · 条目: 1 · 原页锚点: `msgrcvopensdk-接收rcs消息sdk`

## 目录

| 条目 | 说明 |
| --- | --- |
| [`findByParam`](#findbyparam-13) | 条件查询接收RCS消息。 |

<a id="findbyparam-13"></a>
## findByParam

条件查询接收RCS消息。

**sdk调用：** `msgRcvOpenSdk.findByParam(param)`

**输入字段**

| 字段名 | 字段类型 | 解释 |
| --- | --- | --- |
| `param` | [OpenSdkMsgRcvModelParam](../07-native/param.md#model-param-opensdkmsgrcvmodelparam) | 条件参数 |

**输出字段**

| 字段类型 | 解释 |
| --- | --- |
| List&lt;[OpenSdkMsgRcvDTO](../07-native/dto.md#model-dto-opensdkmsgrcvdto)&gt; | 接收RCS消息集合 |
