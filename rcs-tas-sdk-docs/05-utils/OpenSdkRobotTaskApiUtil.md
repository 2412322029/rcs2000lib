---
title: "OpenSdkRobotTaskApiUtil(接口结果code转换工具)"
section: "工具类"
type: category
source: "https://192.168.6.21/web/rcs/docs/sdk/#opensdkrobottaskapiutil-接口结果code转换工具"
items: ["getCode(OpenSdkResult)", "getCode(String)"]
tags: ["Robot", "Task", "Api", "Util", "接口结果code转换工具"]
---

<a id="opensdkrobottaskapiutil-接口结果code转换工具"></a>
# OpenSdkRobotTaskApiUtil(接口结果code转换工具)

> 分区: 工具类 · 条目: 2 · 原页锚点: `opensdkrobottaskapiutil-接口结果code转换工具`

## 目录

| 条目 | 说明 |
| --- | --- |
| [`getCode(OpenSdkResult)`](#getcode-opensdkresult) | 从OpenSdkResult提取code。 |
| [`getCode(String)`](#getcode-string) | 从code和errorCode获取最终code。 |

<a id="getcode-opensdkresult"></a>
## getCode(OpenSdkResult)

从OpenSdkResult提取code。

**sdk调用：** `OpenSdkRobotTaskApiUtil.getCode(result)`

**输入字段**

| 字段名 | 字段类型 | 解释 |
| --- | --- | --- |
| `result` | [OpenSdkResult](../06-baseline/result.md#result-opensdkresult) | 结果对象 |

**输出字段**

| 字段类型 | 解释 |
| --- | --- |
| String | code |

<a id="getcode-string"></a>
## getCode(String)

从code和errorCode获取最终code。

**sdk调用：** `OpenSdkRobotTaskApiUtil.getCode(code, errorCode)`

**输入字段**

| 字段名 | 字段类型 | 解释 |
| --- | --- | --- |
| `code` | 字符串 | 状态码 |
| `errorCode` | 字符串 | 错误码 |

**输出字段**

| 字段类型 | 解释 |
| --- | --- |
| String | 最终code |
