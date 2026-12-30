---
title: "OpenSdkSlotGbtApi(储位相关接口)"
section: "业务API"
type: category
source: "https://192.168.6.21/web/rcs/docs/sdk/#opensdkslotgbtapi-储位相关接口"
items: ["bind", "lock", "lockBin", "clearStack"]
tags: ["Slot", "Gbt", "Api", "储位相关接口"]
---

<a id="opensdkslotgbtapi-储位相关接口"></a>
# OpenSdkSlotGbtApi(储位相关接口)

> 分区: 业务API · 条目: 4 · 原页锚点: `opensdkslotgbtapi-储位相关接口`

## 目录

| 条目 | 说明 |
| --- | --- |
| [`bind`](#bind-2) | 站点/仓位绑定。 |
| [`lock`](#lock-1) | 站点禁用与启用接口。 |
| [`lockBin`](#lockbin) | 仓位锁定。 |
| [`clearStack`](#clearstack) | 清堆操作。 |

<a id="bind-2"></a>
## bind

站点/仓位绑定。

**sdk调用：** `openSdkSlotGbtApi.bind(bindParam, header)`

**输入字段**

| 字段名 | 字段类型 | 解释 |
| --- | --- | --- |
| `bindParam` | [OpenSdkSlotBindParam](../06-baseline/param.md#param-opensdkslotbindparam) | 绑定参数 |
| `header` | Map&lt;String,String&gt; | 请求头 |

**输出字段**

| 字段类型 | 解释 |
| --- | --- |
| [OpenSdkBaseResult](../06-baseline/result.md#result-opensdkbaseresult) | 绑定结果 |

**示例**

```java
// 省略全部的import

// 参数
OpenSdkSlotBindParam bindParam = new OpenSdkSlotBindParam();

// 存储对象种类类型：SITE 站点 / BIN 仓位
bindParam.setSlotCategory("SITE");
// 与 slotCategory 对应的编号
bindParam.setSlotCode("0525089AA0034099");
// 绑定解绑的变更：BIND 绑定 / UNBIND 解绑 / UNION_BIND / UNION_UNBIND
bindParam.setInvoke("UNBIND");
// 自定义扩展字段
bindParam.setExtra(new OpenSdkExtra());
// 接口会对请求头做校验，必加
Map<String, String> header = new HashMap<>()
header.put("X-lr-request-id", OpenSdkUuidUtil.generateUuid())
// 调用
OpenSdkBaseResult res = openSdkSlotGbtApi.bind(bindParam, header)

res
```

<a id="lock-1"></a>
## lock

站点禁用与启用接口。

**sdk调用：** `openSdkSlotGbtApi.lock(lockParam, header)`

**输入字段**

| 字段名 | 字段类型 | 解释 |
| --- | --- | --- |
| `lockParam` | [OpenSdkSiteLockParam](../06-baseline/param.md#param-opensdksitelockparam) | 站点锁定参数 |
| `header` | Map&lt;String,String&gt; | 请求头 |

**输出字段**

| 字段类型 | 解释 |
| --- | --- |
| [OpenSdkBaseResult](../06-baseline/result.md#result-opensdkbaseresult) | 操作结果 |

**示例**

```java
// 省略全部的import

// 参数
OpenSdkSiteLockParam lockParam = new OpenSdkSiteLockParam();
// 站点编号
lockParam.setSiteCode("0525089AA0034099");
// 站点禁用启用的变更：LOCK 禁用 / UNLOCK 启用
lockParam.setInvoke("LOCK");
// 自定义扩展字段
lockParam.setExtra(new OpenSdkExtra());
// 接口会对请求头做校验，必加
Map<String, String> header = new HashMap<>()
header.put("X-lr-request-id", OpenSdkUuidUtil.generateUuid())
// 调用
OpenSdkBaseResult res = openSdkSlotGbtApi.lock(lockParam, header)

res
```

<a id="lockbin"></a>
## lockBin

仓位锁定。

**sdk调用：** `openSdkSlotGbtApi.lockBin(binLockparam, header)`

**输入字段**

| 字段名 | 字段类型 | 解释 |
| --- | --- | --- |
| `binLockparam` | [OpenSdkBinLockParam](../06-baseline/param.md#param-opensdkbinlockparam) | 仓位锁定参数 |
| `header` | Map&lt;String,String&gt; | 请求头 |

**输出字段**

| 字段类型 | 解释 |
| --- | --- |
| [OpenSdkBaseResult](../06-baseline/result.md#result-opensdkbaseresult) | 操作结果 |

**示例**

```java
// 省略全部的import

// 参数
OpenSdkBinLockParam binLockparam = new OpenSdkBinLockParam();

// 仓位信息列表
OpenSdkBinLockParam.StgBinInfo data = new OpenSdkBinLockParam.StgBinInfo();
// 仓位编号
data.setStgBinCode("A1001A00011");
// 操作类型：1 冻结仓位 / 0 解冻仓位
data.setAction("1");
binLockparam.setData(Collections.singletonList(data));
// 接口会对请求头做校验，必加
Map<String, String> header = new HashMap<>()
header.put("X-lr-request-id", OpenSdkUuidUtil.generateUuid())
// 调用
OpenSdkBaseResult res = openSdkSlotGbtApi.lockBin(binLockparam, header)

res
```

<a id="clearstack"></a>
## clearStack

清堆操作。

**sdk调用：** `openSdkSlotGbtApi.clearStack(param, header)`

**输入字段**

| 字段名 | 字段类型 | 解释 |
| --- | --- | --- |
| `param` | [OpenSdkClearStackParam](../06-baseline/param.md#param-opensdkclearstackparam) | 清堆参数 |
| `header` | Map&lt;String,String&gt; | 请求头 |

**输出字段**

| 字段类型 | 解释 |
| --- | --- |
| [OpenSdkBaseResult](../06-baseline/result.md#result-opensdkbaseresult) | 操作结果 |

**示例**

```java
// 省略全部的import

// 参数
OpenSdkClearStackParam param = new OpenSdkClearStackParam();
// 巷道编号
param.setStackCodes("1");
// 接口会对请求头做校验，必加
Map<String, String> header = new HashMap<>()
header.put("X-lr-request-id", OpenSdkUuidUtil.generateUuid())
// 调用
OpenSdkBaseResult res = openSdkSlotGbtApi.clearStack(param, header)

res
```
