---
title: "OpenSdkRobotTaskGbtApi(任务相关接口)"
section: "业务API"
type: category
source: "https://192.168.6.21/web/rcs/docs/sdk/#opensdkrobottaskgbtapi-任务相关接口"
items: ["group", "submit", "continueTaskExt", "cancel", "priority", "preTask"]
tags: ["Robot", "Task", "Gbt", "Api", "任务相关接口"]
---

<a id="opensdkrobottaskgbtapi-任务相关接口"></a>
# OpenSdkRobotTaskGbtApi(任务相关接口)

> 分区: 业务API · 条目: 6 · 原页锚点: `opensdkrobottaskgbtapi-任务相关接口`

## 目录

| 条目 | 说明 |
| --- | --- |
| [`group`](#group) | 任务组接口。 |
| [`submit`](#submit) | 任务下发接口。 |
| [`continueTaskExt`](#continuetaskext) | 继续任务接口扩展功能。 |
| [`cancel`](#cancel) | 任务取消接口。 |
| [`priority`](#priority) | 调整任务优先级。 |
| [`preTask`](#pretask) | 预调度任务下发接口。 |

<a id="group"></a>
## group

任务组接口。

**sdk调用：** `openSdkRobotTaskGbtApi.group(groupParam, header)`

**输入字段**

| 字段名 | 字段类型 | 解释 |
| --- | --- | --- |
| `groupParam` | [OpenSdkGroupParam](../06-baseline/param.md#param-opensdkgroupparam) | 任务组参数 |
| `header` | Map&lt;String,String&gt; | 请求头 |

**输出字段**

| 字段类型 | 解释 |
| --- | --- |
| [OpenSdkGroupResult](../06-baseline/result.md#result-opensdkgroupresult) | 任务组结果 |

**示例**

```java
// 省略全部的import

// 参数
OpenSdkGroupParam groupParam = new OpenSdkGroupParam();
OpenSdkGroupParam.Data data = new OpenSdkGroupParam.Data();
OpenSdkTargetRoute targetRoute = new OpenSdkTargetRoute();

// 组编号
groupParam.setGroupCode("2e0d1ae0481f48b78b6a217ac2b54eb4");
// 执行策略：GROUP_SEQ / GROUP_ASSIGN / GROUP_MAT_ADJUST / GROUP_CARRIER_ADJUST
groupParam.setStrategy("GROUP_SEQ");
// GROUP_SEQ 时的策略值：0 按组分配 / 1 组内有序组有序 / 2 组间有序组内无序 / 3 组间无序组内有序
groupParam.setStrategyValue("0");
// 组顺序(数字)
groupParam.setGroupSeq(1L);

// 执行任务的目标位置
targetRoute.setType("SITE");
targetRoute.setCode("0598481AA0060413");
groupParam.setTargetRoute(targetRoute);

// 任务组详细任务信息
data.setRobotTaskCode("0a17e361eb5248bfab0508e4709f085e");
data.setSequence(1L);
groupParam.setData(Collections.singletonList(data));

// 接口会对请求头做校验，必加
Map<String, String> header = new HashMap<>()
header.put("X-lr-request-id", OpenSdkUuidUtil.generateUuid())
// 调用
OpenSdkGroupResult res = openSdkRobotTaskGbtApi.group(groupParam, header)

res
```

<a id="submit"></a>
## submit

任务下发接口。

**sdk调用：** `openSdkRobotTaskGbtApi.submit(submitParam, header)`

**输入字段**

| 字段名 | 字段类型 | 解释 |
| --- | --- | --- |
| `submitParam` | [OpenSdkSubmitParam](../06-baseline/param.md#param-opensdksubmitparam) | 任务下发参数 |
| `header` | Map&lt;String,String&gt; | 请求头 |

**输出字段**

| 字段类型 | 解释 |
| --- | --- |
| [OpenSdkSubmitResult](../06-baseline/result.md#result-opensdksubmitresult) | 任务下发结果 |

**示例**

```java
// 省略全部的import

// 参数
OpenSdkSubmitParam submitParam = new OpenSdkSubmitParam();

// 任务类型（流程定义编号/任务链类型）
submitParam.setTaskType("wpk-oen-test");
// 任务唯一编号
submitParam.setRobotTaskCode("0a17e361eb5248bfab0508e4709f085e");
// 目标路径数组（这里为空数组）
submitParam.setTargetRoute(new ArrayList<>());
// 初始优先级
submitParam.setInitPriority(1);
// 接口会对请求头做校验，必加
Map<String, String> header = new HashMap<>()
header.put("X-lr-request-id", OpenSdkUuidUtil.generateUuid())
// 调用
OpenSdkSubmitResult res = openSdkRobotTaskGbtApi.submit(submitParam, header)

res
```

<a id="continuetaskext"></a>
## continueTaskExt

继续任务接口扩展功能。

**sdk调用：** `openSdkRobotTaskGbtApi.continueTaskExt(continueParam, header)`

**输入字段**

| 字段名 | 字段类型 | 解释 |
| --- | --- | --- |
| `continueParam` | [OpenSdkContinueParam](../06-baseline/param.md#param-opensdkcontinueparam) | 继续任务参数 |
| `header` | Map&lt;String,String&gt; | 请求头 |

**输出字段**

| 字段类型 | 解释 |
| --- | --- |
| [OpenSdkContinueResult](../06-baseline/result.md#result-opensdkcontinueresult) | 继续任务结果 |

**示例**

```java
// 省略全部的import

// 参数
OpenSdkContinueParam continueParam = new OpenSdkContinueParam();

// 任务流程键编号（可空）
continueParam.setRobotTaskCode("");
// 触发类型：SITE / CARRIER / ROBOT / TASK
continueParam.setTriggerType("TASK");
// 与 triggerType 对应的触发编号
continueParam.setTriggerCode("a2eceaedb62a473e96482627e9261df9");
// 执行任务的下一个目标位置（这里为 null）
continueParam.setTargetRoute(null);
// 自定义扩展字段
continueParam.setExtra(new OpenSdkExtra());
// 接口会对请求头做校验，必加
Map<String, String> header = new HashMap<>()
header.put("X-lr-request-id", OpenSdkUuidUtil.generateUuid())
// 调用
OpenSdkContinueResult res = openSdkRobotTaskGbtApi.continueTaskExt(continueParam, header)

res
```

<a id="cancel"></a>
## cancel

任务取消接口。

**sdk调用：** `openSdkRobotTaskGbtApi.cancel(cancelParam, header)`

**输入字段**

| 字段名 | 字段类型 | 解释 |
| --- | --- | --- |
| `cancelParam` | [OpenSdkCancelParam](../06-baseline/param.md#param-opensdkcancelparam) | 取消参数 |
| `header` | Map&lt;String,String&gt; | 请求头 |

**输出字段**

| 字段类型 | 解释 |
| --- | --- |
| [OpenSdkCancelResult](../06-baseline/result.md#result-opensdkcancelresult) | 取消结果 |

**示例**

```java
// 省略全部的import

// 参数
OpenSdkCancelParam cancelParam = new OpenSdkCancelParam();

// 任务流程键编号，全局唯一
cancelParam.setRobotTaskCode("d89162c3273d4921a93ec6eda871041c");
// 取消类型：CANCEL 取消 / DROP 人工介入 / ONE_KEY_RETURN 一键回库
cancelParam.setCancelType("DROP");
// 取消原因（最多128位）
cancelParam.setReason("open-sdk测试");
// 执行任务的下一个目标位置（这里为 null）
cancelParam.setTargetRoute(null);
// 自定义扩展字段
cancelParam.setExtra(new OpenSdkExtra());
// 接口会对请求头做校验，必加
Map<String, String> header = new HashMap<>()
header.put("X-lr-request-id", OpenSdkUuidUtil.generateUuid())
// 调用
OpenSdkCancelResult res = openSdkRobotTaskGbtApi.cancel(cancelParam, header)

res
```

<a id="priority"></a>
## priority

调整任务优先级。

**sdk调用：** `openSdkRobotTaskGbtApi.priority(priorityParam, header)`

**输入字段**

| 字段名 | 字段类型 | 解释 |
| --- | --- | --- |
| `priorityParam` | [OpenSdkPriorityParam](../06-baseline/param.md#param-opensdkpriorityparam) | 优先级参数 |
| `header` | Map&lt;String,String&gt; | 请求头 |

**输出字段**

| 字段类型 | 解释 |
| --- | --- |
| [OpenSdkPriorityResult](../06-baseline/result.md#result-opensdkpriorityresult) | 优先级调整结果 |

**示例**

```java
// 省略全部的import

// 参数
OpenSdkPriorityParam priorityParam = new OpenSdkPriorityParam();

// 任务流程键编号，全局唯一
priorityParam.setRobotTaskCode("9ec523d0eb4144d6a38649a74ff132b9");
// 任务执行的初始优先顺序（1~127，数值越大优先级越高）
priorityParam.setInitPriority(30);
// 自定义扩展字段
priorityParam.setExtra(new OpenSdkExtra());
// 接口会对请求头做校验，必加
Map<String, String> header = new HashMap<>()
header.put("X-lr-request-id", OpenSdkUuidUtil.generateUuid())
// 调用
OpenSdkPriorityResult res = openSdkRobotTaskGbtApi.priority(priorityParam, header)

res
```

<a id="pretask"></a>
## preTask

预调度任务下发接口。

**sdk调用：** `openSdkRobotTaskGbtApi.preTask(preTaskParam, header)`

**输入字段**

| 字段名 | 字段类型 | 解释 |
| --- | --- | --- |
| `preTaskParam` | [OpenSdkPreTaskParam](../06-baseline/param.md#param-opensdkpretaskparam) | 预调度任务参数 |
| `header` | Map&lt;String,String&gt; | 请求头 |

**输出字段**

| 字段类型 | 解释 |
| --- | --- |
| [OpenSdkPreTaskResult](../06-baseline/result.md#result-opensdkpretaskresult) | 预调度结果 |

**示例**

```java
// 省略全部的import

// 参数
OpenSdkPreTaskParam preTaskParam = new OpenSdkPreTaskParam();

// 站点编号
preTaskParam.setSiteCode("0525089AA0034099");
// 预调度时间：真实任务预计多久后生成（-1清空点位预调度任务，多个用逗号分隔）
preTaskParam.setNextTaskTime(60);
// 机器人车型（多个车型以逗号隔开）
preTaskParam.setRobotType("9");
// 自定义扩展字段
preTaskParam.setExtra(new OpenSdkExtra());
// 接口会对请求头做校验，必加
Map<String, String> header = new HashMap<>()
header.put("X-lr-request-id", OpenSdkUuidUtil.generateUuid())
// 调用
OpenSdkPreTaskResult res = openSdkRobotTaskGbtApi.preTask(preTaskParam, header)

res
```
