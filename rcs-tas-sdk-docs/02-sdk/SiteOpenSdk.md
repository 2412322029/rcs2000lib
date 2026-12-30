---
title: "SiteOpenSdk(站点SDK)"
section: "SDK"
type: category
source: "https://192.168.6.21/web/rcs/docs/sdk/#siteopensdk-站点sdk"
items: ["getSiteStatusByDataLabel", "updateDataLabelBySlot", "findByParam", "getDataLabelBySite", "getSiteCodesByArea", "getSlotNoBySite(单参数)", "getSlotNoBySite(双参数)", "getSlotNoByBin", "getSlotNoByTskReport", "releaseSite", "getSiteStatus", "getBySiteCode", "getSlotNo(SlotCategoryEnum)", "getSlotNo(String)", "getSlotNo(单字符串)", "enable", "disable", "getSite", "getSiteByBinCode", "getSlotModel", "getSlotNoByCodeOrName"]
tags: ["Site", "Open", "Sdk", "站点SDK"]
---

<a id="siteopensdk-站点sdk"></a>
# SiteOpenSdk(站点SDK)

> 分区: SDK · 条目: 21 · 原页锚点: `siteopensdk-站点sdk`

## 目录

| 条目 | 说明 |
| --- | --- |
| [`getSiteStatusByDataLabel`](#getsitestatusbydatalabel) | 根据扩展字段查询站点状态。 |
| [`updateDataLabelBySlot`](#updatedatalabelbyslot) | 更新站点状态扩展值。 |
| [`findByParam`](#findbyparam-4) | 条件查询站点。 |
| [`getDataLabelBySite`](#getdatalabelbysite) | 查询点位上扩展字段信息。 |
| [`getSiteCodesByArea`](#getsitecodesbyarea) | 获取区域内的所有站点。 |
| [`getSlotNoBySite(单参数)`](#getslotnobysite-单参数) | 通过站点编号获取存储对象。 |
| [`getSlotNoBySite(双参数)`](#getslotnobysite-双参数) | 通过站点编号获取存储对象（控制级联）。 |
| [`getSlotNoByBin`](#getslotnobybin) | 通过仓位编号获取存储对象。 |
| [`getSlotNoByTskReport`](#getslotnobytskreport) | 获取上一步任务的终点。 |
| [`releaseSite`](#releasesite) | 释放存储对象。 |
| [`getSiteStatus`](#getsitestatus) | 站点状态锁定功能。 |
| [`getBySiteCode`](#getbysitecode) | 通过站点编号获取站点。 |
| [`getSlotNo(SlotCategoryEnum)`](#getslotno-slotcategoryenum) | 通过站点或仓位获取存储对象。 |
| [`getSlotNo(String)`](#getslotno-string) | 通过存储对象类型和编号获取存储对象。 |
| [`getSlotNo(单字符串)`](#getslotno-单字符串) | 通过编号获取存储对象。 |
| [`enable`](#enable-1) | 启用站点。 |
| [`disable`](#disable-1) | 禁用站点。 |
| [`getSite`](#getsite) | 获取站点（仓位则获取仓位所在货架关联的站点）。 |
| [`getSiteByBinCode`](#getsitebybincode) | 根据仓位号获取站点编号。 |
| [`getSlotModel`](#getslotmodel) |  |
| [`getSlotNoByCodeOrName`](#getslotnobycodeorname) |  |

<a id="getsitestatusbydatalabel"></a>
## getSiteStatusByDataLabel

根据扩展字段查询站点状态。

**sdk调用：** `siteOpenSdk.getSiteStatusByDataLabel(dataLabel, likeFlag)`

**输入字段**

| 字段名 | 字段类型 | 解释 |
| --- | --- | --- |
| `dataLabel` | 字符串 | 扩展值 |
| `likeFlag` | Boolean | 模糊查询 |

**输出字段**

| 字段类型 | 解释 |
| --- | --- |
| List&lt;[OpenSdkSiteStatusDTO](../07-native/dto.md#model-dto-opensdksitestatusdto)&gt; | 站点状态集合 |

<a id="updatedatalabelbyslot"></a>
## updateDataLabelBySlot

更新站点状态扩展值。

**sdk调用：** `siteOpenSdk.updateDataLabelBySlot(siteCode, dataLabel)`

**输入字段**

| 字段名 | 字段类型 | 解释 |
| --- | --- | --- |
| `siteCode` | 字符串 | 站点编号或别名 |
| `dataLabel` | 字符串 | 扩展值 |

**输出字段**

| 字段类型 | 解释 |
| --- | --- |
| Boolean | 是否更新成功 |

<a id="findbyparam-4"></a>
## findByParam

条件查询站点。

**sdk调用：** `siteOpenSdk.findByParam(param)`

**输入字段**

| 字段名 | 字段类型 | 解释 |
| --- | --- | --- |
| `param` | [OpenSdkSlotModelParam](../07-native/param.md#model-param-opensdkslotmodelparam) | 条件参数 |

**输出字段**

| 字段类型 | 解释 |
| --- | --- |
| List&lt;[OpenSdkSlotDTO](../07-native/dto.md#model-dto-opensdkslotdto)&gt; | 站点集合 |

<a id="getdatalabelbysite"></a>
## getDataLabelBySite

查询点位上扩展字段信息。

**sdk调用：** `siteOpenSdk.getDataLabelBySite(siteCode)`

**输入字段**

| 字段名 | 字段类型 | 解释 |
| --- | --- | --- |
| `siteCode` | 字符串 | 站点编号或站点名称 |

**输出字段**

| 字段类型 | 解释 |
| --- | --- |
| String | 扩展字段信息 |

<a id="getsitecodesbyarea"></a>
## getSiteCodesByArea

获取区域内的所有站点。

**sdk调用：** `siteOpenSdk.getSiteCodesByArea(areaCode)`

**输入字段**

| 字段名 | 字段类型 | 解释 |
| --- | --- | --- |
| `areaCode` | 字符串 | 区域编号 |

**输出字段**

| 字段类型 | 解释 |
| --- | --- |
| `List<String>` | 站点编号集合 |

<a id="getslotnobysite-单参数"></a>
## getSlotNoBySite(单参数)

通过站点编号获取存储对象。

**sdk调用：** `siteOpenSdk.getSlotNoBySite(siteCode)`

**输入字段**

| 字段名 | 字段类型 | 解释 |
| --- | --- | --- |
| `siteCode` | 字符串 | 站点编号 |

**输出字段**

| 字段类型 | 解释 |
| --- | --- |
| [OpenSdkSlotNo](../06-baseline/info.md#info-opensdkslotno) | 存储对象 |

<a id="getslotnobysite-双参数"></a>
## getSlotNoBySite(双参数)

通过站点编号获取存储对象（控制级联）。

**sdk调用：** `siteOpenSdk.getSlotNoBySite(siteCode, cascade)`

**输入字段**

| 字段名 | 字段类型 | 解释 |
| --- | --- | --- |
| `siteCode` | 字符串 | 站点编号 |
| `cascade` | 布尔值 | true获取全部信息 false基础信息 |

**输出字段**

| 字段类型 | 解释 |
| --- | --- |
| [OpenSdkSlotNo](../06-baseline/info.md#info-opensdkslotno) | 存储对象 |

<a id="getslotnobybin"></a>
## getSlotNoByBin

通过仓位编号获取存储对象。

**sdk调用：** `siteOpenSdk.getSlotNoByBin(binCode)`

**输入字段**

| 字段名 | 字段类型 | 解释 |
| --- | --- | --- |
| `binCode` | 字符串 | 仓位编号 |

**输出字段**

| 字段类型 | 解释 |
| --- | --- |
| [OpenSdkSlotNo](../06-baseline/info.md#info-opensdkslotno) | 存储对象 |

<a id="getslotnobytskreport"></a>
## getSlotNoByTskReport

获取上一步任务的终点。

**sdk调用：** `siteOpenSdk.getSlotNoByTskReport(taskReport)`

**输入字段**

| 字段名 | 字段类型 | 解释 |
| --- | --- | --- |
| `taskReport` | [OpenSdkTaskReport](../06-baseline/info.md#info-opensdktaskreport) | 任务报告对象 |

**输出字段**

| 字段类型 | 解释 |
| --- | --- |
| [OpenSdkSlotNo](../06-baseline/info.md#info-opensdkslotno) | 存储对象 |

<a id="releasesite"></a>
## releaseSite

释放存储对象。

**sdk调用：** `siteOpenSdk.releaseSite(slot, taskChainCode)`

**输入字段**

| 字段名 | 字段类型 | 解释 |
| --- | --- | --- |
| `slot` | [OpenSdkSlotNo](../06-baseline/info.md#info-opensdkslotno) | 存储对象 |
| `taskChainCode` | 字符串 | 任务单号 |

无返回值

<a id="getsitestatus"></a>
## getSiteStatus

站点状态锁定功能。

**sdk调用：** `siteOpenSdk.getSiteStatus(siteCode)`

**输入字段**

| 字段名 | 字段类型 | 解释 |
| --- | --- | --- |
| `siteCode` | 字符串 | 站点编号 |

**输出字段**

| 字段类型 | 解释 |
| --- | --- |
| [OpenSdkSiteStatus](../06-baseline/domain-models.md#domain-opensdksitestatus) | 站点状态 |

<a id="getbysitecode"></a>
## getBySiteCode

通过站点编号获取站点。

**sdk调用：** `siteOpenSdk.getBySiteCode(siteCode)`

**输入字段**

| 字段名 | 字段类型 | 解释 |
| --- | --- | --- |
| `siteCode` | 字符串 | 站点编号 |

**输出字段**

| 字段类型 | 解释 |
| --- | --- |
| [OpenSdkSite](../06-baseline/domain-models.md#domain-opensdksite) | 站点对象 |

<a id="getslotno-slotcategoryenum"></a>
## getSlotNo(SlotCategoryEnum)

通过站点或仓位获取存储对象。

**sdk调用：** `siteOpenSdk.getSlotNo(slotCategory, slotCode, cascade)`

**输入字段**

| 字段名 | 字段类型 | 解释 |
| --- | --- | --- |
| `slotCategory` | [OpenSdkSlotCategoryEnum](../06-baseline/enums.md#enum-opensdkslotcategoryenum) | 存储对象类型 |
| `slotCode` | 字符串 | 存储对象编号 |
| `cascade` | 布尔值 | 是否级联 |

**输出字段**

| 字段类型 | 解释 |
| --- | --- |
| [OpenSdkSlotNo](../06-baseline/info.md#info-opensdkslotno) | 存储对象 |

<a id="getslotno-string"></a>
## getSlotNo(String)

通过存储对象类型和编号获取存储对象。

**sdk调用：** `siteOpenSdk.getSlotNo(slotCategory, slotCode, cascade)`

**输入字段**

| 字段名 | 字段类型 | 解释 |
| --- | --- | --- |
| `slotCategory` | 字符串 | 存储对象类型 |
| `slotCode` | 字符串 | 存储对象编号 |
| `cascade` | 布尔值 | 是否级联 |

**输出字段**

| 字段类型 | 解释 |
| --- | --- |
| [OpenSdkSlotNo](../06-baseline/info.md#info-opensdkslotno) | 存储对象 |

<a id="getslotno-单字符串"></a>
## getSlotNo(单字符串)

通过编号获取存储对象。

**sdk调用：** `siteOpenSdk.getSlotNo(slotCode, cascade)`

**输入字段**

| 字段名 | 字段类型 | 解释 |
| --- | --- | --- |
| `slotCode` | 字符串 | 存储对象编号 |
| `cascade` | 布尔值 | 是否级联 |

**输出字段**

| 字段类型 | 解释 |
| --- | --- |
| [OpenSdkSlotNo](../06-baseline/info.md#info-opensdkslotno) | 存储对象 |

<a id="enable-1"></a>
## enable

启用站点。

**sdk调用：** `siteOpenSdk.enable(slotCode, slotCategory)`

**输入字段**

| 字段名 | 字段类型 | 解释 |
| --- | --- | --- |
| `slotCode` | 字符串 | 存储对象编号 |
| `slotCategory` | 字符串 | 存储对象类型 |

**输出字段**

| 字段类型 | 解释 |
| --- | --- |
| boolean | 是否成功 |

<a id="disable-1"></a>
## disable

禁用站点。

**sdk调用：** `siteOpenSdk.disable(slotCode, slotCategory)`

**输入字段**

| 字段名 | 字段类型 | 解释 |
| --- | --- | --- |
| `slotCode` | 字符串 | 存储对象编号 |
| `slotCategory` | 字符串 | 存储对象类型 |

**输出字段**

| 字段类型 | 解释 |
| --- | --- |
| boolean | 是否成功 |

<a id="getsite"></a>
## getSite

获取站点（仓位则获取仓位所在货架关联的站点）。

**sdk调用：** `siteOpenSdk.getSite(slotCategory, slotCode)`

**输入字段**

| 字段名 | 字段类型 | 解释 |
| --- | --- | --- |
| `slotCategory` | 字符串 | 存储对象类型 |
| `slotCode` | 字符串 | 存储对象编号 |

**输出字段**

| 字段类型 | 解释 |
| --- | --- |
| [OpenSdkSite](../06-baseline/domain-models.md#domain-opensdksite) | 站点对象 |

<a id="getsitebybincode"></a>
## getSiteByBinCode

根据仓位号获取站点编号。

**sdk调用：** `siteOpenSdk.getSiteByBinCode(binCode)`

**输入字段**

| 字段名 | 字段类型 | 解释 |
| --- | --- | --- |
| `binCode` | 字符串 | 仓位编号 |

**输出字段**

| 字段类型 | 解释 |
| --- | --- |
| [OpenSdkSite](../06-baseline/domain-models.md#domain-opensdksite) | 站点对象 |

<a id="getslotmodel"></a>
## getSlotModel

**sdk调用：** `siteOpenSdk.getSlotModel(slotCode)`

**输入字段**

| 字段名 | 字段类型 | 解释 |
| --- | --- | --- |
| `slotCode` | 字符串 | 存储对象编号 |

**输出字段**

| 字段类型 | 解释 |
| --- | --- |
| [OpenSdkSlotModel](../06-baseline/info.md#info-opensdkslotmodel) |  |

<a id="getslotnobycodeorname"></a>
## getSlotNoByCodeOrName

**sdk调用：** `siteOpenSdk.getSlotNoByCodeOrName(slotCode, cascade)`

**输入字段**

| 字段名 | 字段类型 | 解释 |
| --- | --- | --- |
| `slotCode` | 字符串 | 存储对象编号或名称 |
| `cascade` | 布尔值 | 是否级联 |

**输出字段**

| 字段类型 | 解释 |
| --- | --- |
| [OpenSdkSlotNo](../06-baseline/info.md#info-opensdkslotno) |  |
