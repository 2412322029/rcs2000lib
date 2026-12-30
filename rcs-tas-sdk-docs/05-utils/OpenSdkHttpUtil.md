---
title: "OpenSdkHttpUtil(http工具)"
section: "工具类"
type: category
source: "https://192.168.6.21/web/rcs/docs/sdk/#opensdkhttputil-http工具"
items: ["相关对象", "OpenSdkApiMsg", "OpenSdkHeaderParam", "responseEntity", "postEncrypt"]
tags: ["Http", "Util", "http工具"]
---

<a id="opensdkhttputil-http工具"></a>
# OpenSdkHttpUtil(http工具)

> 分区: 工具类 · 条目: 5 · 原页锚点: `opensdkhttputil-http工具`

## 目录

| 条目 | 说明 |
| --- | --- |
| [`相关对象`](#相关对象-4) |  |
| [↳ `OpenSdkApiMsg`](#opensdkapimsg) | 基线类：robot.glory.framework.util.param.ApiMsg |
| [↳ `OpenSdkHeaderParam`](#opensdkheaderparam) | 基线类：robot.glory.framework.util.param.HeaderParam |
| [`responseEntity`](#responseentity) | 构建响应实体。 |
| [`postEncrypt`](#postencrypt) | POST加密请求。 |

<a id="相关对象-4"></a>
## 相关对象

<a id="opensdkapimsg"></a>
<a id="utils-opensdkhttputil-object"></a>
### OpenSdkApiMsg

基线类：`robot.glory.framework.util.param.ApiMsg`

| 字段名 | 字段类型 | 解释 |
| --- | --- | --- |
| header | OpenSdkHeaderParam | API头 |
| body | String | API消息体 |

<a id="opensdkheaderparam"></a>
### OpenSdkHeaderParam

基线类：`robot.glory.framework.util.param.HeaderParam`

| 字段名 | 类型 | 说明 |
| --- | --- | --- |
| host | String | 主机地址 |
| authorization | String | 权限认证信息 |
| appKey | String | 应用KEY（1-32位，字母数字、短横线、下划线） |
| version | String | 版本号（1-12位） |
| traceId | String | 全链路追踪标识（建议使用UUID，1-32位，字母数字、短横线、下划线） |
| traceIdExist | boolean | traceId是否存在 |
| requestId | String | 业务请求的唯一标识（字母数字、短横线、下划线） |
| contentType | String | 内容类型（application/json;charset=UTF-8 或 application/xml;charset=UTF-8） |
| contentLength | Long | 内容长度 |
| source | String | 指令来源（1-32位，字母数字、短横线、下划线） |
| sourceExist | boolean | source是否存在 |
| timestamp | String | 时间戳（格式：2021-01-01T00:00:00+08:00） |
| langType | String | 语言类型 |

<a id="responseentity"></a>
## responseEntity

构建响应实体。

**sdk调用：** `OpenSdkHttpUtil.responseEntity(headerParam, resultString)`

**输入字段**

| 字段名 | 字段类型 | 解释 |
| --- | --- | --- |
| `headerParam` | OpenSdkHeaderParam | 请求头参数 |
| `resultString` | 字符串 | 结果字符串 |

**输出字段**

| 字段类型 | 解释 |
| --- | --- |
| `ResponseEntity<String>` | 响应实体 |

<a id="postencrypt"></a>
## postEncrypt

POST加密请求。

**sdk调用：** `OpenSdkHttpUtil.postEncrypt(url, data, headerParam, secretKey, encode, socketTimeOut, connectTimeOut)`

**输入字段**

| 字段名 | 字段类型 | 解释 |
| --- | --- | --- |
| `url` | 字符串 | 请求URL |
| `data` | 字符串 | 请求数据 |
| `headerParam` | OpenSdkHeaderParam | 请求头参数 |
| `secretKey` | 字符串 | 密钥 |
| `encode` | 布尔值 | 是否编码 |
| `socketTimeOut` | Integer | Socket超时 |
| `connectTimeOut` | Integer | 连接超时 |

**输出字段**

| 字段类型 | 解释 |
| --- | --- |
| [OpenSdkApiMsg](#utils-opensdkhttputil-object) | API消息 |
