---
title: "OpenSdkUnifyApplicationHelper(统一构架服务注册工具)"
section: "工具类"
type: category
source: "https://192.168.6.21/web/rcs/docs/sdk/#opensdkunifyapplicationhelper-统一构架服务注册工具"
items: ["相关对象", "OpenSdkApplicationDTO", "OpenSdkApplicationQueryDTO", "listByParam", "listServers(带系统)", "listServers", "getServerByName(带系统)", "getServerByName", "getServerById(带系统)", "getServerById", "addApplication"]
tags: ["Unify", "Application", "Helper", "统一构架服务注册工具"]
---

<a id="opensdkunifyapplicationhelper-统一构架服务注册工具"></a>
# OpenSdkUnifyApplicationHelper(统一构架服务注册工具)

> 分区: 工具类 · 条目: 11 · 原页锚点: `opensdkunifyapplicationhelper-统一构架服务注册工具`

## 目录

| 条目 | 说明 |
| --- | --- |
| [`相关对象`](#相关对象-3) |  |
| [↳ `OpenSdkApplicationDTO`](#opensdkapplicationdto) | 基线类：robot.glory.framework.sdk.unify.model.ApplicationDTO |
| [↳ `OpenSdkApplicationQueryDTO`](#opensdkapplicationquerydto) | 基线类：robot.glory.framework.sdk.unify.model.ApplicationQueryDTO |
| [`listByParam`](#listbyparam) | 条件查询应用。 |
| [`listServers(带系统)`](#listservers-带系统) | 查询系统下的所有服务。 |
| [`listServers`](#listservers) | 查询所有服务。 |
| [`getServerByName(带系统)`](#getserverbyname-带系统) | 根据服务名获取服务。 |
| [`getServerByName`](#getserverbyname) | 根据服务名获取服务。 |
| [`getServerById(带系统)`](#getserverbyid-带系统) | 根据服务ID获取服务。 |
| [`getServerById`](#getserverbyid) | 根据服务ID获取服务。 |
| [`addApplication`](#addapplication) | 添加应用。 |

<a id="相关对象-3"></a>
## 相关对象

<a id="opensdkapplicationdto"></a>
### OpenSdkApplicationDTO

基线类：`robot.glory.framework.sdk.unify.model.ApplicationDTO`

| 字段名 | 字段类型 | 解释 |
| --- | --- | --- |
| serverId | String | 服务ID |
| serverName | String | 服务名称 |
| sysCode | String | 所属业务系统 |
| serverType | String | 服务类型 |
| serverTypeText | String | 服务类型名称 |
| protocol | String | 协议类型 |
| ip | String | 服务IP |
| port | Integer | 服务端口 |
| url | String | 服务相对路径 |
| needVerify | Integer | 是否需要校验 |
| secretKey | String | 加密秘钥 |
| connectTimeout | Integer | 链接超时时间，单位毫秒 |
| readTimeout | Integer | 接收超时时间，单位毫秒 |
| defaultType | Integer | 是否默认，0否1是 |
| extendField | String | 扩展字段 |

<a id="opensdkapplicationquerydto"></a>
### OpenSdkApplicationQueryDTO

基线类：`robot.glory.framework.sdk.unify.model.ApplicationQueryDTO`

| 字段名 | 字段类型 | 解释 |
| --- | --- | --- |
| serverId | String | 服务ID |
| serverType | String | 服务类型 |
| serverName | String | 服务名称 |

<a id="listbyparam"></a>
## listByParam

条件查询应用。

**sdk调用：** `OpenSdkUnifyApplicationHelper.listByParam(req)`

**输入字段**

| 字段名 | 字段类型 | 解释 |
| --- | --- | --- |
| `req` | OpenSdkApplicationQueryDTO | 查询条件 |

**输出字段**

| 字段类型 | 解释 |
| --- | --- |
| List&lt;OpenSdkApplicationDTO&gt; | 应用集合 |

<a id="listservers-带系统"></a>
## listServers(带系统)

查询系统下的所有服务。

**sdk调用：** `OpenSdkUnifyApplicationHelper.listServers(sysCode)`

**输入字段**

| 字段名 | 字段类型 | 解释 |
| --- | --- | --- |
| `sysCode` | 字符串 | 系统编号 |

**输出字段**

| 字段类型 | 解释 |
| --- | --- |
| List&lt;OpenSdkApplicationDTO&gt; | 服务集合 |

<a id="listservers"></a>
## listServers

查询所有服务。

**sdk调用：** `OpenSdkUnifyApplicationHelper.listServers()`

无入参

**输出字段**

| 字段类型 | 解释 |
| --- | --- |
| List&lt;OpenSdkApplicationDTO&gt; | 服务集合 |

<a id="getserverbyname-带系统"></a>
## getServerByName(带系统)

根据服务名获取服务。

**sdk调用：** `OpenSdkUnifyApplicationHelper.getServerByName(sysCode, serverName)`

**输入字段**

| 字段名 | 字段类型 | 解释 |
| --- | --- | --- |
| `sysCode` | 字符串 | 系统编号 |
| `serverName` | 字符串 | 服务名 |

**输出字段**

| 字段类型 | 解释 |
| --- | --- |
| OpenSdkApplicationDTO | 服务 |

<a id="getserverbyname"></a>
## getServerByName

根据服务名获取服务。

**sdk调用：** `OpenSdkUnifyApplicationHelper.getServerByName(serverName)`

**输入字段**

| 字段名 | 字段类型 | 解释 |
| --- | --- | --- |
| `serverName` | 字符串 | 服务名 |

**输出字段**

| 字段类型 | 解释 |
| --- | --- |
| OpenSdkApplicationDTO | 服务 |

<a id="getserverbyid-带系统"></a>
## getServerById(带系统)

根据服务ID获取服务。

**sdk调用：** `OpenSdkUnifyApplicationHelper.getServerById(sysCode, serverId)`

**输入字段**

| 字段名 | 字段类型 | 解释 |
| --- | --- | --- |
| `sysCode` | 字符串 | 系统编号 |
| `serverId` | 字符串 | 服务ID |

**输出字段**

| 字段类型 | 解释 |
| --- | --- |
| OpenSdkApplicationDTO | 服务 |

<a id="getserverbyid"></a>
## getServerById

根据服务ID获取服务。

**sdk调用：** `OpenSdkUnifyApplicationHelper.getServerById(serverId)`

**输入字段**

| 字段名 | 字段类型 | 解释 |
| --- | --- | --- |
| `serverId` | 字符串 | 服务ID |

**输出字段**

| 字段类型 | 解释 |
| --- | --- |
| OpenSdkApplicationDTO | 服务 |

<a id="addapplication"></a>
## addApplication

添加应用。

**sdk调用：** `OpenSdkUnifyApplicationHelper.addApplication(req)`

**输入字段**

| 字段名 | 字段类型 | 解释 |
| --- | --- | --- |
| `req` | OpenSdkApplicationDTO | 应用信息 |

**输出字段**

| 字段类型 | 解释 |
| --- | --- |
| String | 应用ID |
