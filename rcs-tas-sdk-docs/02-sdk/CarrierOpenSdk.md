---
title: "CarrierOpenSdk(载具SDK)"
section: "SDK"
type: category
source: "https://192.168.6.21/web/rcs/docs/sdk/#carrieropensdk-载具sdk"
items: ["getCarrier", "getCarrierType", "getCarrierInfoStructure", "getCarrierHeight", "hasTask", "unAssigned", "releaseCarrier", "bindCarrierToSite", "unbindFromSite", "unbindFromSiteOfCheckCarrierTask(3参数)", "unbindFromSiteOfCheckCarrierTask(4参数)", "bindCarrierToMat", "unbindFromMat", "enable", "disable", "freeCarrier", "replaceCarrier", "genTempCarrierCode", "getCarrierCount", "getCarrierNoByCarrierCode", "getCarrierStatus", "checkAndSaveCarrierTask", "findBoxFromPod", "findCarrierListFromPod", "findCarrierFromSlot", "checkPodCarrierBinHasTask", "checkBoxPodHasTask", "getPodBoxBinTaskNum", "getBoxPodTaskNum", "getPodIdleEmptyBinsNum", "getPodIdleEmptyBins", "checkPodEfStatus", "getCarrierTypeByCarrierInfo", "checkCarrierPosition", "isCarrierOnSite", "carrierHasAmrTask(3参数)", "carrierHasAmrTask(4参数)", "carrierHasAmrTaskLock", "carrierAmrTaskLock", "putDownAndFreeCarrier", "releaseCarrierAndCleanupResources", "isCarrierOnLiftWaitSite", "cancelTaskCarrierIsLift", "genTempCarrierStatusAndBin", "getCarrierByDataLabel", "updateDataLabelByCarrier", "findByParam", "unBindCarrierInBin", "unBindCarrierInSite"]
tags: ["Carrier", "Open", "Sdk", "载具SDK"]
---

<a id="carrieropensdk-载具sdk"></a>
# CarrierOpenSdk(载具SDK)

> 分区: SDK · 条目: 49 · 原页锚点: `carrieropensdk-载具sdk`

## 目录

| 条目 | 说明 |
| --- | --- |
| [`getCarrier`](#getcarrier) | 通过搬运对象编号转化为CarrierNo。 |
| [`getCarrierType`](#getcarriertype) | 通过载具编号获取载具类型编号。 |
| [`getCarrierInfoStructure`](#getcarrierinfostructure) | 通过载具类型编号获取载具结构。 |
| [`getCarrierHeight`](#getcarrierheight) | 通过载具类型编号获取载具高度。 |
| [`hasTask`](#hastask) | 载具是否有任务。 |
| [`unAssigned`](#unassigned) | 取消载具分配。 |
| [`releaseCarrier`](#releasecarrier) | 通过载具对象、任务链编号释放载具。 |
| [`bindCarrierToSite`](#bindcarriertosite) | 载具与站点绑定。 |
| [`unbindFromSite`](#unbindfromsite) | 载具与站点解绑。 |
| [`unbindFromSiteOfCheckCarrierTask(3参数)`](#unbindfromsiteofcheckcarriertask-3参数) | 载具与站点解绑（校验载具任务）。 |
| [`unbindFromSiteOfCheckCarrierTask(4参数)`](#unbindfromsiteofcheckcarriertask-4参数) | 载具与站点解绑（含堆叠数量）。 |
| [`bindCarrierToMat`](#bindcarriertomat) | 载具与物料绑定。 |
| [`unbindFromMat`](#unbindfrommat) | 载具与物料解绑。 |
| [`enable`](#enable) | 启用载具。 |
| [`disable`](#disable) | 禁用载具。 |
| [`freeCarrier`](#freecarrier) | 解锁货架，向RCS发送释放载具消息。 |
| [`replaceCarrier`](#replacecarrier) | 替换载具。 |
| [`genTempCarrierCode`](#gentempcarriercode) | 生成临时载具编号。 |
| [`getCarrierCount`](#getcarriercount) | 获取电梯接驳点载具数量。 |
| [`getCarrierNoByCarrierCode`](#getcarriernobycarriercode) | 通过载具编号获取载具。 |
| [`getCarrierStatus`](#getcarrierstatus) | 根据搬运对象编号获取载具状态。 |
| [`checkAndSaveCarrierTask`](#checkandsavecarriertask) | 判断载具任务是否已存在，不存在则增加记录。 |
| [`findBoxFromPod`](#findboxfrompod) | 查找货架上的料箱。 |
| [`findCarrierListFromPod`](#findcarrierlistfrompod) |  |
| [`findCarrierFromSlot`](#findcarrierfromslot) |  |
| [`checkPodCarrierBinHasTask`](#checkpodcarrierbinhastask) | 校验料箱是否有任务，已有任务，返回失败 |
| [`checkBoxPodHasTask`](#checkboxpodhastask) | 料箱是否有任务 |
| [`getPodBoxBinTaskNum`](#getpodboxbintasknum) | 获取货架上的料箱和仓位所有任务数。 |
| [`getBoxPodTaskNum`](#getboxpodtasknum) | 获取料箱所在货架的任务数量。 |
| [`getPodIdleEmptyBinsNum`](#getpodidleemptybinsnum) | 获取货架空闲仓位个数。 |
| [`getPodIdleEmptyBins`](#getpodidleemptybins) | 获取货架空闲仓位。 |
| [`checkPodEfStatus`](#checkpodefstatus) | 判断货架是否放满。 |
| [`getCarrierTypeByCarrierInfo`](#getcarriertypebycarrierinfo) | 获取料箱类型。 |
| [`checkCarrierPosition`](#checkcarrierposition) | 校验料箱位置，已经绑定了该料箱，或者料箱已举升，返回失败 |
| [`isCarrierOnSite`](#iscarrieronsite) | 载具是否在站点上。 |
| [`carrierHasAmrTask(3参数)`](#carrierhasamrtask-3参数) | 载具是否有该种类amr任务。 |
| [`carrierHasAmrTask(4参数)`](#carrierhasamrtask-4参数) | 载具是否有该种类amr任务（含中断类型）。 |
| [`carrierHasAmrTaskLock`](#carrierhasamrtasklock) |  |
| [`carrierAmrTaskLock`](#carrieramrtasklock) |  |
| [`putDownAndFreeCarrier`](#putdownandfreecarrier) | 放下载具。 |
| [`releaseCarrierAndCleanupResources`](#releasecarrierandcleanupresources) | 放下载具更新载具状态及堆叠信息。 |
| [`isCarrierOnLiftWaitSite`](#iscarrieronliftwaitsite) | 载具是否在电梯等待点。 |
| [`cancelTaskCarrierIsLift`](#canceltaskcarrierislift) | 取消任务后载具是否在车上。 |
| [`genTempCarrierStatusAndBin`](#gentempcarrierstatusandbin) |  |
| [`getCarrierByDataLabel`](#getcarrierbydatalabel) | 根据扩展字段获取载具状态。 |
| [`updateDataLabelByCarrier`](#updatedatalabelbycarrier) | 更新载具状态扩展值。 |
| [`findByParam`](#findbyparam) | 条件查询载具。 |
| [`unBindCarrierInBin`](#unbindcarrierinbin) | 解绑仓位上的载具。 |
| [`unBindCarrierInSite`](#unbindcarrierinsite) | 解绑站点上的载具。 |

<a id="getcarrier"></a>
## getCarrier

通过搬运对象编号转化为CarrierNo。

**sdk调用：** `carrierOpenSdk.getCarrier(carrierCode)`

**输入字段**

| 字段名 | 字段类型 | 解释 |
| --- | --- | --- |
| `carrierCode` | 字符串 | 载具编号 |

**输出字段**

| 字段类型 | 解释 |
| --- | --- |
| [OpenSdkCarrierNo](../06-baseline/info.md#info-opensdkcarrierno) | 载具对象 |

<a id="getcarriertype"></a>
## getCarrierType

通过载具编号获取载具类型编号。

**sdk调用：** `carrierOpenSdk.getCarrierType(carrierCode)`

**输入字段**

| 字段名 | 字段类型 | 解释 |
| --- | --- | --- |
| `carrierCode` | 字符串 | 载具编号 |

**输出字段**

| 字段类型 | 解释 |
| --- | --- |
| String | 载具类型编号 |

<a id="getcarrierinfostructure"></a>
## getCarrierInfoStructure

通过载具类型编号获取载具结构。

**sdk调用：** `carrierOpenSdk.getCarrierInfoStructure(carrierTypeCode)`

**输入字段**

| 字段名 | 字段类型 | 解释 |
| --- | --- | --- |
| `carrierTypeCode` | 字符串 | 载具类型编号 |

**输出字段**

| 字段类型 | 解释 |
| --- | --- |
| [OpenSdkCarrierInfoStructure](../06-baseline/info.md#info-opensdkcarrierinfostructure) | 载具结构对象 |

<a id="getcarrierheight"></a>
## getCarrierHeight

通过载具类型编号获取载具高度。

**sdk调用：** `carrierOpenSdk.getCarrierHeight(carrierTypeCode)`

**输入字段**

| 字段名 | 字段类型 | 解释 |
| --- | --- | --- |
| `carrierTypeCode` | 字符串 | 载具类型编号 |

**输出字段**

| 字段类型 | 解释 |
| --- | --- |
| Integer | 载具高度 |

<a id="hastask"></a>
## hasTask

载具是否有任务。

**sdk调用：** `carrierOpenSdk.hasTask(carrierCode)`

**输入字段**

| 字段名 | 字段类型 | 解释 |
| --- | --- | --- |
| `carrierCode` | 字符串 | 载具编号 |

**输出字段**

| 字段类型 | 解释 |
| --- | --- |
| int | 载具任务数 |

<a id="unassigned"></a>
## unAssigned

取消载具分配。

**sdk调用：** `carrierOpenSdk.unAssigned(carrierCode, businessKey)`

**输入字段**

| 字段名 | 字段类型 | 解释 |
| --- | --- | --- |
| `carrierCode` | 字符串 | 载具编号 |
| `businessKey` | 字符串 | 任务链编号 |

无返回值

<a id="releasecarrier"></a>
## releaseCarrier

通过载具对象、任务链编号释放载具。

**sdk调用：** `carrierOpenSdk.releaseCarrier(carrierNo, taskChainCode)`

**输入字段**

| 字段名 | 字段类型 | 解释 |
| --- | --- | --- |
| `carrierNo` | [OpenSdkCarrierNo](../06-baseline/info.md#info-opensdkcarrierno) | 载具对象 |
| `taskChainCode` | 字符串 | 任务单号 |

无返回值

<a id="bindcarriertosite"></a>
## bindCarrierToSite

载具与站点绑定。

**sdk调用：** `carrierOpenSdk.bindCarrierToSite(carrierType, carrierCode, siteCode, carrierDir)`

**输入字段**

| 字段名 | 字段类型 | 解释 |
| --- | --- | --- |
| `carrierType` | 字符串 | 载具类型 |
| `carrierCode` | 字符串 | 载具编号 |
| `siteCode` | 字符串 | 站点编号 |
| `carrierDir` | 字符串 | 载具方向 |

**输出字段**

| 字段类型 | 解释 |
| --- | --- |
| [OpenSdkBaseResult](../06-baseline/result.md#result-opensdkbaseresult) | 绑定结果 |

<a id="unbindfromsite"></a>
## unbindFromSite

载具与站点解绑。

**sdk调用：** `carrierOpenSdk.unbindFromSite(carrierCode, siteCode)`

**输入字段**

| 字段名 | 字段类型 | 解释 |
| --- | --- | --- |
| `carrierCode` | 字符串 | 载具编号 |
| `siteCode` | 字符串 | 站点编号 |

**输出字段**

| 字段类型 | 解释 |
| --- | --- |
| [OpenSdkBaseResult](../06-baseline/result.md#result-opensdkbaseresult) | 解绑结果 |

<a id="unbindfromsiteofcheckcarriertask-3参数"></a>
## unbindFromSiteOfCheckCarrierTask(3参数)

载具与站点解绑（校验载具任务）。

**sdk调用：** `carrierOpenSdk.unbindFromSiteOfCheckCarrierTask(carrierCode, siteCode, checkCarrierTask)`

**输入字段**

| 字段名 | 字段类型 | 解释 |
| --- | --- | --- |
| `carrierCode` | 字符串 | 载具编号 |
| `siteCode` | 字符串 | 站点编号 |
| `checkCarrierTask` | 字符串 | 是否校验载具任务 |

**输出字段**

| 字段类型 | 解释 |
| --- | --- |
| [OpenSdkBaseResult](../06-baseline/result.md#result-opensdkbaseresult) | 解绑结果 |

<a id="unbindfromsiteofcheckcarriertask-4参数"></a>
## unbindFromSiteOfCheckCarrierTask(4参数)

载具与站点解绑（含堆叠数量）。

**sdk调用：** `carrierOpenSdk.unbindFromSiteOfCheckCarrierTask(carrierCode, siteCode, checkCarrierTask, pileCount)`

**输入字段**

| 字段名 | 字段类型 | 解释 |
| --- | --- | --- |
| `carrierCode` | 字符串 | 载具编号 |
| `siteCode` | 字符串 | 站点编号 |
| `checkCarrierTask` | 字符串 | 是否校验载具任务 |
| `pileCount` | 字符串 | 堆叠数量 |

**输出字段**

| 字段类型 | 解释 |
| --- | --- |
| [OpenSdkBaseResult](../06-baseline/result.md#result-opensdkbaseresult) | 解绑结果 |

<a id="bindcarriertomat"></a>
## bindCarrierToMat

载具与物料绑定。

**sdk调用：** `carrierOpenSdk.bindCarrierToMat(carrierCode, matCode)`

**输入字段**

| 字段名 | 字段类型 | 解释 |
| --- | --- | --- |
| `carrierCode` | 字符串 | 载具编号 |
| `matCode` | 字符串 | 物料编号 |

**输出字段**

| 字段类型 | 解释 |
| --- | --- |
| [OpenSdkBaseResult](../06-baseline/result.md#result-opensdkbaseresult) | 绑定结果 |

<a id="unbindfrommat"></a>
## unbindFromMat

载具与物料解绑。

**sdk调用：** `carrierOpenSdk.unbindFromMat(carrierCode, matCode)`

**输入字段**

| 字段名 | 字段类型 | 解释 |
| --- | --- | --- |
| `carrierCode` | 字符串 | 载具编号 |
| `matCode` | 字符串 | 物料编号 |

**输出字段**

| 字段类型 | 解释 |
| --- | --- |
| [OpenSdkBaseResult](../06-baseline/result.md#result-opensdkbaseresult) | 解绑结果 |

<a id="enable"></a>
## enable

启用载具。

**sdk调用：** `carrierOpenSdk.enable(carrierCode)`

**输入字段**

| 字段名 | 字段类型 | 解释 |
| --- | --- | --- |
| `carrierCode` | 字符串 | 载具编号 |

**输出字段**

| 字段类型 | 解释 |
| --- | --- |
| boolean | 成功与否 |

<a id="disable"></a>
## disable

禁用载具。

**sdk调用：** `carrierOpenSdk.disable(carrierCode)`

**输入字段**

| 字段名 | 字段类型 | 解释 |
| --- | --- | --- |
| `carrierCode` | 字符串 | 载具编号 |

**输出字段**

| 字段类型 | 解释 |
| --- | --- |
| boolean | 成功与否 |

<a id="freecarrier"></a>
## freeCarrier

解锁货架，向RCS发送释放载具消息。

**sdk调用：** `carrierOpenSdk.freeCarrier(carrierCode, mapCode)`

**输入字段**

| 字段名 | 字段类型 | 解释 |
| --- | --- | --- |
| `carrierCode` | 字符串 | 载具编号 |
| `mapCode` | 字符串 | 地图编号 |

**输出字段**

| 字段类型 | 解释 |
| --- | --- |
| [OpenSdkBaseResult](../06-baseline/result.md#result-opensdkbaseresult) | 解锁结果 |

<a id="replacecarrier"></a>
## replaceCarrier

替换载具。

**sdk调用：** `carrierOpenSdk.replaceCarrier(carrierCode, replaceCarrierCode, mapCode, robotTaskCode)`

**输入字段**

| 字段名 | 字段类型 | 解释 |
| --- | --- | --- |
| `carrierCode` | 字符串 | 替换载具编号 |
| `replaceCarrierCode` | 字符串 | 被替换载具编号 |
| `mapCode` | 字符串 | 地图编号 |
| `robotTaskCode` | 字符串 | 任务编号 |

**输出字段**

| 字段类型 | 解释 |
| --- | --- |
| [OpenSdkBaseResult](../06-baseline/result.md#result-opensdkbaseresult) | 替换结果 |

<a id="gentempcarriercode"></a>
## genTempCarrierCode

生成临时载具编号。

**sdk调用：** `carrierOpenSdk.genTempCarrierCode()`

无入参

**输出字段**

| 字段类型 | 解释 |
| --- | --- |
| String | 临时载具编号 |

<a id="getcarriercount"></a>
## getCarrierCount

获取电梯接驳点载具数量。

**sdk调用：** `carrierOpenSdk.getCarrierCount(liftCode, floor)`

**输入字段**

| 字段名 | 字段类型 | 解释 |
| --- | --- | --- |
| `liftCode` | 字符串 | 电梯编号 |
| `floor` | Integer | 楼层 |

**输出字段**

| 字段类型 | 解释 |
| --- | --- |
| Integer | 载具数量 |

<a id="getcarriernobycarriercode"></a>
## getCarrierNoByCarrierCode

通过载具编号获取载具。

**sdk调用：** `carrierOpenSdk.getCarrierNoByCarrierCode(carrierCode, cascade)`

**输入字段**

| 字段名 | 字段类型 | 解释 |
| --- | --- | --- |
| `carrierCode` | 字符串 | 载具编号 |
| `cascade` | 布尔值 | 是否级联 |

**输出字段**

| 字段类型 | 解释 |
| --- | --- |
| [OpenSdkCarrierNo](../06-baseline/info.md#info-opensdkcarrierno) | 载具对象 |

<a id="getcarrierstatus"></a>
## getCarrierStatus

根据搬运对象编号获取载具状态。

**sdk调用：** `carrierOpenSdk.getCarrierStatus(carrierCode)`

**输入字段**

| 字段名 | 字段类型 | 解释 |
| --- | --- | --- |
| `carrierCode` | 字符串 | 载具编号 |

**输出字段**

| 字段类型 | 解释 |
| --- | --- |
| [OpenSdkCarrierStatusDTO](../07-native/dto.md#model-dto-opensdkcarrierstatusdto) | 载具状态对象 |

<a id="checkandsavecarriertask"></a>
## checkAndSaveCarrierTask

判断载具任务是否已存在，不存在则增加记录。

**sdk调用：** `carrierOpenSdk.checkAndSaveCarrierTask(carrierCode, carrierTypeCode, carrierCategory, endSlotCode, endSlotCategory, execution)`

**输入字段**

| 字段名 | 字段类型 | 解释 |
| --- | --- | --- |
| `carrierCode` | 字符串 | 载具编号 |
| `carrierTypeCode` | 字符串 | 载具类型编号 |
| `carrierCategory` | 字符串 | 载具分类 |
| `endSlotCode` | 字符串 | 终点存储对象编号 |
| `endSlotCategory` | 字符串 | 终点存储对象类型 |
| `execution` | DelegateExecution | 流程执行上下文 |

无返回值

<a id="findboxfrompod"></a>
## findBoxFromPod

查找货架上的料箱。

**sdk调用：** `carrierOpenSdk.findBoxFromPod(podCode)`

**输入字段**

| 字段名 | 字段类型 | 解释 |
| --- | --- | --- |
| `podCode` | 字符串 | 货架号 |

**输出字段**

| 字段类型 | 解释 |
| --- | --- |
| List&lt;[OpenSdkCarrierByStrategyDto](../06-baseline/info.md#info-opensdkcarrierbystrategydto)&gt; | 料箱集合 |

<a id="findcarrierlistfrompod"></a>
## findCarrierListFromPod

**sdk调用：** `carrierOpenSdk.findCarrierListFromPod(podCode)`

**输入字段**

| 字段名 | 字段类型 | 解释 |
| --- | --- | --- |
| `podCode` | 字符串 | 货架号 |

**输出字段**

| 字段类型 | 解释 |
| --- | --- |
| List&lt;[OpenSdkCarrierModel](../06-baseline/info.md#info-opensdkcarriermodel)&gt; |  |

<a id="findcarrierfromslot"></a>
## findCarrierFromSlot

**sdk调用：** `carrierOpenSdk.findCarrierFromSlot(slotCategory, slotCode)`

**输入字段**

| 字段名 | 字段类型 | 解释 |
| --- | --- | --- |
| `slotCategory` | 字符串 | 存储对象类型 |
| `slotCode` | 字符串 | 存储对象编号 |

**输出字段**

| 字段类型 | 解释 |
| --- | --- |
| [OpenSdkCarrierModel](../06-baseline/info.md#info-opensdkcarriermodel) |  |

<a id="checkpodcarrierbinhastask"></a>
## checkPodCarrierBinHasTask

校验料箱是否有任务，已有任务，返回失败

**sdk调用：** `carrierOpenSdk.checkPodCarrierBinHasTask(podCode)`

**输入字段**

| 字段名 | 字段类型 | 解释 |
| --- | --- | --- |
| `podCode` | 字符串 | 货架号 |

无返回值

<a id="checkboxpodhastask"></a>
## checkBoxPodHasTask

料箱是否有任务

**sdk调用：** `carrierOpenSdk.checkBoxPodHasTask(boxCode)`

**输入字段**

| 字段名 | 字段类型 | 解释 |
| --- | --- | --- |
| `boxCode` | 字符串 | 料箱号 |

无返回值

<a id="getpodboxbintasknum"></a>
## getPodBoxBinTaskNum

获取货架上的料箱和仓位所有任务数。

**sdk调用：** `carrierOpenSdk.getPodBoxBinTaskNum(podCode)`

**输入字段**

| 字段名 | 字段类型 | 解释 |
| --- | --- | --- |
| `podCode` | 字符串 | 货架号 |

**输出字段**

| 字段类型 | 解释 |
| --- | --- |
| Integer | 任务数量 |

<a id="getboxpodtasknum"></a>
## getBoxPodTaskNum

获取料箱所在货架的任务数量。

**sdk调用：** `carrierOpenSdk.getBoxPodTaskNum(boxCode)`

**输入字段**

| 字段名 | 字段类型 | 解释 |
| --- | --- | --- |
| `boxCode` | 字符串 | 料箱号 |

**输出字段**

| 字段类型 | 解释 |
| --- | --- |
| Integer | 任务数量 |

<a id="getpodidleemptybinsnum"></a>
## getPodIdleEmptyBinsNum

获取货架空闲仓位个数。

**sdk调用：** `carrierOpenSdk.getPodIdleEmptyBinsNum(podCode)`

**输入字段**

| 字段名 | 字段类型 | 解释 |
| --- | --- | --- |
| `podCode` | 字符串 | 货架号 |

**输出字段**

| 字段类型 | 解释 |
| --- | --- |
| Integer | 空闲仓位个数 |

<a id="getpodidleemptybins"></a>
## getPodIdleEmptyBins

获取货架空闲仓位。

**sdk调用：** `carrierOpenSdk.getPodIdleEmptyBins(podCode)`

**输入字段**

| 字段名 | 字段类型 | 解释 |
| --- | --- | --- |
| `podCode` | 字符串 | 货架号 |

**输出字段**

| 字段类型 | 解释 |
| --- | --- |
| List&lt;[OpenSdkBinStatusDTO](../07-native/dto.md#model-dto-opensdkbinstatusdto)&gt; | 空闲仓位集合 |

<a id="checkpodefstatus"></a>
## checkPodEfStatus

判断货架是否放满。

**sdk调用：** `carrierOpenSdk.checkPodEfStatus(podCode)`

**输入字段**

| 字段名 | 字段类型 | 解释 |
| --- | --- | --- |
| `podCode` | 字符串 | 货架号 |

**输出字段**

| 字段类型 | 解释 |
| --- | --- |
| boolean | 是否放满 |

<a id="getcarriertypebycarrierinfo"></a>
## getCarrierTypeByCarrierInfo

获取料箱类型。

**sdk调用：** `carrierOpenSdk.getCarrierTypeByCarrierInfo(carrierInfo)`

**输入字段**

| 字段名 | 字段类型 | 解释 |
| --- | --- | --- |
| `carrierInfo` | [OpenSdkCarrierInfo](../06-baseline/info.md#info-opensdkcarrierinfo) | 载具信息 |

**输出字段**

| 字段类型 | 解释 |
| --- | --- |
| String | 载具类型 |

<a id="checkcarrierposition"></a>
## checkCarrierPosition

校验料箱位置，已经绑定了该料箱，或者料箱已举升，返回失败

**sdk调用：** `carrierOpenSdk.checkCarrierPosition(carrierInfo)`

**输入字段**

| 字段名 | 字段类型 | 解释 |
| --- | --- | --- |
| `carrierInfo` | List&lt;[OpenSdkCarrierInfo](../06-baseline/info.md#info-opensdkcarrierinfo)&gt; | 载具信息列表 |

**输出字段**

| 字段类型 | 解释 |
| --- | --- |
| boolean | 是否通过 |

<a id="iscarrieronsite"></a>
## isCarrierOnSite

载具是否在站点上。

**sdk调用：** `carrierOpenSdk.isCarrierOnSite(carrierCode, siteCode)`

**输入字段**

| 字段名 | 字段类型 | 解释 |
| --- | --- | --- |
| `carrierCode` | 字符串 | 载具编号 |
| `siteCode` | 字符串 | 站点编号 |

**输出字段**

| 字段类型 | 解释 |
| --- | --- |
| boolean | 是否在站点 |

<a id="carrierhasamrtask-3参数"></a>
## carrierHasAmrTask(3参数)

载具是否有该种类amr任务。

**sdk调用：** `carrierOpenSdk.carrierHasAmrTask(carrierCode, exceptSubTaskCode, amrCategory)`

**输入字段**

| 字段名 | 字段类型 | 解释 |
| --- | --- | --- |
| `carrierCode` | 字符串 | 载具编号 |
| `exceptSubTaskCode` | 字符串 | 排除的子任务编号 |
| `amrCategory` | 字符串 | AMR种类 |

**输出字段**

| 字段类型 | 解释 |
| --- | --- |
| boolean | 是否有任务 |

<a id="carrierhasamrtask-4参数"></a>
## carrierHasAmrTask(4参数)

载具是否有该种类amr任务（含中断类型）。

**sdk调用：** `carrierOpenSdk.carrierHasAmrTask(carrierCode, exceptSubTaskCode, amrCategory, interrupt)`

**输入字段**

| 字段名 | 字段类型 | 解释 |
| --- | --- | --- |
| `carrierCode` | 字符串 | 载具编号 |
| `exceptSubTaskCode` | 字符串 | 排除的子任务编号 |
| `amrCategory` | 字符串 | AMR种类 |
| `interrupt` | Integer | 中断类型 |

**输出字段**

| 字段类型 | 解释 |
| --- | --- |
| boolean | 是否有任务 |

<a id="carrierhasamrtasklock"></a>
## carrierHasAmrTaskLock

**sdk调用：** `carrierOpenSdk.carrierHasAmrTaskLock(carrierCode, exceptSubTaskCode, amrCategory)`

**输入字段**

| 字段名 | 字段类型 | 解释 |
| --- | --- | --- |
| `carrierCode` | 字符串 | 载具编号 |
| `exceptSubTaskCode` | 字符串 | 排除的子任务编号 |
| `amrCategory` | 字符串 | AMR种类 |

**输出字段**

| 字段类型 | 解释 |
| --- | --- |
| ImmutablePair&lt;Boolean, Boolean&gt; | 载具是否有任务锁定 |

<a id="carrieramrtasklock"></a>
## carrierAmrTaskLock

**sdk调用：** `carrierOpenSdk.carrierAmrTaskLock(carrierCode, exceptSubTaskCode, amrCategory, interrupt)`

**输入字段**

| 字段名 | 字段类型 | 解释 |
| --- | --- | --- |
| `carrierCode` | 字符串 | 载具编号 |
| `exceptSubTaskCode` | 字符串 | 排除的子任务编号 |
| `amrCategory` | 字符串 | AMR种类 |
| `interrupt` | Integer | 中断类型 |

**输出字段**

| 字段类型 | 解释 |
| --- | --- |
| ImmutablePair&lt;Boolean, List&lt;[OpenSdkSubTask](../06-baseline/domain-models.md#domain-opensdksubtask)&gt;&gt; | 载具是否锁定，以及锁定的子任务 |

<a id="putdownandfreecarrier"></a>
## putDownAndFreeCarrier

放下载具。

**sdk调用：** `carrierOpenSdk.putDownAndFreeCarrier(carrierCode, mapCode)`

**输入字段**

| 字段名 | 字段类型 | 解释 |
| --- | --- | --- |
| `carrierCode` | 字符串 | 载具编号 |
| `mapCode` | 字符串 | 地图编号 |

无返回值

<a id="releasecarrierandcleanupresources"></a>
## releaseCarrierAndCleanupResources

放下载具更新载具状态及堆叠信息。

**sdk调用：** `carrierOpenSdk.releaseCarrierAndCleanupResources(carrierCode, mapCode)`

**输入字段**

| 字段名 | 字段类型 | 解释 |
| --- | --- | --- |
| `carrierCode` | 字符串 | 载具编号 |
| `mapCode` | 字符串 | 地图编号 |

无返回值

<a id="iscarrieronliftwaitsite"></a>
## isCarrierOnLiftWaitSite

载具是否在电梯等待点。

**sdk调用：** `carrierOpenSdk.isCarrierOnLiftWaitSite(carrierCode, liftCode, floor)`

**输入字段**

| 字段名 | 字段类型 | 解释 |
| --- | --- | --- |
| `carrierCode` | 字符串 | 载具编号 |
| `liftCode` | 字符串 | 电梯编号 |
| `floor` | Integer | 楼层 |

**输出字段**

| 字段类型 | 解释 |
| --- | --- |
| boolean |  |

<a id="canceltaskcarrierislift"></a>
## cancelTaskCarrierIsLift

取消任务后载具是否在车上。

**sdk调用：** `carrierOpenSdk.cancelTaskCarrierIsLift(reportTaskParam)`

**输入字段**

| 字段名 | 字段类型 | 解释 |
| --- | --- | --- |
| `reportTaskParam` | [OpenSdkTaskReport](../06-baseline/info.md#info-opensdktaskreport) | 任务报告参数 |

**输出字段**

| 字段类型 | 解释 |
| --- | --- |
| int | 0: 取消任务后载具未取到车上<br>1: 取消任务后载具在车上 |

<a id="gentempcarrierstatusandbin"></a>
## genTempCarrierStatusAndBin

**sdk调用：** `carrierOpenSdk.genTempCarrierStatusAndBin(carrierCode, carrierType)`

**输入字段**

| 字段名 | 字段类型 | 解释 |
| --- | --- | --- |
| `carrierCode` | 字符串 | 载具编号 |
| `carrierType` | 字符串 | 载具类型 |

**输出字段**

| 字段类型 | 解释 |
| --- | --- |
| [OpenSdkCarrierStatus](../06-baseline/domain-models.md#domain-opensdkcarrierstatus) |  |

<a id="getcarrierbydatalabel"></a>
## getCarrierByDataLabel

根据扩展字段获取载具状态。

**sdk调用：** `carrierOpenSdk.getCarrierByDataLabel(dataLabel, likeFlag)`

**输入字段**

| 字段名 | 字段类型 | 解释 |
| --- | --- | --- |
| `dataLabel` | 字符串 | 扩展值 |
| `likeFlag` | Boolean | 模糊查询 |

**输出字段**

| 字段类型 | 解释 |
| --- | --- |
| List&lt;[OpenSdkCarrierStatusDTO](../07-native/dto.md#model-dto-opensdkcarrierstatusdto)&gt; | 载具状态集合 |

<a id="updatedatalabelbycarrier"></a>
## updateDataLabelByCarrier

更新载具状态扩展值。

**sdk调用：** `carrierOpenSdk.updateDataLabelByCarrier(carrierCode, dataLabel)`

**输入字段**

| 字段名 | 字段类型 | 解释 |
| --- | --- | --- |
| `carrierCode` | 字符串 | 载具编号 |
| `dataLabel` | 字符串 | 扩展值 |

**输出字段**

| 字段类型 | 解释 |
| --- | --- |
| Boolean | 是否更新成功 |

<a id="findbyparam"></a>
## findByParam

条件查询载具。

**sdk调用：** `carrierOpenSdk.findByParam(param)`

**输入字段**

| 字段名 | 字段类型 | 解释 |
| --- | --- | --- |
| `param` | [OpenSdkCarrierModelParam](../07-native/param.md#model-param-opensdkcarriermodelparam) | 条件参数 |

**输出字段**

| 字段类型 | 解释 |
| --- | --- |
| List&lt;[OpenSdkCarrierInfoDTO](../07-native/dto.md#model-dto-opensdkcarrierinfodto)&gt; | 载具集合 |

<a id="unbindcarrierinbin"></a>
## unBindCarrierInBin

解绑仓位上的载具。

**sdk调用：** `carrierOpenSdk.unBindCarrierInBin(code, type)`

**输入字段**

| 字段名 | 字段类型 | 解释 |
| --- | --- | --- |
| `code` | 字符串 | 编号 |
| `type` | 字符串 | 1：载具编号 2：仓位编号 |

**输出字段**

| 字段类型 | 解释 |
| --- | --- |
| Boolean | 是否解绑成功 |

<a id="unbindcarrierinsite"></a>
## unBindCarrierInSite

解绑站点上的载具。

**sdk调用：** `carrierOpenSdk.unBindCarrierInSite(code, type)`

**输入字段**

| 字段名 | 字段类型 | 解释 |
| --- | --- | --- |
| `code` | 字符串 | 编号 |
| `type` | 字符串 | 1：载具编号 2：站点编号 |

**输出字段**

| 字段类型 | 解释 |
| --- | --- |
| Boolean | 是否解绑成功 |
