---
title: "LiftOpenSdk(电梯SDK)"
section: "SDK"
type: category
source: "https://192.168.6.21/web/rcs/docs/sdk/#liftopensdk-电梯sdk"
items: ["findByParam", "getLift", "getLiftFloor", "releaseLift", "releaseLine", "findLiftList"]
tags: ["Lift", "Open", "Sdk", "电梯SDK"]
---

<a id="liftopensdk-电梯sdk"></a>
# LiftOpenSdk(电梯SDK)

> 分区: SDK · 条目: 6 · 原页锚点: `liftopensdk-电梯sdk`

## 目录

| 条目 | 说明 |
| --- | --- |
| [`findByParam`](#findbyparam-2) | 条件查询资源排队信息。 |
| [`getLift`](#getlift) | 获取电梯信息。 |
| [`getLiftFloor`](#getliftfloor) | 获取电梯楼层。 |
| [`releaseLift`](#releaselift) | 释放电梯任务（单部电梯）。 |
| [`releaseLine`](#releaseline) | 释放分配的线路（多部电梯）。 |
| [`findLiftList`](#findliftlist) | 通过起始地图与终点地图查找线路。 |

<a id="findbyparam-2"></a>
## findByParam

条件查询资源排队信息。

**sdk调用：** `liftOpenSdk.findByParam(param)`

**输入字段**

| 字段名 | 字段类型 | 解释 |
| --- | --- | --- |
| `param` | [OpenSdkLiftFloorModelParam](../07-native/param.md#model-param-opensdkliftfloormodelparam) | 条件参数 |

**输出字段**

| 字段类型 | 解释 |
| --- | --- |
| List&lt;[OpenSdkLiftFloorInfoDTO](../07-native/dto.md#model-dto-opensdkliftfloorinfodto)&gt; | 资源排队信息集合 |

<a id="getlift"></a>
## getLift

获取电梯信息。

**sdk调用：** `liftOpenSdk.getLift(liftCode)`

**输入字段**

| 字段名 | 字段类型 | 解释 |
| --- | --- | --- |
| `liftCode` | 字符串 | 电梯编号 |

**输出字段**

| 字段类型 | 解释 |
| --- | --- |
| [OpenSdkLiftNo](../06-baseline/info.md#info-opensdkliftno) | 电梯对象 |

<a id="getliftfloor"></a>
## getLiftFloor

获取电梯楼层。

**sdk调用：** `liftOpenSdk.getLiftFloor(liftCode, floor)`

**输入字段**

| 字段名 | 字段类型 | 解释 |
| --- | --- | --- |
| `liftCode` | 字符串 | 电梯编号 |
| `floor` | Integer | 楼层 |

**输出字段**

| 字段类型 | 解释 |
| --- | --- |
| [OpenSdkLiftFloorNo](../06-baseline/info.md#info-opensdkliftfloorno) | 楼层信息 |

<a id="releaselift"></a>
## releaseLift

释放电梯任务（单部电梯）。

**sdk调用：** `liftOpenSdk.releaseLift(liftCode, lockSource, floors)`

**输入字段**

| 字段名 | 字段类型 | 解释 |
| --- | --- | --- |
| `liftCode` | 字符串 | 电梯编号 |
| `lockSource` | 字符串 | 锁定源（任务单号） |
| `floors` | List&lt;[OpenSdkLiftFloorNo](../06-baseline/info.md#info-opensdkliftfloorno)&gt; | 楼层信息 |

无返回值

<a id="releaseline"></a>
## releaseLine

释放分配的线路（多部电梯）。

**sdk调用：** `liftOpenSdk.releaseLine(line, lockSource)`

**输入字段**

| 字段名 | 字段类型 | 解释 |
| --- | --- | --- |
| `line` | [OpenSdkLineNo](../06-baseline/info.md#info-opensdklineno) | 线路对象 |
| `lockSource` | 字符串 | 锁定源（任务单号） |

无返回值

<a id="findliftlist"></a>
## findLiftList

通过起始地图与终点地图查找线路。

**sdk调用：** `liftOpenSdk.findLiftList(param, execution)`

**输入字段**

| 字段名 | 字段类型 | 解释 |
| --- | --- | --- |
| `param` | [OpenSdkFindLiftByStrategyParam](../06-baseline/param.md#param-opensdkfindliftbystrategyparam) | 查找参数 |
| `execution` | DelegateExecution | 流程执行上下文 |

**输出字段**

| 字段类型 | 解释 |
| --- | --- |
| List&lt;List&lt;List&lt;[OpenSdkLiftFloorNo](../06-baseline/info.md#info-opensdkliftfloorno)&gt;&gt;&gt; | 线路集合 |
