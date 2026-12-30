---
title: "OpenSdkQueryGbtApi(查询相关接口)"
section: "业务API"
type: category
source: "https://192.168.6.21/web/rcs/docs/sdk/#opensdkquerygbtapi-查询相关接口"
items: ["queryTaskStatus", "queryRobotStatus", "queryCarrierStatus"]
tags: ["Query", "Gbt", "Api", "查询相关接口"]
---

<a id="opensdkquerygbtapi-查询相关接口"></a>
# OpenSdkQueryGbtApi(查询相关接口)

> 分区: 业务API · 条目: 3 · 原页锚点: `opensdkquerygbtapi-查询相关接口`

## 目录

| 条目 | 说明 |
| --- | --- |
| [`queryTaskStatus`](#querytaskstatus) | 查询任务状态接口。 |
| [`queryRobotStatus`](#queryrobotstatus) | 查询机器人状态接口。 |
| [`queryCarrierStatus`](#querycarrierstatus) | 查询载具状态接口。 |

<a id="querytaskstatus"></a>
## queryTaskStatus

查询任务状态接口。

**sdk调用：** `openSdkQueryGbtApi.queryTaskStatus(param, header)`

**输入字段**

| 字段名 | 字段类型 | 解释 |
| --- | --- | --- |
| `param` | [OpenSdkTaskQueryParam](../06-baseline/param.md#param-opensdktaskqueryparam) | 任务查询参数 |
| `header` | Map&lt;String,String&gt; | 请求头 |

**输出字段**

| 字段类型 | 解释 |
| --- | --- |
| [OpenSdkTaskQueryResult](../06-baseline/result.md#result-opensdktaskqueryresult) | 任务状态查询结果 |

**示例**

```java
// 省略全部的import

// 参数
OpenSdkTaskQueryParam param = new OpenSdkTaskQueryParam()
param.setRobotTaskCode("asadsda")
// 接口会对请求头做校验，必加
Map<String, String> header = new HashMap<>()
header.put("X-lr-request-id", OpenSdkUuidUtil.generateUuid())
// 调用
OpenSdkTaskQueryResult res = openSdkQueryGbtApi.queryTaskStatus(param, header)

res
```

<a id="queryrobotstatus"></a>
## queryRobotStatus

查询机器人状态接口。

**sdk调用：** `openSdkQueryGbtApi.queryRobotStatus(param, header)`

**输入字段**

| 字段名 | 字段类型 | 解释 |
| --- | --- | --- |
| `param` | [OpenSdkRobotQueryParam](../06-baseline/param.md#param-opensdkrobotqueryparam) | 机器人查询参数 |
| `header` | Map&lt;String,String&gt; | 请求头 |

**输出字段**

| 字段类型 | 解释 |
| --- | --- |
| [OpenSdkRobotQueryResult](../06-baseline/result.md#result-opensdkrobotqueryresult) | 机器人状态查询结果 |

**示例**

```java
// 省略全部的import

// 参数
OpenSdkRobotQueryParam param = new OpenSdkRobotQueryParam()
param.setSingleRobotCode("1001")
// 接口会对请求头做校验，必加
Map<String, String> header = new HashMap<>()
header.put("X-lr-request-id", OpenSdkUuidUtil.generateUuid())
// 调用
OpenSdkRobotQueryResult res = openSdkQueryGbtApi.queryRobotStatus(param, header)

res
```

<a id="querycarrierstatus"></a>
## queryCarrierStatus

查询载具状态接口。

**sdk调用：** `openSdkQueryGbtApi.queryCarrierStatus(param, header)`

**输入字段**

| 字段名 | 字段类型 | 解释 |
| --- | --- | --- |
| `param` | [OpenSdkCarrierQueryParam](../06-baseline/param.md#param-opensdkcarrierqueryparam) | 载具查询参数 |
| `header` | Map&lt;String,String&gt; | 请求头 |

**输出字段**

| 字段类型 | 解释 |
| --- | --- |
| [OpenSdkCarrierQueryResult](../06-baseline/result.md#result-opensdkcarrierqueryresult) | 载具状态查询结果 |

**示例**

```java
// 省略全部的import

// 参数
OpenSdkCarrierQueryParam param = new OpenSdkCarrierQueryParam()
param.setCarrierCode("1001")
// 接口会对请求头做校验，必加
Map<String, String> header = new HashMap<>()
header.put("X-lr-request-id", OpenSdkUuidUtil.generateUuid())
// 调用
OpenSdkCarrierQueryResult res = openSdkQueryGbtApi.queryCarrierStatus(param, header)

res
```
