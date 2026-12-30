---
title: "OpenSdkZoneGbtApi(区域控制相关接口)"
section: "业务API"
type: category
source: "https://192.168.6.21/web/rcs/docs/sdk/#opensdkzonegbtapi-区域控制相关接口"
items: ["pause", "homing", "banish", "blockade"]
tags: ["Zone", "Gbt", "Api", "区域控制相关接口"]
---

<a id="opensdkzonegbtapi-区域控制相关接口"></a>
# OpenSdkZoneGbtApi(区域控制相关接口)

> 分区: 业务API · 条目: 4 · 原页锚点: `opensdkzonegbtapi-区域控制相关接口`

## 目录

| 条目 | 说明 |
| --- | --- |
| [`pause`](#pause) | 按区域暂停与恢复机器人接口。 |
| [`homing`](#homing) | 机器人归巢接口。 |
| [`banish`](#banish) | 机器人驱离接口。 |
| [`blockade`](#blockade) | 按区域封锁接口。 |

<a id="pause"></a>
## pause

按区域暂停与恢复机器人接口。

**sdk调用：** `openSdkZoneGbtApi.pause(pauseParam, header)`

**输入字段**

| 字段名 | 字段类型 | 解释 |
| --- | --- | --- |
| `pauseParam` | [OpenSdkPauseParam](../06-baseline/param.md#param-opensdkpauseparam) | 暂停参数 |
| `header` | Map&lt;String,String&gt; | 请求头 |

**输出字段**

| 字段类型 | 解释 |
| --- | --- |
| [OpenSdkPauseResult](../06-baseline/result.md#result-opensdkpauseresult) | 暂停结果 |

**示例**

```java
// 省略全部的import

// 参数
OpenSdkPauseParam pauseParam = new OpenSdkPauseParam();
// 区域编号
pauseParam.setZoneCode("3C1");
// 固定枚举值：FREEZE 运行急停 / RUN 恢复 / CHASSIS_PAUSE 仅暂停底盘
pauseParam.setInvoke("FREEZE");

// 自定义扩展字段（内嵌 Extra，可带 values Map）
OpenSdkPauseParam.Extra extra = new OpenSdkPauseParam.Extra();
extra.setValues(new HashMap<>());
pauseParam.setExtra(extra);
// 接口会对请求头做校验，必加
Map<String, String> header = new HashMap<>()
header.put("X-lr-request-id", OpenSdkUuidUtil.generateUuid())
// 调用
OpenSdkPauseResult res = openSdkZoneGbtApi.pause(pauseParam, header)

res
```

<a id="homing"></a>
## homing

机器人归巢接口。

**sdk调用：** `openSdkZoneGbtApi.homing(param, header)`

**输入字段**

| 字段名 | 字段类型 | 解释 |
| --- | --- | --- |
| `param` | [OpenSdkHomingParam](../06-baseline/param.md#param-opensdkhomingparam) | 归巢参数 |
| `header` | Map&lt;String,String&gt; | 请求头 |

**输出字段**

| 字段类型 | 解释 |
| --- | --- |
| [OpenSdkHomingResult](../06-baseline/result.md#result-opensdkhomingresult) | 归巢结果 |

**示例**

```java
// 省略全部的import

// 参数
OpenSdkHomingParam homingParam = new OpenSdkHomingParam();
// 区域编号（临时编号）
homingParam.setZoneCode("3C1");
// 固定枚举值：YES 归巢后关机 / NO 归巢后不关机
homingParam.setAutoShutdown("YES");
// 接口会对请求头做校验，必加
Map<String, String> header = new HashMap<>()
header.put("X-lr-request-id", OpenSdkUuidUtil.generateUuid())
// 调用
OpenSdkHomingResult res = openSdkZoneGbtApi.homing(param, header)

res
```

<a id="banish"></a>
## banish

机器人驱离接口。

**sdk调用：** `openSdkZoneGbtApi.banish(banishParam, header)`

**输入字段**

| 字段名 | 字段类型 | 解释 |
| --- | --- | --- |
| `banishParam` | [OpenSdkBanishParam](../06-baseline/param.md#param-opensdkbanishparam) | 驱离参数 |
| `header` | Map&lt;String,String&gt; | 请求头 |

**输出字段**

| 字段类型 | 解释 |
| --- | --- |
| [OpenSdkBanishResult](../06-baseline/result.md#result-opensdkbanishresult) | 驱离结果 |

**示例**

```java
// 省略全部的import

// 参数
OpenSdkBanishParam banishParam = new OpenSdkBanishParam();
// 区域编号（临时编号）
banishParam.setZoneCode("3C1");
// 固定枚举值：BANISH 驱离 / RUN 恢复
banishParam.setInvoke("BANISH");
// 接口会对请求头做校验，必加
Map<String, String> header = new HashMap<>()
header.put("X-lr-request-id", OpenSdkUuidUtil.generateUuid())
// 调用
OpenSdkBanishResult res = openSdkZoneGbtApi.banish(banishParam, header)

res
```

<a id="blockade"></a>
## blockade

按区域封锁接口。

**sdk调用：** `openSdkZoneGbtApi.blockade(blockedParam, header)`

**输入字段**

| 字段名 | 字段类型 | 解释 |
| --- | --- | --- |
| `blockedParam` | [OpenSdkBlockadeParam](../06-baseline/param.md#param-opensdkblockadeparam) | 封锁参数 |
| `header` | Map&lt;String,String&gt; | 请求头 |

**输出字段**

| 字段类型 | 解释 |
| --- | --- |
| [OpenSdkBlockadeResult](../06-baseline/result.md#result-opensdkblockaderesult) | 封锁结果 |

**示例**

```java
// 省略全部的import

// 参数
OpenSdkBlockadeParam blockedParam = new OpenSdkBlockadeParam();
// 区域编号
blockedParam.setZoneCode("3C1");
// 固定枚举值：BLOCKADE 封锁 / OPENUP 解除封锁
blockedParam.setInvoke("BLOCKADE");

// 自定义扩展字段（内嵌 Extra，可带 values Map）
OpenSdkBlockadeParam.Extra extra = new OpenSdkBlockadeParam.Extra();
extra.setValues(new HashMap<>());
blockedParam.setExtra(extra);
// 接口会对请求头做校验，必加
Map<String, String> header = new HashMap<>()
header.put("X-lr-request-id", OpenSdkUuidUtil.generateUuid())
// 调用
OpenSdkBlockadeResult res = openSdkZoneGbtApi.blockade(blockedParam, header)

res
```
