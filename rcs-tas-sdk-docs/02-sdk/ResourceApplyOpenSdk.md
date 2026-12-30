---
title: "ResourceApplyOpenSdk(资源申请SDK)"
section: "SDK"
type: category
source: "https://192.168.6.21/web/rcs/docs/sdk/#resourceapplyopensdk-资源申请sdk"
items: ["getResourceByChainCode", "getResourceByDataLabel", "updateApplyValue", "updateDataLabelByTaskChainCode", "findByParam"]
tags: ["Resource", "Apply", "Open", "Sdk", "资源申请SDK"]
---

<a id="resourceapplyopensdk-资源申请sdk"></a>
# ResourceApplyOpenSdk(资源申请SDK)

> 分区: SDK · 条目: 5 · 原页锚点: `resourceapplyopensdk-资源申请sdk`

## 目录

| 条目 | 说明 |
| --- | --- |
| [`getResourceByChainCode`](#getresourcebychaincode) | 根据任务链编号获取资源排队。 |
| [`getResourceByDataLabel`](#getresourcebydatalabel) | 根据扩展字段获取资源排队。 |
| [`updateApplyValue`](#updateapplyvalue) | 根据扩展字段或任务链编号更新applyValue。 |
| [`updateDataLabelByTaskChainCode`](#updatedatalabelbytaskchaincode) | 根据任务链编号更新dataLabel。 |
| [`findByParam`](#findbyparam-12) | 条件查询资源排队信息。 |

<a id="getresourcebychaincode"></a>
## getResourceByChainCode

根据任务链编号获取资源排队。

**sdk调用：** `resourceApplyOpenSdk.getResourceByChainCode(taskChainCode)`

**输入字段**

| 字段名 | 字段类型 | 解释 |
| --- | --- | --- |
| `taskChainCode` | 字符串 | 任务链编号 |

**输出字段**

| 字段类型 | 解释 |
| --- | --- |
| List&lt;[OpenSdkResourceApplyDTO](../07-native/dto.md#model-dto-opensdkresourceapplydto)&gt; | 资源排队集合 |

<a id="getresourcebydatalabel"></a>
## getResourceByDataLabel

根据扩展字段获取资源排队。

**sdk调用：** `resourceApplyOpenSdk.getResourceByDataLabel(dataLabel, likeFlag)`

**输入字段**

| 字段名 | 字段类型 | 解释 |
| --- | --- | --- |
| `dataLabel` | 字符串 | 扩展值 |
| `likeFlag` | Boolean | 模糊查询 |

**输出字段**

| 字段类型 | 解释 |
| --- | --- |
| List&lt;[OpenSdkResourceApplyDTO](../07-native/dto.md#model-dto-opensdkresourceapplydto)&gt; | 资源排队集合 |

<a id="updateapplyvalue"></a>
## updateApplyValue

根据扩展字段或任务链编号更新applyValue。

**sdk调用：** `resourceApplyOpenSdk.updateApplyValue(taskChainCode, dataLabel, applyValue)`

**输入字段**

| 字段名 | 字段类型 | 解释 |
| --- | --- | --- |
| `taskChainCode` | 字符串 | 任务链编号 |
| `dataLabel` | 字符串 | 扩展字段 |
| `applyValue` | 字符串 | applyValue值 |

**输出字段**

| 字段类型 | 解释 |
| --- | --- |
| Boolean | 是否更新成功 |

<a id="updatedatalabelbytaskchaincode"></a>
## updateDataLabelByTaskChainCode

根据任务链编号更新dataLabel。

**sdk调用：** `resourceApplyOpenSdk.updateDataLabelByTaskChainCode(taskChainCode, dataLabel)`

**输入字段**

| 字段名 | 字段类型 | 解释 |
| --- | --- | --- |
| `taskChainCode` | 字符串 | 任务链编号 |
| `dataLabel` | 字符串 | 扩展字段 |

**输出字段**

| 字段类型 | 解释 |
| --- | --- |
| Boolean | 是否更新成功 |

<a id="findbyparam-12"></a>
## findByParam

条件查询资源排队信息。

**sdk调用：** `resourceApplyOpenSdk.findByParam(param)`

**输入字段**

| 字段名 | 字段类型 | 解释 |
| --- | --- | --- |
| `param` | [OpenSdkResourceApplyModelParam](../07-native/param.md#model-param-opensdkresourceapplymodelparam) | 条件参数 |

**输出字段**

| 字段类型 | 解释 |
| --- | --- |
| List&lt;[OpenSdkResourceApplyDTO](../07-native/dto.md#model-dto-opensdkresourceapplydto)&gt; | 资源排队信息集合 |
