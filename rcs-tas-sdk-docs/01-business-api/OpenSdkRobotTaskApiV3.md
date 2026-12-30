---
title: "OpenSdkRobotTaskApiV3(v3查询相关接口)"
section: "业务API"
type: category
source: "https://192.168.6.21/web/rcs/docs/sdk/#opensdkrobottaskapiv3-v3查询相关接口"
items: ["doQueryAgvStatus", "doQueryTaskStatus", "doOperateRobot", "doSyncSite"]
tags: ["Robot", "Task", "Api", "V3", "v3查询相关接口"]
---

<a id="opensdkrobottaskapiv3-v3查询相关接口"></a>
# OpenSdkRobotTaskApiV3(v3查询相关接口)

> 分区: 业务API · 条目: 4 · 原页锚点: `opensdkrobottaskapiv3-v3查询相关接口`

## 目录

| 条目 | 说明 |
| --- | --- |
| [`doQueryAgvStatus`](#doqueryagvstatus) | 查询AGV状态。 |
| [`doQueryTaskStatus`](#doquerytaskstatus) | 查询任务状态。 |
| [`doOperateRobot`](#dooperaterobot) | 操作机器人（暂停/恢复/驱离等）。 |
| [`doSyncSite`](#dosyncsite) | 同步站点数据。 |

<a id="doqueryagvstatus"></a>
## doQueryAgvStatus

查询AGV状态。

**sdk调用：** `openSdkRobotTaskApiV3.doQueryAgvStatus(param)`

**输入字段**

| 字段名 | 字段类型 | 解释 |
| --- | --- | --- |
| `param` | [OpenSdkQueryAgvStatusParamV3](../06-baseline/param.md#param-opensdkqueryagvstatusparamv3) | 查询参数 |

**输出字段**

| 字段类型 | 解释 |
| --- | --- |
| [OpenSdkBaseResult](../06-baseline/result.md#result-opensdkbaseresult) | 查询结果 |

**示例**

```java
// 省略全部的import

// 参数
OpenSdkQueryAgvStatusParamV3 param = new OpenSdkQueryAgvStatusParamV3();
// 地图编号
param.setMapCode("AA");
// reqCode 必加
param.setReqCode(OpenSdkUuidUtil.generateUuid())
// 调用
OpenSdkBaseResult res = openSdkRobotTaskApiV3.doQueryAgvStatus(param)

res
```

<a id="doquerytaskstatus"></a>
## doQueryTaskStatus

查询任务状态。

**sdk调用：** `openSdkRobotTaskApiV3.doQueryTaskStatus(param)`

**输入字段**

| 字段名 | 字段类型 | 解释 |
| --- | --- | --- |
| `param` | [OpenSdkQueryTaskStatusParamV3](../06-baseline/param.md#param-opensdkquerytaskstatusparamv3) | 查询参数 |

**输出字段**

| 字段类型 | 解释 |
| --- | --- |
| [OpenSdkBaseResult](../06-baseline/result.md#result-opensdkbaseresult) | 查询结果 |

**示例**

```java
// 省略全部的import

// 参数
OpenSdkQueryTaskStatusParamV3 param = new OpenSdkQueryTaskStatusParamV3();

// 任务编号列表
List<String> taskCodes = new ArrayList<>();
taskCodes.add("627e532cd8d34e5884b8bdabd6067ea9");
taskCodes.add("3d916a9a3a45464ca707659cac7850cb");
param.setTaskCodes(taskCodes);
// reqCode 必加
param.setReqCode(OpenSdkUuidUtil.generateUuid())
// 调用
OpenSdkBaseResult res = openSdkRobotTaskApiV3.doQueryTaskStatus(param)

res
```

<a id="dooperaterobot"></a>
## doOperateRobot

操作机器人（暂停/恢复/驱离等）。

**sdk调用：** `openSdkRobotTaskApiV3.doOperateRobot(param, header, operate)`

**输入字段**

| 字段名 | 字段类型 | 解释 |
| --- | --- | --- |
| `param` | [OpenSdkOperateRobotParamV3](../06-baseline/param.md#param-opensdkoperaterobotparamv3) | 操作参数 |
| `header` | Map&lt;String,String&gt; | 请求头 |
| `operate` | String | 暂停恢复操作：0-解除暂停； 1-暂停 |

**输出字段**

| 字段类型 | 解释 |
| --- | --- |
| [OpenSdkBaseResult](../06-baseline/result.md#result-opensdkbaseresult) | 操作结果 |

**示例**

```java
// 省略全部的import

// 参数
OpenSdkOperateRobotParamV3 param = new OpenSdkOperateRobotParamV3();

// 机器人列表
List<String> robots = new ArrayList<>();
robots.add("1001");
param.setRobots(robots);
// reqCode 必加
param.setReqCode(OpenSdkUuidUtil.generateUuid())
// 暂停恢复操作：0-解除暂停； 1-暂停
String operate = "1";
// 调用
OpenSdkBaseResult res = openSdkRobotTaskApiV3.doOperateRobot(param, new HashMap<>(), operate)

res
```

<a id="dosyncsite"></a>
## doSyncSite

同步站点数据。

**sdk调用：** `openSdkRobotTaskApiV3.doSyncSite(param)`

**输入字段**

| 字段名 | 字段类型 | 解释 |
| --- | --- | --- |
| `param` | [OpenSdkSyncSiteParam](../06-baseline/param.md#param-opensdksyncsiteparam) | 同步参数 |

**输出字段**

| 字段类型 | 解释 |
| --- | --- |
| [OpenSdkBaseResult](../06-baseline/result.md#result-opensdkbaseresult) | 同步结果 |

**示例**

```java
// 省略全部的import

// 参数
OpenSdkSyncSiteParam param = new OpenSdkSyncSiteParam();
// 地图简称
param.setMapShortName("AA");
// 地图数据
param.setMapDataCode("0653316AA0034099");
// 地图元素类型
param.setDataTyp("");
// reqCode 必加
param.setReqCode(OpenSdkUuidUtil.generateUuid())
// 暂停恢复操作：0-解除暂停； 1-暂停
String operate = "1";
// 调用
OpenSdkBaseResult res = openSdkRobotTaskApiV3.doSyncSite(param)

res
```
