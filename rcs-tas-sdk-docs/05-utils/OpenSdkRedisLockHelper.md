---
title: "OpenSdkRedisLockHelper(redis锁工具)"
section: "工具类"
type: category
source: "https://192.168.6.21/web/rcs/docs/sdk/#opensdkredislockhelper-redis锁工具"
items: ["tryLock", "releaseLock"]
tags: ["Redis", "Lock", "Helper", "redis锁工具"]
---

<a id="opensdkredislockhelper-redis锁工具"></a>
# OpenSdkRedisLockHelper(redis锁工具)

> 分区: 工具类 · 条目: 2 · 原页锚点: `opensdkredislockhelper-redis锁工具`

## 目录

| 条目 | 说明 |
| --- | --- |
| [`tryLock`](#trylock) | 尝试获取锁。 |
| [`releaseLock`](#releaselock) | 释放锁。 |

<a id="trylock"></a>
## tryLock

尝试获取锁。

**sdk调用：** `openSdkRedisLockHelper.tryLock(lockKey, clientId, milliseconds)`

**输入字段**

| 字段名 | 字段类型 | 解释 |
| --- | --- | --- |
| `lockKey` | 字符串 | 锁key |
| `clientId` | 字符串 | 客户端ID |
| `milliseconds` | long | 超时毫秒 |

**输出字段**

| 字段类型 | 解释 |
| --- | --- |
| Boolean | 是否获取成功 |

<a id="releaselock"></a>
## releaseLock

释放锁。

**sdk调用：** `openSdkRedisLockHelper.releaseLock(lockKey, clientId)`

**输入字段**

| 字段名 | 字段类型 | 解释 |
| --- | --- | --- |
| `lockKey` | 字符串 | 锁key |
| `clientId` | 字符串 | 客户端ID |

**输出字段**

| 字段类型 | 解释 |
| --- | --- |
| Boolean | 是否释放成功 |
