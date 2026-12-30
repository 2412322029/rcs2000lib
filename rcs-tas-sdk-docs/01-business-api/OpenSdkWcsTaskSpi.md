---
title: "OpenSdkWcsTaskSpi(外设相关接口)"
section: "业务API"
type: category
source: "https://192.168.6.21/web/rcs/docs/sdk/#opensdkwcstaskspi-外设相关接口"
items: ["notify"]
tags: ["Wcs", "Task", "Spi", "外设相关接口"]
---

<a id="opensdkwcstaskspi-外设相关接口"></a>
# OpenSdkWcsTaskSpi(外设相关接口)

> 分区: 业务API · 条目: 1 · 原页锚点: `opensdkwcstaskspi-外设相关接口`

## 目录

| 条目 | 说明 |
| --- | --- |
| [`notify`](#notify) | 外设执行通知接口。 |

<a id="notify"></a>
## notify

外设执行通知接口。

**sdk调用：** `openSdkWcsTaskSpi.notify(notifyParam, header)`

**输入字段**

| 字段名 | 字段类型 | 解释 |
| --- | --- | --- |
| `notifyParam` | [OpenSdkEqptNotifyParam](../06-baseline/param.md#param-opensdkeqptnotifyparam) | 外设通知参数 |
| `header` | Map&lt;String,String&gt; | 请求头 |

**输出字段**

| 字段类型 | 解释 |
| --- | --- |
| [OpenSdkWcsNotifyResult](../06-baseline/result.md#result-opensdkwcsnotifyresult) | 通知结果 |

**示例**

```java
// 省略全部的import

// 参数
OpenSdkEqptNotifyParam notifyParam = new OpenSdkEqptNotifyParam();
// 设备编号
notifyParam.setEqptCode("33");
// 任务编号（与 robotTaskCode 传一个，都传则取 robotTaskCode）
notifyParam.setTaskCode("3d916a9a3a45464ca707659cac7850cb");
// 执行状态
notifyParam.setActionStatus("5");
// 自定义扩展字段（这里 extra 是 Map<String, Object>）
notifyParam.setExtra(new HashMap<>());
// 接口会对请求头做校验，必加
Map<String, String> header = new HashMap<>()
header.put("X-lr-request-id", OpenSdkUuidUtil.generateUuid())
// 调用
OpenSdkWcsNotifyResult res = openSdkWcsTaskSpi.notify(notifyParam, header)

res
```
