---
title: "OpenSdkServerService(服务配置表)"
section: "数据库查询"
type: category
source: "https://192.168.6.21/web/rcs/docs/sdk/#opensdkserverservice-服务配置表"
items: ["findByParam", "findAllServerWithAesKey", "get"]
tags: ["Server", "Service", "服务配置表"]
---

<a id="opensdkserverservice-服务配置表"></a>
# OpenSdkServerService(服务配置表)

> 分区: 数据库查询 · 条目: 3 · 原页锚点: `opensdkserverservice-服务配置表`

## 目录

| 条目 | 说明 |
| --- | --- |
| [`findByParam`](#findbyparam-45) | 条件查询服务。 |
| [`findAllServerWithAesKey`](#findallserverwithaeskey) | 查询所有服务含AES密钥。 |
| [`get`](#get-23) | 根据编号获取服务。 |

<a id="findbyparam-45"></a>
## findByParam

条件查询服务。

**sdk调用：** `openSdkServerService.findByParam(param)`

**输入字段**

| 字段名 | 字段类型 | 解释 |
| --- | --- | --- |
| `param` | [OpenSdkServerParam](../06-baseline/param.md#param-opensdkserverparam) | 条件参数 |

**输出字段**

| 字段类型 | 解释 |
| --- | --- |
| List&lt;[OpenSdkServer](../06-baseline/domain-models.md#domain-opensdkserver)&gt; | 服务集合 |

<a id="findallserverwithaeskey"></a>
## findAllServerWithAesKey

查询所有服务含AES密钥。

**sdk调用：** `openSdkServerService.findAllServerWithAesKey()` 无入参

**输出字段**

| 字段类型 | 解释 |
| --- | --- |
| List&lt;[OpenSdkServerDto](../06-baseline/dto.md#dto-opensdkserverdto)&gt; | 服务集合 |

<a id="get-23"></a>
## get

根据编号获取服务。

**sdk调用：** `openSdkServerService.get(serverCode)`

**输入字段**

| 字段名 | 字段类型 | 解释 |
| --- | --- | --- |
| `serverCode` | 字符串 | 服务编号 |

**输出字段**

| 字段类型 | 解释 |
| --- | --- |
| [OpenSdkServer](../06-baseline/domain-models.md#domain-opensdkserver) | 服务对象 |
