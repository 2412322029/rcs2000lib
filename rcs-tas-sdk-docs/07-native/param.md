---
title: "param"
section: "原生对象"
type: category
source: "https://192.168.6.21/web/rcs/docs/sdk/#param"
items: ["OpenSdkAmrMeddleModelParam", "OpenSdkBinModelParam", "OpenSdkCarrierModelParam", "OpenSdkCarrierTaskModelParam", "OpenSdkCrossMapTaskModelParam", "OpenSdkEqptInfoModelParam", "OpenSdkLiftFloorModelParam", "OpenSdkMsgRcvModelParam", "OpenSdkMsgRcvThirdModelParam", "OpenSdkMsgSendModelParam", "OpenSdkMsgSendThirdModelParam", "OpenSdkResourceApplyModelParam", "OpenSdkSlotLayerModelParam", "OpenSdkSlotModelParam", "OpenSdkStackLineModelParam", "OpenSdkStackModelParam", "OpenSdkSubTaskModelParam", "OpenSdkTaskChainModelParam"]
tags: ["param"]
---

<a id="param"></a>
# param

> 分区: 原生对象 · 条目: 18 · 原页锚点: `param`

## 目录

| 条目 | 说明 |
| --- | --- |
| [`OpenSdkAmrMeddleModelParam`](#opensdkamrmeddlemodelparam) | 字段总数 5，自身字段 5 个 |
| [`OpenSdkBinModelParam`](#opensdkbinmodelparam) | 字段总数 4，自身字段 4 个 |
| [`OpenSdkCarrierModelParam`](#opensdkcarriermodelparam) | 字段总数 4，自身字段 4 个 |
| [`OpenSdkCarrierTaskModelParam`](#opensdkcarriertaskmodelparam) | 字段总数 3，自身字段 3 个 |
| [`OpenSdkCrossMapTaskModelParam`](#opensdkcrossmaptaskmodelparam) | 字段总数 3，自身字段 3 个 |
| [`OpenSdkEqptInfoModelParam`](#opensdkeqptinfomodelparam) | 字段总数 3，自身字段 3 个 |
| [`OpenSdkLiftFloorModelParam`](#opensdkliftfloormodelparam) | 字段总数 3，自身字段 3 个 |
| [`OpenSdkMsgRcvModelParam`](#opensdkmsgrcvmodelparam) | 字段总数 3，自身字段 3 个 |
| [`OpenSdkMsgRcvThirdModelParam`](#opensdkmsgrcvthirdmodelparam) | 字段总数 3，自身字段 3 个 |
| [`OpenSdkMsgSendModelParam`](#opensdkmsgsendmodelparam) | 字段总数 3，自身字段 3 个 |
| [`OpenSdkMsgSendThirdModelParam`](#opensdkmsgsendthirdmodelparam) | 字段总数 3，自身字段 3 个 |
| [`OpenSdkResourceApplyModelParam`](#opensdkresourceapplymodelparam) | 字段总数 3，自身字段 3 个 |
| [`OpenSdkSlotLayerModelParam`](#opensdkslotlayermodelparam) | 字段总数 3，自身字段 3 个 |
| [`OpenSdkSlotModelParam`](#opensdkslotmodelparam) | 字段总数 4，自身字段 4 个 |
| [`OpenSdkStackLineModelParam`](#opensdkstacklinemodelparam) | 字段总数 3，自身字段 3 个 |
| [`OpenSdkStackModelParam`](#opensdkstackmodelparam) | 字段总数 3，自身字段 3 个 |
| [`OpenSdkSubTaskModelParam`](#opensdksubtaskmodelparam) | 字段总数 3，自身字段 3 个 |
| [`OpenSdkTaskChainModelParam`](#opensdktaskchainmodelparam) | 字段总数 3，自身字段 3 个 |

<a id="opensdkamrmeddlemodelparam"></a>
## OpenSdkAmrMeddleModelParam

| 项目 | 内容 |
| --- | --- |
| 字段总数 | 5 |
| 自身字段 | 5 个 |

| # | 字段名 | 类型 | 说明 |
| --- | --- | --- | --- |
| 1 | `operation` | String | 操作 |
| 2 | `sleepTime` | String | 仅operation为1时需要，休眠时间，单位秒 |
| 3 | `offlineWakeUpTime` | String | 仅operation为1时需要，若失联，过几分钟唤醒，单位秒 |
| 4 | `mapCode` | String |  |
| 5 | `amrCode` | String |  |

<a id="opensdkbinmodelparam"></a>
<a id="model-param-opensdkbinmodelparam"></a>
## OpenSdkBinModelParam

| 项目 | 内容 |
| --- | --- |
| 字段总数 | 4 |
| 自身字段 | 4 个 |

| # | 字段名 | 类型 | 说明 |
| --- | --- | --- | --- |
| 1 | `binParam` | [OpenSdkBinParam](../06-baseline/param.md#param-opensdkbinparam) |  |
| 2 | `dataLabel` | String |  |
| 3 | `likeFlag` | Boolean |  |
| 4 | `lockFlag` | Boolean |  |

<a id="opensdkcarriermodelparam"></a>
<a id="model-param-opensdkcarriermodelparam"></a>
## OpenSdkCarrierModelParam

| 项目 | 内容 |
| --- | --- |
| 字段总数 | 4 |
| 自身字段 | 4 个 |

| # | 字段名 | 类型 | 说明 |
| --- | --- | --- | --- |
| 1 | `carrierParam` | [OpenSdkCarrierParam](../06-baseline/param.md#param-opensdkcarrierparam) |  |
| 2 | `dataLabel` | String |  |
| 3 | `likeFlag` | Boolean |  |
| 4 | `lockFlag` | Boolean |  |

<a id="opensdkcarriertaskmodelparam"></a>
<a id="model-param-opensdkcarriertaskmodelparam"></a>
## OpenSdkCarrierTaskModelParam

| 项目 | 内容 |
| --- | --- |
| 字段总数 | 3 |
| 自身字段 | 3 个 |

| # | 字段名 | 类型 | 说明 |
| --- | --- | --- | --- |
| 1 | `carrierTaskParam` | [OpenSdkCarrierTaskParam](../06-baseline/param.md#param-opensdkcarriertaskparam) |  |
| 2 | `likeFlag` | Boolean |  |
| 3 | `lockFlag` | Boolean |  |

<a id="opensdkcrossmaptaskmodelparam"></a>
<a id="model-param-opensdkcrossmaptaskmodelparam"></a>
## OpenSdkCrossMapTaskModelParam

| 项目 | 内容 |
| --- | --- |
| 字段总数 | 3 |
| 自身字段 | 3 个 |

| # | 字段名 | 类型 | 说明 |
| --- | --- | --- | --- |
| 1 | `crossMapTaskParam` | [OpenSdkCrossMapTaskParam](../06-baseline/param.md#param-opensdkcrossmaptaskparam) |  |
| 2 | `likeFlag` | Boolean |  |
| 3 | `lockFlag` | Boolean |  |

<a id="opensdkeqptinfomodelparam"></a>
<a id="model-param-opensdkeqptinfomodelparam"></a>
## OpenSdkEqptInfoModelParam

| 项目 | 内容 |
| --- | --- |
| 字段总数 | 3 |
| 自身字段 | 3 个 |

| # | 字段名 | 类型 | 说明 |
| --- | --- | --- | --- |
| 1 | `eqpInfoParam` | [OpenSdkEqpInfoParam](../06-baseline/param.md#param-opensdkeqpinfoparam) |  |
| 2 | `likeFlag` | Boolean |  |
| 3 | `lockFlag` | Boolean |  |

<a id="opensdkliftfloormodelparam"></a>
<a id="model-param-opensdkliftfloormodelparam"></a>
## OpenSdkLiftFloorModelParam

| 项目 | 内容 |
| --- | --- |
| 字段总数 | 3 |
| 自身字段 | 3 个 |

| # | 字段名 | 类型 | 说明 |
| --- | --- | --- | --- |
| 1 | `liftFloorParam` | [OpenSdkLiftFloorParam](../06-baseline/param.md#param-opensdkliftfloorparam) |  |
| 2 | `likeFlag` | Boolean |  |
| 3 | `lockFlag` | Boolean |  |

<a id="opensdkmsgrcvmodelparam"></a>
<a id="model-param-opensdkmsgrcvmodelparam"></a>
## OpenSdkMsgRcvModelParam

| 项目 | 内容 |
| --- | --- |
| 字段总数 | 3 |
| 自身字段 | 3 个 |

| # | 字段名 | 类型 | 说明 |
| --- | --- | --- | --- |
| 1 | `msgRcvParam` | [OpenSdkMsgRcvParam](../06-baseline/param.md#param-opensdkmsgrcvparam) |  |
| 2 | `likeFlag` | Boolean |  |
| 3 | `lockFlag` | Boolean |  |

<a id="opensdkmsgrcvthirdmodelparam"></a>
<a id="model-param-opensdkmsgrcvthirdmodelparam"></a>
## OpenSdkMsgRcvThirdModelParam

| 项目 | 内容 |
| --- | --- |
| 字段总数 | 3 |
| 自身字段 | 3 个 |

| # | 字段名 | 类型 | 说明 |
| --- | --- | --- | --- |
| 1 | `msgRcvThirdParam` | [OpenSdkMsgRcvThirdParam](../06-baseline/param.md#param-opensdkmsgrcvthirdparam) |  |
| 2 | `likeFlag` | Boolean |  |
| 3 | `lockFlag` | Boolean |  |

<a id="opensdkmsgsendmodelparam"></a>
<a id="model-param-opensdkmsgsendmodelparam"></a>
## OpenSdkMsgSendModelParam

| 项目 | 内容 |
| --- | --- |
| 字段总数 | 3 |
| 自身字段 | 3 个 |

| # | 字段名 | 类型 | 说明 |
| --- | --- | --- | --- |
| 1 | `msgSendParam` | [OpenSdkMsgSendParam](../06-baseline/param.md#param-opensdkmsgsendparam) |  |
| 2 | `likeFlag` | Boolean |  |
| 3 | `lockFlag` | Boolean |  |

<a id="opensdkmsgsendthirdmodelparam"></a>
<a id="model-param-opensdkmsgsendthirdmodelparam"></a>
## OpenSdkMsgSendThirdModelParam

| 项目 | 内容 |
| --- | --- |
| 字段总数 | 3 |
| 自身字段 | 3 个 |

| # | 字段名 | 类型 | 说明 |
| --- | --- | --- | --- |
| 1 | `msgSendThirdParam` | [OpenSdkMsgSendThirdParam](../06-baseline/param.md#param-opensdkmsgsendthirdparam) |  |
| 2 | `likeFlag` | Boolean |  |
| 3 | `lockFlag` | Boolean |  |

<a id="opensdkresourceapplymodelparam"></a>
<a id="model-param-opensdkresourceapplymodelparam"></a>
## OpenSdkResourceApplyModelParam

| 项目 | 内容 |
| --- | --- |
| 字段总数 | 3 |
| 自身字段 | 3 个 |

| # | 字段名 | 类型 | 说明 |
| --- | --- | --- | --- |
| 1 | `resourceApplyParam` | [OpenSdkResourceApplyParam](../06-baseline/param.md#param-opensdkresourceapplyparam) |  |
| 2 | `likeFlag` | Boolean |  |
| 3 | `lockFlag` | Boolean |  |

<a id="opensdkslotlayermodelparam"></a>
<a id="model-param-opensdkslotlayermodelparam"></a>
## OpenSdkSlotLayerModelParam

| 项目 | 内容 |
| --- | --- |
| 字段总数 | 3 |
| 自身字段 | 3 个 |

| # | 字段名 | 类型 | 说明 |
| --- | --- | --- | --- |
| 1 | `slotLayerParam` | [OpenSdkSlotLayerParam](../06-baseline/param.md#param-opensdkslotlayerparam) |  |
| 2 | `likeFlag` | Boolean |  |
| 3 | `lockFlag` | Boolean |  |

<a id="opensdkslotmodelparam"></a>
<a id="model-param-opensdkslotmodelparam"></a>
## OpenSdkSlotModelParam

| 项目 | 内容 |
| --- | --- |
| 字段总数 | 4 |
| 自身字段 | 4 个 |

| # | 字段名 | 类型 | 说明 |
| --- | --- | --- | --- |
| 1 | `siteParam` | [OpenSdkSiteParam](../06-baseline/param.md#param-opensdksiteparam) |  |
| 2 | `dataLabel` | String |  |
| 3 | `likeFlag` | Boolean |  |
| 4 | `lockFlag` | Boolean |  |

<a id="opensdkstacklinemodelparam"></a>
<a id="model-param-opensdkstacklinemodelparam"></a>
## OpenSdkStackLineModelParam

| 项目 | 内容 |
| --- | --- |
| 字段总数 | 3 |
| 自身字段 | 3 个 |

| # | 字段名 | 类型 | 说明 |
| --- | --- | --- | --- |
| 1 | `stackLineStatusParam` | [OpenSdkStackLineStatusParam](../06-baseline/param.md#param-opensdkstacklinestatusparam) |  |
| 2 | `likeFlag` | Boolean |  |
| 3 | `lockFlag` | Boolean |  |

<a id="opensdkstackmodelparam"></a>
<a id="model-param-opensdkstackmodelparam"></a>
## OpenSdkStackModelParam

| 项目 | 内容 |
| --- | --- |
| 字段总数 | 3 |
| 自身字段 | 3 个 |

| # | 字段名 | 类型 | 说明 |
| --- | --- | --- | --- |
| 1 | `stackParam` | [OpenSdkStackParam](../06-baseline/param.md#param-opensdkstackparam) |  |
| 2 | `likeFlag` | Boolean |  |
| 3 | `lockFlag` | Boolean |  |

<a id="opensdksubtaskmodelparam"></a>
<a id="model-param-opensdksubtaskmodelparam"></a>
## OpenSdkSubTaskModelParam

| 项目 | 内容 |
| --- | --- |
| 字段总数 | 3 |
| 自身字段 | 3 个 |

| # | 字段名 | 类型 | 说明 |
| --- | --- | --- | --- |
| 1 | `subTaskParam` | [OpenSdkSubTaskParam](../06-baseline/param.md#param-opensdksubtaskparam) |  |
| 2 | `likeFlag` | Boolean |  |
| 3 | `lockFlag` | Boolean |  |

<a id="opensdktaskchainmodelparam"></a>
<a id="model-param-opensdktaskchainmodelparam"></a>
## OpenSdkTaskChainModelParam

| 项目 | 内容 |
| --- | --- |
| 字段总数 | 3 |
| 自身字段 | 3 个 |

| # | 字段名 | 类型 | 说明 |
| --- | --- | --- | --- |
| 1 | `taskChainParam` | [OpenSdkTaskChainParam](../06-baseline/param.md#param-opensdktaskchainparam) |  |
| 2 | `likeFlag` | Boolean |  |
| 3 | `lockFlag` | Boolean |  |
