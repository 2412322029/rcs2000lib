---
title: "OpenSdkRedisCacheUtils(redis缓存工具)"
section: "工具类"
type: category
source: "https://192.168.6.21/web/rcs/docs/sdk/#opensdkrediscacheutils-redis缓存工具"
items: ["set", "get(带类型)", "get", "ttl", "hasKey", "del(单键)", "del(多键)", "setEx(毫秒)", "setNX(无超时)", "setNX(带超时)", "getInt", "getStr", "increment", "decrement", "removeKey", "publishMessage"]
tags: ["Redis", "Cache", "Utils", "redis缓存工具"]
---

<a id="opensdkrediscacheutils-redis缓存工具"></a>
# OpenSdkRedisCacheUtils(redis缓存工具)

> 分区: 工具类 · 条目: 16 · 原页锚点: `opensdkrediscacheutils-redis缓存工具`

## 目录

| 条目 | 说明 |
| --- | --- |
| [`set`](#set) | 设置缓存。 |
| [`get(带类型)`](#get-带类型) | 获取缓存(泛型)。 |
| [`get`](#get-45) | 获取缓存。 |
| [`ttl`](#ttl) | 获取过期时间。 |
| [`hasKey`](#haskey) | 判断key是否存在。 |
| [`del(单键)`](#del-单键) | 删除缓存。 |
| [`del(多键)`](#del-多键) | 批量删除缓存。 |
| [`setEx(毫秒)`](#setex-毫秒) | 设置缓存并指定过期毫秒数。 |
| [`setNX(无超时)`](#setnx-无超时) | SETNX。 |
| [`setNX(带超时)`](#setnx-带超时) | SETNX（带超时）。 |
| [`getInt`](#getint) | 获取整数缓存。 |
| [`getStr`](#getstr) | 获取字符串缓存。 |
| [`increment`](#increment) | 自增。 |
| [`decrement`](#decrement) | 自减。 |
| [`removeKey`](#removekey) | 移除本地key缓存。 |
| [`publishMessage`](#publishmessage) | 向redis发布消息 |

<a id="set"></a>
## set

设置缓存。

**sdk调用：** `openSdkRedisCacheUtils.set(key, value)`

**输入字段**

| 字段名 | 字段类型 | 解释 |
| --- | --- | --- |
| `key` | 字符串 | 键 |
| `value` | Object | 值 |

无返回值

<a id="get-带类型"></a>
## get(带类型)

获取缓存(泛型)。

**sdk调用：** `openSdkRedisCacheUtils.get(key, clazz)`

**输入字段**

| 字段名 | 字段类型 | 解释 |
| --- | --- | --- |
| `key` | 字符串 | 键 |
| `clazz` | `Class<T>` | 类型 |

**输出字段**

| 字段类型 | 解释 |
| --- | --- |
| T | 值 |

<a id="get-45"></a>
## get

获取缓存。

**sdk调用：** `openSdkRedisCacheUtils.get(key)`

**输入字段**

| 字段名 | 字段类型 | 解释 |
| --- | --- | --- |
| `key` | 字符串 | 键 |

**输出字段**

| 字段类型 | 解释 |
| --- | --- |
| Object | 值 |

<a id="ttl"></a>
## ttl

获取过期时间。

**sdk调用：** `openSdkRedisCacheUtils.ttl(key)`

**输入字段**

| 字段名 | 字段类型 | 解释 |
| --- | --- | --- |
| `key` | 字符串 | 键 |

**输出字段**

| 字段类型 | 解释 |
| --- | --- |
| Long | 过期时间(秒) |

<a id="haskey"></a>
## hasKey

判断key是否存在。

**sdk调用：** `openSdkRedisCacheUtils.hasKey(key)`

**输入字段**

| 字段名 | 字段类型 | 解释 |
| --- | --- | --- |
| `key` | 字符串 | 键 |

**输出字段**

| 字段类型 | 解释 |
| --- | --- |
| boolean | 是否存在 |

<a id="del-单键"></a>
## del(单键)

删除缓存。

**sdk调用：** `openSdkRedisCacheUtils.del(key)`

**输入字段**

| 字段名 | 字段类型 | 解释 |
| --- | --- | --- |
| `key` | 字符串 | 键 |

无返回值

<a id="del-多键"></a>
## del(多键)

批量删除缓存。

**sdk调用：** `openSdkRedisCacheUtils.del(keys)`

**输入字段**

| 字段名 | 字段类型 | 解释 |
| --- | --- | --- |
| `keys` | `Collection<String>` | 键集合 |

无返回值

<a id="setex-毫秒"></a>
## setEx(毫秒)

设置缓存并指定过期毫秒数。

**sdk调用：** `openSdkRedisCacheUtils.setEx(key, value, millseconds)`

**输入字段**

| 字段名 | 字段类型 | 解释 |
| --- | --- | --- |
| `key` | 字符串 | 键 |
| `value` | Object | 值 |
| `millseconds` | long | 过期毫秒 |

无返回值

<a id="setnx-无超时"></a>
## setNX(无超时)

SETNX。

**sdk调用：** `openSdkRedisCacheUtils.setNX(key, val)`

**输入字段**

| 字段名 | 字段类型 | 解释 |
| --- | --- | --- |
| `key` | 字符串 | 键 |
| `val` | 字符串 | 值 |

**输出字段**

| 字段类型 | 解释 |
| --- | --- |
| boolean | 是否成功 |

<a id="setnx-带超时"></a>
## setNX(带超时)

SETNX（带超时）。

**sdk调用：** `openSdkRedisCacheUtils.setNX(key, val, timeout, unit)`

**输入字段**

| 字段名 | 字段类型 | 解释 |
| --- | --- | --- |
| `key` | 字符串 | 键 |
| `val` | 字符串 | 值 |
| `timeout` | long | 超时 |
| `unit` | TimeUnit | 时间单位 |

**输出字段**

| 字段类型 | 解释 |
| --- | --- |
| boolean | 是否成功 |

<a id="getint"></a>
## getInt

获取整数缓存。

**sdk调用：** `openSdkRedisCacheUtils.getInt(key)`

**输入字段**

| 字段名 | 字段类型 | 解释 |
| --- | --- | --- |
| `key` | 字符串 | 键 |

**输出字段**

| 字段类型 | 解释 |
| --- | --- |
| Integer | 整数值 |

<a id="getstr"></a>
## getStr

获取字符串缓存。

**sdk调用：** `openSdkRedisCacheUtils.getStr(key)`

**输入字段**

| 字段名 | 字段类型 | 解释 |
| --- | --- | --- |
| `key` | 字符串 | 键 |

**输出字段**

| 字段类型 | 解释 |
| --- | --- |
| String | 字符串值 |

<a id="increment"></a>
## increment

自增。

**sdk调用：** `openSdkRedisCacheUtils.increment(key)`

**输入字段**

| 字段名 | 字段类型 | 解释 |
| --- | --- | --- |
| `key` | 字符串 | 键 |

**输出字段**

| 字段类型 | 解释 |
| --- | --- |
| Long | 自增后的值 |

<a id="decrement"></a>
## decrement

自减。

**sdk调用：** `openSdkRedisCacheUtils.decrement(key)`

**输入字段**

| 字段名 | 字段类型 | 解释 |
| --- | --- | --- |
| `key` | 字符串 | 键 |

**输出字段**

| 字段类型 | 解释 |
| --- | --- |
| long | 自减后的值 |

<a id="removekey"></a>
## removeKey

移除本地key缓存。

**sdk调用：** `openSdkRedisCacheUtils.removeKey(key)`

**输入字段**

| 字段名 | 字段类型 | 解释 |
| --- | --- | --- |
| `key` | 字符串 | 键 |

无返回值

<a id="publishmessage"></a>
## publishMessage

向redis发布消息

**sdk调用：** `openSdkRedisCacheUtils.publishMessage(channel, message)`

**输入字段**

| 字段名 | 字段类型 | 解释 |
| --- | --- | --- |
| `channel` | 字符串 | 频道 |
| `message` | 字符串 | 消息 |

无返回值
