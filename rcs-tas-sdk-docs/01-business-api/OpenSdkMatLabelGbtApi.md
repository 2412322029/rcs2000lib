---
title: "OpenSdkMatLabelGbtApi(物料相关接口)"
section: "业务API"
type: category
source: "https://192.168.6.21/web/rcs/docs/sdk/#opensdkmatlabelgbtapi-物料相关接口"
items: ["bind", "unbind"]
tags: ["Mat", "Label", "Gbt", "Api", "物料相关接口"]
---

<a id="opensdkmatlabelgbtapi-物料相关接口"></a>
# OpenSdkMatLabelGbtApi(物料相关接口)

> 分区: 业务API · 条目: 2 · 原页锚点: `opensdkmatlabelgbtapi-物料相关接口`

## 目录

| 条目 | 说明 |
| --- | --- |
| [`bind`](#bind-1) | 物料标签绑定。 |
| [`unbind`](#unbind-1) | 物料标签解绑。 |

<a id="bind-1"></a>
## bind

物料标签绑定。

**sdk调用：** `openSdkMatLabelGbtApi.bind(bindParam, header)`

**输入字段**

| 字段名 | 字段类型 | 解释 |
| --- | --- | --- |
| `bindParam` | [OpenSdkMatLabelBindParam](../06-baseline/param.md#param-opensdkmatlabelbindparam) | 绑定参数 |
| `header` | Map&lt;String,String&gt; | 请求头 |

**输出字段**

| 字段类型 | 解释 |
| --- | --- |
| [OpenSdkBaseResult](../06-baseline/result.md#result-opensdkbaseresult) | 绑定结果 |

**示例**

```java
// 省略全部的import

// 参数
OpenSdkMatLabelBindParam bindParam = new OpenSdkMatLabelBindParam()
bindParam.setCarrierCode("p-1")
bindParam.setMatLabel("B-1")
// 接口会对请求头做校验，必加
Map<String, String> header = new HashMap<>()
header.put("X-lr-request-id", OpenSdkUuidUtil.generateUuid())
// 调用
OpenSdkBaseResult res = openSdkMatLabelGbtApi.bind(bindParam, header)

res
```

<a id="unbind-1"></a>
## unbind

物料标签解绑。

**sdk调用：** `openSdkMatLabelGbtApi.unbind(unBindParam, header)`

**输入字段**

| 字段名 | 字段类型 | 解释 |
| --- | --- | --- |
| `unBindParam` | [OpenSdkMatLabelUnBindParam](../06-baseline/param.md#param-opensdkmatlabelunbindparam) | 解绑参数 |
| `header` | Map&lt;String,String&gt; | 请求头 |

**输出字段**

| 字段类型 | 解释 |
| --- | --- |
| [OpenSdkBaseResult](../06-baseline/result.md#result-opensdkbaseresult) | 解绑结果 |

**示例**

```java
// 省略全部的import

// 参数
OpenSdkMatLabelUnBindParam unBindParam = new OpenSdkMatLabelUnBindParam()
unBindParam.setCarrierCode("p-1")
unBindParam.setMatLabel("B-1")
// 接口会对请求头做校验，必加
Map<String, String> header = new HashMap<>()
header.put("X-lr-request-id", OpenSdkUuidUtil.generateUuid())
// 调用
OpenSdkBaseResult res = openSdkMatLabelGbtApi.unbind(unBindParam, header)

res
```
