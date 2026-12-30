---
title: "TaskChainOpenSdk(任务链SDK)"
section: "SDK"
type: category
source: "https://192.168.6.21/web/rcs/docs/sdk/#taskchainopensdk-任务链sdk"
items: ["getTaskChain", "getTaskChainByDataLabel", "updateDataLabelByTaskChain", "findByParam", "getTaskChainInner", "cancelTaskForce", "cancel"]
tags: ["Task", "Chain", "Open", "Sdk", "任务链SDK"]
---

<a id="taskchainopensdk-任务链sdk"></a>
# TaskChainOpenSdk(任务链SDK)

> 分区: SDK · 条目: 7 · 原页锚点: `taskchainopensdk-任务链sdk`

## 目录

| 条目 | 说明 |
| --- | --- |
| [`getTaskChain`](#gettaskchain) | 获取任务链。 |
| [`getTaskChainByDataLabel`](#gettaskchainbydatalabel) | 根据扩展值获取任务链。 |
| [`updateDataLabelByTaskChain`](#updatedatalabelbytaskchain) | 更新任务链扩展值。 |
| [`findByParam`](#findbyparam-11) | 条件查询任务链。 |
| [`getTaskChainInner`](#gettaskchaininner) | 获取任务链内部对象。 |
| [`cancelTaskForce`](#canceltaskforce) | 强制取消任务单。 |
| [`cancel`](#cancel-1) | 取消任务单（兼容流程里的取消）。 |

<a id="gettaskchain"></a>
## getTaskChain

获取任务链。

**sdk调用：** `taskChainOpenSdk.getTaskChain(taskChainCode)`

**输入字段**

| 字段名 | 字段类型 | 解释 |
| --- | --- | --- |
| `taskChainCode` | 字符串 | 任务链编号 |

**输出字段**

| 字段类型 | 解释 |
| --- | --- |
| [OpenSdkTaskChainDTO](../07-native/dto.md#model-dto-opensdktaskchaindto) | 任务链对象 |

<a id="gettaskchainbydatalabel"></a>
## getTaskChainByDataLabel

根据扩展值获取任务链。

**sdk调用：** `taskChainOpenSdk.getTaskChainByDataLabel(dataLabel)`

**输入字段**

| 字段名 | 字段类型 | 解释 |
| --- | --- | --- |
| `dataLabel` | 字符串 | 扩展值 |

**输出字段**

| 字段类型 | 解释 |
| --- | --- |
| List&lt;[OpenSdkTaskChainDTO](../07-native/dto.md#model-dto-opensdktaskchaindto)&gt; | 任务链集合 |

<a id="updatedatalabelbytaskchain"></a>
## updateDataLabelByTaskChain

更新任务链扩展值。

**sdk调用：** `taskChainOpenSdk.updateDataLabelByTaskChain(taskChainCode, dataLabel)`

**输入字段**

| 字段名 | 字段类型 | 解释 |
| --- | --- | --- |
| `taskChainCode` | 字符串 | 任务链编号 |
| `dataLabel` | 字符串 | 扩展值 |

**输出字段**

| 字段类型 | 解释 |
| --- | --- |
| Boolean | 是否更新成功 |

<a id="findbyparam-11"></a>
## findByParam

条件查询任务链。

**sdk调用：** `taskChainOpenSdk.findByParam(param)`

**输入字段**

| 字段名 | 字段类型 | 解释 |
| --- | --- | --- |
| `param` | [OpenSdkTaskChainModelParam](../07-native/param.md#model-param-opensdktaskchainmodelparam) | 条件参数 |

**输出字段**

| 字段类型 | 解释 |
| --- | --- |
| List&lt;[OpenSdkTaskChainDTO](../07-native/dto.md#model-dto-opensdktaskchaindto)&gt; | 任务链集合 |

<a id="gettaskchaininner"></a>
## getTaskChainInner

获取任务链内部对象。

**sdk调用：** `taskChainOpenSdk.getTaskChainInner(taskChainCode)`

**输入字段**

| 字段名 | 字段类型 | 解释 |
| --- | --- | --- |
| `taskChainCode` | 字符串 | 任务链编号 |

**输出字段**

| 字段类型 | 解释 |
| --- | --- |
| [OpenSdkTaskChainNo](../06-baseline/info.md#info-opensdktaskchainno) | 任务链对象 |

<a id="canceltaskforce"></a>
## cancelTaskForce

强制取消任务单。

**sdk调用：** `taskChainOpenSdk.cancelTaskForce(taskChainCode)`

**输入字段**

| 字段名 | 字段类型 | 解释 |
| --- | --- | --- |
| `taskChainCode` | 字符串 | 任务链编号 |

无返回值

<a id="cancel-1"></a>
## cancel

取消任务单（兼容流程里的取消）。

**sdk调用：** `taskChainOpenSdk.cancel(taskChainCode)`

**输入字段**

| 字段名 | 字段类型 | 解释 |
| --- | --- | --- |
| `taskChainCode` | 字符串 | 任务链编号 |

无返回值
