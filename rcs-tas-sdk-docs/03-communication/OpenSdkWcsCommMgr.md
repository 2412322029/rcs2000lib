---
title: "OpenSdkWcsCommMgr(WCS通信)"
section: "通信"
type: category
source: "https://192.168.6.21/web/rcs/docs/sdk/#opensdkwcscommmgr-wcs通信"
items: ["sendMsg(指定服务对象)", "sendMsg(服务编号)"]
tags: ["Wcs", "Comm", "Mgr", "WCS通信"]
---

<a id="opensdkwcscommmgr-wcs通信"></a>
# OpenSdkWcsCommMgr(WCS通信)

> 分区: 通信 · 条目: 2 · 原页锚点: `opensdkwcscommmgr-wcs通信`

## 目录

| 条目 | 说明 |
| --- | --- |
| [`sendMsg(指定服务对象)`](#sendmsg-指定服务对象) |  |
| [`sendMsg(服务编号)`](#sendmsg-服务编号) |  |

<a id="sendmsg-指定服务对象"></a>
## sendMsg(指定服务对象)

**sdk调用：** `openSdkWcsCommMgr.sendMsg(server, msg, methodName, repeatSend)`

**输入字段**

| 字段名 | 字段类型 | 解释 |
| --- | --- | --- |
| `server` | [OpenSdkServer](../06-baseline/domain-models.md#domain-opensdkserver) | 服务对象 |
| `msg` | 字符串 | 消息体 |
| `methodName` | 字符串 | 方法名 |
| `repeatSend` | 布尔值 | 是否重复发送 |

**输出字段**

| 字段类型 | 解释 |
| --- | --- |
| String | 返回结果 |

<a id="sendmsg-服务编号"></a>
## sendMsg(服务编号)

**sdk调用：** `openSdkWcsCommMgr.sendMsg(serverCode, msg, methodName, repeatSend)`

**输入字段**

| 字段名 | 字段类型 | 解释 |
| --- | --- | --- |
| `serverCode` | 字符串 | 服务编号 |
| `msg` | 字符串 | 消息体 |
| `methodName` | 字符串 | 方法名 |
| `repeatSend` | 布尔值 | 是否重复发送 |

**输出字段**

| 字段类型 | 解释 |
| --- | --- |
| String | 返回结果 |
