---
title: "OpenSdkCarrierGbtApi(载具相关接口)"
section: "业务API"
type: category
source: "https://192.168.6.21/web/rcs/docs/sdk/#opensdkcarriergbtapi-载具相关接口"
items: ["bind", "unbind", "lock"]
tags: ["Carrier", "Gbt", "Api", "载具相关接口"]
---

<a id="opensdkcarriergbtapi-载具相关接口"></a>
# OpenSdkCarrierGbtApi(载具相关接口)

> 分区: 业务API · 条目: 3 · 原页锚点: `opensdkcarriergbtapi-载具相关接口`

## 目录

| 条目 | 说明 |
| --- | --- |
| [`bind`](#bind) | 载具绑定。 |
| [`unbind`](#unbind) | 载具解绑。 |
| [`lock`](#lock) | 载具禁用与启用接口。 |

<a id="bind"></a>
## bind

载具绑定。

**sdk调用：** `openSdkCarrierGbtApi.bind(bindParam, header)`

**输入字段**

| 字段名 | 字段类型 | 解释 |
| --- | --- | --- |
| `bindParam` | [OpenSdkCarrierBindParam](../06-baseline/param.md#param-opensdkcarrierbindparam) | 绑定参数 |
| `header` | Map&lt;String,String&gt; | 请求头 |

**输出字段**

| 字段类型 | 解释 |
| --- | --- |
| [OpenSdkBaseResult](../06-baseline/result.md#result-opensdkbaseresult) | 绑定结果 |

**示例**

```java
// 省略全部的import

// 参数
OpenSdkCarrierBindParam	bindParam = new OpenSdkCarrierBindParam()
bindParam.setCarrierCode("p-1")
bindParam.setSiteCode("12354AA12312")
// 接口会对请求头做校验，必加
Map<String, String> header = new HashMap<>()
header.put("X-lr-request-id", OpenSdkUuidUtil.generateUuid())
// 调用
OpenSdkBaseResult res = openSdkCarrierGbtApi.bind(bindParam, header)

res
```

<a id="unbind"></a>
## unbind

载具解绑。

**sdk调用：** `openSdkCarrierGbtApi.unbind(unBindParam, header)`

**输入字段**

| 字段名 | 字段类型 | 解释 |
| --- | --- | --- |
| `unBindParam` | [OpenSdkCarrierUnBindParam](../06-baseline/param.md#param-opensdkcarrierunbindparam) | 解绑参数 |
| `header` | Map&lt;String,String&gt; | 请求头 |

**输出字段**

| 字段类型 | 解释 |
| --- | --- |
| [OpenSdkBaseResult](../06-baseline/result.md#result-opensdkbaseresult) | 解绑结果 |

**示例**

```java
// 省略全部的import

// 参数
OpenSdkCarrierUnBindParam unBindParam = new OpenSdkCarrierUnBindParam()
unBindParam.setCarrierCode("p-1")
unBindParam.setSiteCode("12354AA12312")
// 接口会对请求头做校验，必加
Map<String, String> header = new HashMap<>()
header.put("X-lr-request-id", OpenSdkUuidUtil.generateUuid())
// 调用
OpenSdkBaseResult res = openSdkCarrierGbtApi.unbind(unBindParam, header)

res
```

<a id="lock"></a>
## lock

载具禁用与启用接口。

**sdk调用：** `openSdkCarrierGbtApi.lock(lockParam, header)`

**输入字段**

| 字段名 | 字段类型 | 解释 |
| --- | --- | --- |
| `lockParam` | [OpenSdkCarrierLockParam](../06-baseline/param.md#param-opensdkcarrierlockparam) | 锁定参数 |
| `header` | Map&lt;String,String&gt; | 请求头 |

**输出字段**

| 字段类型 | 解释 |
| --- | --- |
| [OpenSdkBaseResult](../06-baseline/result.md#result-opensdkbaseresult) | 操作结果 |

**示例**

```java
// 省略全部的import

// 参数
OpenSdkCarrierLockParam lockParam = new OpenSdkCarrierLockParam()
lockParam.setCarrierCode("p-1")
lockParam.setInvoke("LOCK")
// 接口会对请求头做校验，必加
Map<String, String> header = new HashMap<>()
header.put("X-lr-request-id", OpenSdkUuidUtil.generateUuid())
// 调用
OpenSdkBaseResult res = openSdkCarrierGbtApi.lock(lockParam, header)

res
```
