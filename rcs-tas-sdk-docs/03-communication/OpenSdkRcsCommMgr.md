---
title: "OpenSdkRcsCommMgr(RCS通信)"
section: "通信"
type: category
source: "https://192.168.6.21/web/rcs/docs/sdk/#opensdkrcscommmgr-rcs通信"
items: ["invokeRcs(基础)", "invokeRcs(带traceId)", "invokeRcs(指定服务)"]
tags: ["Rcs", "Comm", "Mgr", "RCS通信"]
---

<a id="opensdkrcscommmgr-rcs通信"></a>
# OpenSdkRcsCommMgr(RCS通信)

> 分区: 通信 · 条目: 3 · 原页锚点: `opensdkrcscommmgr-rcs通信`

## 目录

| 条目 | 说明 |
| --- | --- |
| [`invokeRcs(基础)`](#invokercs-基础) | 向RCS发送消息。 |
| [`invokeRcs(带traceId)`](#invokercs-带traceid) |  |
| [`invokeRcs(指定服务)`](#invokercs-指定服务) |  |

<a id="invokercs-基础"></a>
## invokeRcs(基础)

向RCS发送消息。

**sdk调用：** `openSdkRcsCommMgr.invokeRcs(mapCode, msg)`

**输入字段**

| 字段名 | 字段类型 | 解释 |
| --- | --- | --- |
| `mapCode` | 字符串 | 地图编号 |
| `msg` | 字符串 | 消息体 |

**输出字段**

| 字段类型 | 解释 |
| --- | --- |
| [OpenSdkApiMsg](../05-utils/OpenSdkHttpUtil.md#utils-opensdkhttputil-object) | RCS返回消息 |

<a id="invokercs-带traceid"></a>
## invokeRcs(带traceId)

**sdk调用：** `openSdkRcsCommMgr.invokeRcs(mapCode, msg, methodName, traceId)`

**输入字段**

| 字段名 | 字段类型 | 解释 |
| --- | --- | --- |
| `mapCode` | 字符串 | 地图编号 |
| `msg` | 字符串 | 消息体 |
| `methodName` | 字符串 | 方法名 |
| `traceId` | 字符串 | 追踪ID |

**输出字段**

| 字段类型 | 解释 |
| --- | --- |
| [OpenSdkApiMsg](../05-utils/OpenSdkHttpUtil.md#utils-opensdkhttputil-object) | RCS返回消息 |

<a id="invokercs-指定服务"></a>
## invokeRcs(指定服务)

**sdk调用：** `openSdkRcsCommMgr.invokeRcs(server, msg, url, traceId)`

**输入字段**

| 字段名 | 字段类型 | 解释 |
| --- | --- | --- |
| `server` | [OpenSdkServer](../06-baseline/domain-models.md#domain-opensdkserver) | 服务对象 |
| `msg` | 字符串 | 消息体 |
| `url` | 字符串 | 请求路径 |
| `traceId` | 字符串 | 追踪ID |

**输出字段**

| 字段类型 | 解释 |
| --- | --- |
| [OpenSdkApiMsg](../05-utils/OpenSdkHttpUtil.md#utils-opensdkhttputil-object) | RCS返回消息 |
