---
title: "数据模型实体类"
section: "基线类封装"
type: category
source: "https://192.168.6.21/web/rcs/docs/sdk/#数据模型实体类"
items: ["OpenSdkAlarmLogMin", "OpenSdkAlarmType", "OpenSdkAmr", "OpenSdkAmrBusinessStatus", "OpenSdkAmrStatus", "OpenSdkAmrType", "OpenSdkArea", "OpenSdkBeeper", "OpenSdkBeeperItem", "OpenSdkBin", "OpenSdkBinRelation", "OpenSdkBinStatus", "OpenSdkBinType", "OpenSdkCarrier", "OpenSdkCarrierStatus", "OpenSdkCarrierType", "OpenSdkCarrierTypeInfo", "OpenSdkChannel", "OpenSdkChargeStrategy", "OpenSdkElcMap", "OpenSdkEqpInfo", "OpenSdkFieldExt", "OpenSdkFieldExtValue", "OpenSdkLabel", "OpenSdkLabelRelation", "OpenSdkLift", "OpenSdkLiftFloor", "OpenSdkLiftFloorStatus", "OpenSdkLiftWaitSite", "OpenSdkMsgRcv", "OpenSdkMsgRcvThird", "OpenSdkMsgSend", "OpenSdkMsgSendThird", "OpenSdkRack", "OpenSdkResourceApply", "OpenSdkResourceRelation", "OpenSdkResourceRelease", "OpenSdkRouteInfo", "OpenSdkServer", "OpenSdkSite", "OpenSdkSiteStatus", "OpenSdkSlamMap", "OpenSdkSlotLayer", "OpenSdkStack", "OpenSdkStackDetail", "OpenSdkStackLineStatus", "OpenSdkStackStatus", "OpenSdkSubTask", "OpenSdkTaskChain"]
tags: ["数据模型实体类"]
---

<a id="数据模型实体类"></a>
# 数据模型实体类

> 分区: 基线类封装 · 条目: 49 · 原页锚点: `数据模型实体类`

## 目录

| 条目 | 说明 |
| --- | --- |
| [`OpenSdkAlarmLogMin`](#opensdkalarmlogmin) | 基线类：robot.glory.cms.domain.AlarmLogMin |
| [`OpenSdkAlarmType`](#opensdkalarmtype) | 基线类：robot.glory.cms.domain.AlarmType |
| [`OpenSdkAmr`](#opensdkamr) | 基线类：robot.glory.cms.domain.Amr |
| [`OpenSdkAmrBusinessStatus`](#opensdkamrbusinessstatus) | 基线类：robot.glory.tas.module.status.domain.AmrBusinessStatus |
| [`OpenSdkAmrStatus`](#opensdkamrstatus) | 基线类：robot.glory.cms.domain.AmrStatus |
| [`OpenSdkAmrType`](#opensdkamrtype) | 基线类：robot.glory.cms.domain.AmrType |
| [`OpenSdkArea`](#opensdkarea) | 基线类：robot.glory.cms.domain.Area |
| [`OpenSdkBeeper`](#opensdkbeeper) | 基线类：robot.glory.cms.domain.Beeper |
| [`OpenSdkBeeperItem`](#opensdkbeeperitem) | 基线类：robot.glory.cms.domain.BeeperItem |
| [`OpenSdkBin`](#opensdkbin) | 基线类：robot.glory.cms.domain.Bin |
| [`OpenSdkBinRelation`](#opensdkbinrelation) | 基线类：robot.glory.cms.domain.BinRelation |
| [`OpenSdkBinStatus`](#opensdkbinstatus) | 基线类：robot.glory.tas.module.status.domain.BinStatus |
| [`OpenSdkBinType`](#opensdkbintype) | 基线类：robot.glory.cms.domain.BinType |
| [`OpenSdkCarrier`](#opensdkcarrier) | 基线类：robot.glory.cms.domain.Carrier |
| [`OpenSdkCarrierStatus`](#opensdkcarrierstatus) | 基线类：robot.glory.tas.module.status.domain.CarrierStatus |
| [`OpenSdkCarrierType`](#opensdkcarriertype) | 基线类：robot.glory.cms.domain.CarrierType |
| [`OpenSdkCarrierTypeInfo`](#opensdkcarriertypeinfo) | 基线类：robot.glory.cms.domain.CarrierTypeInfo |
| [`OpenSdkChannel`](#opensdkchannel) | 基线类：robot.glory.cms.domain.Channel |
| [`OpenSdkChargeStrategy`](#opensdkchargestrategy) | 基线类：robot.glory.cms.domain.ChargeStrategy |
| [`OpenSdkElcMap`](#opensdkelcmap) | 基线类：robot.glory.cms.domain.ElcMap |
| [`OpenSdkEqpInfo`](#opensdkeqpinfo) | 基线类：robot.glory.cms.domain.EqpInfo |
| [`OpenSdkFieldExt`](#opensdkfieldext) | 基线类：robot.glory.cms.domain.FieldExt |
| [`OpenSdkFieldExtValue`](#opensdkfieldextvalue) | 基线类：robot.glory.cms.domain.FieldExtValue |
| [`OpenSdkLabel`](#opensdklabel) | 基线类：robot.glory.cms.module.label.domain.Label |
| [`OpenSdkLabelRelation`](#opensdklabelrelation) | 基线类：robot.glory.cms.module.label.domain.LabelRelation |
| [`OpenSdkLift`](#opensdklift) | 基线类：robot.glory.cms.domain.Lift |
| [`OpenSdkLiftFloor`](#opensdkliftfloor) | 基线类：robot.glory.cms.domain.LiftFloor |
| [`OpenSdkLiftFloorStatus`](#opensdkliftfloorstatus) | 基线类：robot.glory.tas.module.status.domain.LiftFloorStatus |
| [`OpenSdkLiftWaitSite`](#opensdkliftwaitsite) | 基线类：robot.glory.cms.domain.LiftWaitSite |
| [`OpenSdkMsgRcv`](#opensdkmsgrcv) | 基线类：robot.glory.tas.module.msg.domain.MsgRcv |
| [`OpenSdkMsgRcvThird`](#opensdkmsgrcvthird) | 基线类：robot.glory.tas.module.msg.domain.MsgRcvThird |
| [`OpenSdkMsgSend`](#opensdkmsgsend) | 基线类：robot.glory.tas.module.msg.domain.MsgSend |
| [`OpenSdkMsgSendThird`](#opensdkmsgsendthird) | 基线类：robot.glory.tas.module.msg.domain.MsgSendThird |
| [`OpenSdkRack`](#opensdkrack) | 基线类：robot.glory.cms.domain.Rack |
| [`OpenSdkResourceApply`](#opensdkresourceapply) | 基线类：robot.glory.tas.module.status.domain.ResourceApply |
| [`OpenSdkResourceRelation`](#opensdkresourcerelation) | 基线类：robot.glory.cms.domain.ResourceRelation |
| [`OpenSdkResourceRelease`](#opensdkresourcerelease) | 基线类：robot.glory.tas.module.status.domain.ResourceRelease |
| [`OpenSdkRouteInfo`](#opensdkrouteinfo) | 基线类：robot.glory.cms.domain.RouteInfo |
| [`OpenSdkServer`](#opensdkserver) | 基线类：robot.glory.cms.domain.Server |
| [`OpenSdkSite`](#opensdksite) | 基线类：robot.glory.cms.domain.Site |
| [`OpenSdkSiteStatus`](#opensdksitestatus) | 基线类：robot.glory.tas.module.status.domain.SiteStatus |
| [`OpenSdkSlamMap`](#opensdkslammap) | 基线类：robot.glory.cms.domain.SlamMap |
| [`OpenSdkSlotLayer`](#opensdkslotlayer) | 基线类：robot.glory.tas.module.status.domain.SlotLayer |
| [`OpenSdkStack`](#opensdkstack) | 基线类：robot.glory.cms.domain.Stack |
| [`OpenSdkStackDetail`](#opensdkstackdetail) | 基线类：robot.glory.cms.domain.StackDetail |
| [`OpenSdkStackLineStatus`](#opensdkstacklinestatus) | 基线类：robot.glory.tas.module.status.domain.StackLineStatus |
| [`OpenSdkStackStatus`](#opensdkstackstatus) | 基线类：robot.glory.tas.module.status.domain.StackStatus |
| [`OpenSdkSubTask`](#opensdksubtask) | 基线类：robot.glory.tas.module.task.domain.SubTask |
| [`OpenSdkTaskChain`](#opensdktaskchain) | 基线类：robot.glory.tas.module.task.domain.TaskChain |

<a id="opensdkalarmlogmin"></a>
<a id="domain-opensdkalarmlogmin"></a>
## OpenSdkAlarmLogMin

基线类：`robot.glory.cms.domain.AlarmLogMin`

| 项目 | 内容 |
| --- | --- |
| 字段总数 | 19 |
| 继承来源 | `AlarmLogMin` |

| # | 字段名 | 类型 | 说明 |
| --- | --- | --- | --- |
| 1 | `id` | Integer | ID |
| 2 | `mainTypeCode` | Integer | 告警主类型编号 |
| 3 | `minorTypeCode` | Long | 告警子类型编号 |
| 4 | `alarmModule` | Integer | 告警模块编号 |
| 5 | `sourceCode` | String | 告警源编号 |
| 6 | `alarmGuid` | String | 告警服务器UUID |
| 7 | `alarmX` | Integer | 告警x坐标 |
| 8 | `alarmY` | Integer | 告警y坐标 |
| 9 | `beginDate` | OffsetDateTime | 告警开始时间 |
| 10 | `content` | String | 告警内容 |
| 11 | `orgCode` | String | 组织编号 |
| 12 | `elcMapCode` | String | 地图编号 |
| 13 | `param1` | String | 参数1(一般指任务编号) |
| 14 | `param2` | String | 参数2(一般指AMR编号) |
| 15 | `informFlag` | Integer | 是否已通知 |
| 16 | `createUser` | String | 创建人 |
| 17 | `createTime` | OffsetDateTime | 创建时间 |
| 18 | `updateUser` | String | 更新人 |
| 19 | `updateTime` | OffsetDateTime | 更新时间 |

<a id="opensdkalarmtype"></a>
<a id="domain-opensdkalarmtype"></a>
## OpenSdkAlarmType

基线类：`robot.glory.cms.domain.AlarmType`

| 项目 | 内容 |
| --- | --- |
| 字段总数 | 19 |
| 继承来源 | `AlarmType` |

| # | 字段名 | 类型 | 说明 |
| --- | --- | --- | --- |
| 1 | `id` | Integer | ID |
| 2 | `alarmTypeCode` | Long | 告警类型编号 |
| 3 | `alarmTypeName` | String | 告警类型名称 |
| 4 | `alarmClassification` | Integer | 告警分类 0--故障、1--日志、2--告警 |
| 5 | `parentCode` | Integer | 父编号 |
| 6 | `typeCode` | Integer | 类型编号 |
| 7 | `endInterval` | Integer | 结束时间间隔 |
| 8 | `filterInterval` | Integer | 过滤时间间隔 |
| 9 | `clientShow` | Integer | 监控客户端是否显示（日志告警才有） 1 显示，0不显示 |
| 10 | `notifyThird` | Integer | 告警是否通知第三方(ams能力集中配置url,由ams通知) |
| 11 | `insertToWeb` | Integer | 告警是否插入到数据库 |
| 12 | `isTrouble` | String | 是否硬件相关 |
| 13 | `solution` | String | 告警是否插入到数据库 解决方法 |
| 14 | `remark` | String | 告警是否插入到数据库 备注 |
| 15 | `createUser` | String | 告警是否插入到数据库 创建人 |
| 16 | `createTime` | OffsetDateTime | 告警是否插入到数据库 创建时间 |
| 17 | `updateUser` | String | 告警是否插入到数据库 更新人 |
| 18 | `updateTime` | OffsetDateTime | 告警是否插入到数据库 更新时间 |
| 19 | `defaultFlag` | Integer | 告警是否插入到数据库 属性(1默认0自定义) |

<a id="opensdkamr"></a>
<a id="domain-opensdkamr"></a>
## OpenSdkAmr

基线类：`robot.glory.cms.domain.Amr`

| 项目 | 内容 |
| --- | --- |
| 字段总数 | 30 |
| 继承来源 | `Amr` |

| # | 字段名 | 类型 | 说明 |
| --- | --- | --- | --- |
| 1 | `amrCode` | String | 编号 |
| 2 | `amrName` | String | 名称 |
| 3 | `typeCode` | String | 类型编号 |
| 4 | `orgCode` | String | 组织编号 |
| 5 | `mapCode` | String | 地图编号 |
| 6 | `currentMapCode` | String | 当前所在地图 |
| 7 | `navType` | String | 导航类型(二维码,激光,纹理) |
| 8 | `ip` | String | IP |
| 9 | `port` | Integer | 端口 |
| 10 | `serialNo` | String | 序列号 |
| 11 | `amrRealVersion` | String | 车版本(实车) |
| 12 | `status` | Integer | 排除状态 |
| 13 | `capabilitySet` | String | 能力集(JSON格式) |
| 14 | `versionIgnore` | Integer | 是否忽略版本 |
| 15 | `sendBackupMsgTime` | OffsetDateTime | 该小车上次发送下载备份文件消息时间 |
| 16 | `downloadBackupTime` | OffsetDateTime | 该小车上次成功下载备份文件时间 |
| 17 | `backupFileName` | String | 该小车上次成功下载备份文件名称 |
| 18 | `mapQualityReport` | Integer | 是否上报地图质量 1是 0否 |
| 19 | `mapQualityReportFrep` | Integer | 地图质量采集频率 |
| 20 | `amrUpgradeInfo` | String | 车升级信息(JSON) |
| 21 | `connectType` | String | 网络接入方式 |
| 22 | `remark` | String | 备注 |
| 23 | `createUser` | String | 创建人 |
| 24 | `createTime` | OffsetDateTime | 创建时间 |
| 25 | `updateUser` | String | 更新人 |
| 26 | `updateTime` | OffsetDateTime | 更新时间 |
| 27 | `maintenanceTotalInfo` | String | 维保总体信息 |
| 28 | `amrMainVersion` | String | 主控版本 |
| 29 | `maintainReminded` | String | 是否需要维保 |
| 30 | `checkedSlamMapCode` | String | 校验的SLAM地图 |

<a id="opensdkamrbusinessstatus"></a>
<a id="domain-opensdkamrbusinessstatus"></a>
## OpenSdkAmrBusinessStatus

基线类：`robot.glory.tas.module.status.domain.AmrBusinessStatus`

| 项目 | 内容 |
| --- | --- |
| 字段总数 | 13 |
| 继承来源 | `AmrBusinessStatus` |

| # | 字段名 | 类型 | 说明 |
| --- | --- | --- | --- |
| 1 | `amrCode` | String | 车号，一个车可能会有多条记录，如CTU，后续RCS才支持多个锁，先按一把锁实现 |
| 2 | `amrTypeCode` | String | AMR类型编号 |
| 3 | `currentMapCode` | String | 小车当前所在地图,，暂时还是先用amr里面的所在地图，该字段只记录未使用 |
| 4 | `executeStatus` | String | 执行状态，空闲、锁定中,后续看情况增加取货中、送货中等状态 |
| 5 | `lockSource` | String | 锁定源，任务单 |
| 6 | `subLockSource` | String | 子锁定源，子任务单 |
| 7 | `slotCategory` | String | 存储对象种类 |
| 8 | `slotCode` | String | 存储对象编号 |
| 9 | `dataLabel` | String | 自定义数据标签 |
| 10 | `createTime` | OffsetDateTime | 自定义数据标签 |
| 11 | `updateTime` | OffsetDateTime | 自定义数据标签 |
| 12 | `createUser` | String | 自定义数据标签 |
| 13 | `updateUser` | String | 自定义数据标签 |

<a id="opensdkamrstatus"></a>
<a id="domain-opensdkamrstatus"></a>
## OpenSdkAmrStatus

基线类：`robot.glory.cms.domain.AmrStatus`

| 项目 | 内容 |
| --- | --- |
| 字段总数 | 12 |
| 继承来源 | `AmrStatus` |

| # | 字段名 | 类型 | 说明 |
| --- | --- | --- | --- |
| 1 | `id` | Integer | ID |
| 2 | `amrStatusCode` | String | 状态值 |
| 3 | `amrStatusName` | String | 状态名称 |
| 4 | `amrStatusDes` | String | 状态描述 |
| 5 | `orgCode` | String | 组织编号 |
| 6 | `amrStatusTypeCode` | String | 状态类型(1小车状态2任务状态3无线充电状态) |
| 7 | `abnormalFlag` | Integer | 是否异常(0正常1异常) |
| 8 | `defaultFlag` | Integer | 属性(1默认0自定义) |
| 9 | `createUser` | String | 创建人 |
| 10 | `createTime` | OffsetDateTime | 创建时间 |
| 11 | `updateUser` | String | 更新人 |
| 12 | `updateTime` | OffsetDateTime | 更新时间 |

<a id="opensdkamrtype"></a>
<a id="domain-opensdkamrtype"></a>
## OpenSdkAmrType

基线类：`robot.glory.cms.domain.AmrType`

| 项目 | 内容 |
| --- | --- |
| 字段总数 | 23 |
| 继承来源 | `AmrType` |

| # | 字段名 | 类型 | 说明 |
| --- | --- | --- | --- |
| 1 | `amrTypeCode` | String | 类型编号 |
| 2 | `amrTypeName` | String | 类型名称 |
| 3 | `amrCategory` | String | 类型名称 设备种类 |
| 4 | `amrCategoryWeb` | String | 该字段用作前端车型大类的展示，包含客制车型。 |
| 5 | `orgCode` | String | 组织编号 |
| 6 | `loadCapacity` | Double | 负重 |
| 7 | `length` | Double | 设备长(mm) |
| 8 | `width` | Double | 设备宽(mm) |
| 9 | `height` | Double | 设备高(mm) |
| 10 | `rideHeight` | Integer | 底盘高度(mm) 移载车和CTU用来计算仓位高度的，第一层仓位高度就是底盘高度，第二层仓位高度=底盘高度+第一层仓位类型高度，以此类推 |
| 11 | `enableFlag` | Integer | 底盘高度(mm) 移载车和CTU用来计算仓位高度的，第一层仓位高度就是底盘高度，第二层仓位高度=底盘高度+第一层仓位类型高度，以此类推 是否启用 |
| 12 | `allDirFlag` | String | 底盘高度(mm) 移载车和CTU用来计算仓位高度的，第一层仓位高度就是底盘高度，第二层仓位高度=底盘高度+第一层仓位类型高度，以此类推 是否全向 |
| 13 | `rotateDia` | Double | 底盘高度(mm) 移载车和CTU用来计算仓位高度的，第一层仓位高度就是底盘高度，第二层仓位高度=底盘高度+第一层仓位类型高度，以此类推 旋转直径(mm) |
| 14 | `defaultFlag` | Integer | 底盘高度(mm) 移载车和CTU用来计算仓位高度的，第一层仓位高度就是底盘高度，第二层仓位高度=底盘高度+第一层仓位类型高度，以此类推 属性(1默认0自定义) |
| 15 | `barrier` | String | 底盘高度(mm) 移载车和CTU用来计算仓位高度的，第一层仓位高度就是底盘高度，第二层仓位高度=底盘高度+第一层仓位类型高度，以此类推 象限控制 |
| 16 | `upgradeVersion` | String | 底盘高度(mm) 移载车和CTU用来计算仓位高度的，第一层仓位高度就是底盘高度，第二层仓位高度=底盘高度+第一层仓位类型高度，以此类推 当前升级包版本 |
| 17 | `amrStructure` | String | AMR结构 |
| 18 | `scriptList` | String | AMR结构 |
| 19 | `createUser` | String | AMR结构 创建人 |
| 20 | `createTime` | OffsetDateTime | AMR结构 创建时间 |
| 21 | `updateUser` | String | AMR结构 更新人 |
| 22 | `updateTime` | OffsetDateTime | AMR结构 更新时间 |
| 23 | `isUnion` | String | AMR结构 是否合车后车型 |

<a id="opensdkarea"></a>
<a id="domain-opensdkarea"></a>
## OpenSdkArea

基线类：`robot.glory.cms.domain.Area`

| 项目 | 内容 |
| --- | --- |
| 字段总数 | 19 |
| 继承来源 | `Area` |

| # | 字段名 | 类型 | 说明 |
| --- | --- | --- | --- |
| 1 | `areaCode` | String | 区域编号 |
| 2 | `areaName` | String | 区域名称 |
| 3 | `zoneCode` | String | 关联仓储区域 |
| 4 | `areaCategory` | String | 区域类别(1普通区域2巷道区域) |
| 5 | `controlMod` | String | 区域封锁类型(0-调度到区域外(默认)1-调度到暂驻区) |
| 6 | `coordinate` | String | 封锁区域类型坐标 |
| 7 | `lockFlag` | String | 是否可封锁 |
| 8 | `orgCode` | String | 组织编号 |
| 9 | `mapCode` | String | 地图编号 |
| 10 | `state` | String | 区域状态 |
| 11 | `priority` | Integer | 优先级 |
| 12 | `maskNum` | Integer | 算法使用的整型序号 |
| 13 | `extraConfig` | String | 拓展项(对应AreaExtraDto) 每种区域类型有各自的特殊属性,需要在前端配置的都在该对象里增加字段 |
| 14 | `tempArea` | Integer | 是否临时区域 |
| 15 | `syncSys` | `List<String>` | 同步系统 |
| 16 | `createUser` | String | 创建人 |
| 17 | `createTime` | OffsetDateTime | 创建时间 |
| 18 | `updateUser` | String | 更新人 |
| 19 | `updateTime` | OffsetDateTime | 更新时间 |

<a id="opensdkbeeper"></a>
<a id="domain-opensdkbeeper"></a>
## OpenSdkBeeper

基线类：`robot.glory.cms.domain.Beeper`

| 项目 | 内容 |
| --- | --- |
| 字段总数 | 21 |
| 继承来源 | `Beeper` |

| # | 字段名 | 类型 | 说明 |
| --- | --- | --- | --- |
| 1 | `beeperCode` | String | 编号 |
| 2 | `beeperName` | String | 名称 |
| 3 | `ip` | String | ip |
| 4 | `port` | String | ip |
| 5 | `orgCode` | String | 组织编号 |
| 6 | `mapCode` | String | 地图编号 |
| 7 | `wcsCode` | String | WCS编号 |
| 8 | `status` | String | 状态 -1未配置，0已配置，1获取能力集，2远程配置成功 |
| 9 | `ioOutCnt` | String | 输出引脚个数 |
| 10 | `ioInCnt` | String | 输入引脚个数 |
| 11 | `pairBeeper` | String | 配对呼叫器 |
| 12 | `pairIoIndex` | String | 配对引脚 |
| 13 | `deviceType` | String | 设备类型：1呼叫器 2红绿灯 |
| 14 | `thirdType` | String | 呼叫器类型:common 普通呼叫器 thirdBeeper 第三方呼叫器 |
| 15 | `controlUrl` | String | 第三方呼叫器url |
| 16 | `beeperType` | String | 1：低功耗有源 2：低功耗无源 0或没有：表示传统呼叫器 |
| 17 | `power` | String | 电量， 低功耗无源呼叫器有电量 |
| 18 | `createUser` | String | 创建人 |
| 19 | `createTime` | OffsetDateTime | 创建时间 |
| 20 | `updateUser` | String | 更新人 |
| 21 | `updateTime` | OffsetDateTime | 更新时间 |

<a id="opensdkbeeperitem"></a>
<a id="domain-opensdkbeeperitem"></a>
## OpenSdkBeeperItem

基线类：`robot.glory.cms.domain.BeeperItem`

| 项目 | 内容 |
| --- | --- |
| 字段总数 | 24 |
| 继承来源 | `BeeperItem` |

| # | 字段名 | 类型 | 说明 |
| --- | --- | --- | --- |
| 1 | `beeperCode` | String | 呼叫器编号 |
| 2 | `index` | String | 按钮虚拟编号 |
| 3 | `btnType` | String | 按钮类型 |
| 4 | `filterTime` | String | 触发过滤时间(ms) |
| 5 | `notifyProto` | String | 对接方式(HTTP/SDK/对外) |
| 6 | `pinIdx` | String | 引脚号 |
| 7 | `trigger` | String | 触发方式(0下降沿1上升沿2改变) |
| 8 | `levCtrl` | String | 触发电平(1/0) |
| 9 | `hwId` | String | 按钮ID |
| 10 | `hwIdx` | String | 按钮触发的索引 |
| 11 | `ip` | String | IP |
| 12 | `port` | String | 端口 |
| 13 | `resentCnt` | String | 消息重发次数 |
| 14 | `timeOut` | String | 消息接收超时等待时间 |
| 15 | `method` | String | 方法名 |
| 16 | `methodIndex` | String | 方法标识(0创建任务,1继续任务,2自定义) |
| 17 | `param` | String | 下发参数 |
| 18 | `url` | String | url地址 |
| 19 | `lightCfgParam` | String | 指示灯控制属性参数 |
| 20 | `enableFlag` | Integer | 是否启用 |
| 21 | `createUser` | String | 创建人 |
| 22 | `createTime` | OffsetDateTime | 创建时间 |
| 23 | `updateUser` | String | 更新人 |
| 24 | `updateTime` | OffsetDateTime | 更新时间 |

<a id="opensdkbin"></a>
<a id="domain-opensdkbin"></a>
## OpenSdkBin

基线类：`robot.glory.cms.domain.Bin`

| 项目 | 内容 |
| --- | --- |
| 字段总数 | 35 |
| 继承来源 | `Bin` |

| # | 字段名 | 类型 | 说明 |
| --- | --- | --- | --- |
| 1 | `binCode` | String | 仓位编号 |
| 2 | `binName` | String | 别名(客仓编号) |
| 3 | `enableFlag` | Integer | 1是可用， 0为不可用（用户） |
| 4 | `enableFlagText` | String | 是否可用名称 |
| 5 | `binCategory` | String | 所属类型 |
| 6 | `binTypeCode` | String | 仓位类型编号 |
| 7 | `cooX` | Float | X坐标 |
| 8 | `cooY` | Float | Y坐标 |
| 9 | `cooZ` | Float | Z坐标 |
| 10 | `rowCount` | Integer | 行 |
| 11 | `colCount` | Integer | 列数 |
| 12 | `level` | Integer | 层数\内层-2还是外层-1 |
| 13 | `singleFlag` | String | 是否单层 |
| 14 | `maxCapacity` | Integer | 最大容量 |
| 15 | `loadHeightOffset` | Integer | 满叉基准高度 |
| 16 | `sendSeqMax` | Integer | 下发任务数 |
| 17 | `storageType` | String | 载具类型 |
| 18 | `storageCode` | String | 载具编号 |
| 19 | `orgCode` | String | 组织编号 |
| 20 | `mapCode` | String | 地图编号 |
| 21 | `channelCode` | String | 通道编号 |
| 22 | `blkReaCode` | String | 冻结原因 |
| 23 | `dockingFlag` | Integer | 是否可用于(接驳,CTU,叉车业务场景)搬运对象 |
| 24 | `checkStatus` | String | 检测状态\* |
| 25 | `exceptionCause` | String | 异常原因\* |
| 26 | `exceptionPutNum` | Integer | 异常存放次数\* |
| 27 | `mrtaSelect` | Integer | 算法挑选\* |
| 28 | `flexible` | String | 是否弹性存储\* |
| 29 | `flexibleCol` | String | 弹性存储的列\* |
| 30 | `rootBinCode` | String | 弹性存储跟节点\* |
| 31 | `machineDataCode` | String | 机台数据编号\* |
| 32 | `createUser` | String | 创建人 |
| 33 | `createTime` | OffsetDateTime | 创建时间 |
| 34 | `updateUser` | String | 更新人 |
| 35 | `updateTime` | OffsetDateTime | 更新时间 |

<a id="opensdkbinrelation"></a>
<a id="domain-opensdkbinrelation"></a>
## OpenSdkBinRelation

基线类：`robot.glory.cms.domain.BinRelation`

| 项目 | 内容 |
| --- | --- |
| 字段总数 | 12 |
| 继承来源 | `BinRelation` |

| # | 字段名 | 类型 | 说明 |
| --- | --- | --- | --- |
| 1 | `orgCode` | String | 组织编号 |
| 2 | `rootBinCode` | String | 根仓位编号 |
| 3 | `binCode` | String | 仓位编号 |
| 4 | `parentBinCode` | String | 父仓位编号 |
| 5 | `colCount` | int | 第几列下的仓位 |
| 6 | `colIndex` | int | 第几列 |
| 7 | `depth` | Integer | 深度 |
| 8 | `type` | String | 关系类型 |
| 9 | `createUser` | String | 创建人 |
| 10 | `createTime` | OffsetDateTime | 创建时间 |
| 11 | `updateUser` | String | 更新人 |
| 12 | `updateTime` | OffsetDateTime | 更新时间 |

<a id="opensdkbinstatus"></a>
<a id="domain-opensdkbinstatus"></a>
## OpenSdkBinStatus

基线类：`robot.glory.tas.module.status.domain.BinStatus`

| 项目 | 内容 |
| --- | --- |
| 字段总数 | 23 |
| 继承来源 | `SlotStatus`, `BinStatus` |

| # | 字段名 | 类型 | 说明 |
| --- | --- | --- | --- |
| 1 | `carrierCode` | String | 搬运对象编号 |
| 2 | `carrierDir` | String | 当前记录的货架方向 |
| 3 | `carrierType` | String | 搬运对象类型 载具搬运对象 OR 普通搬运对象 |
| 4 | `carrierCategory` | String | 搬运对象子类型 货架、料箱、托盘、车、包裹等 |
| 5 | `temporaryCarrier` | Integer | 是否临时搬运对象 |
| 6 | `dataLabel` | String | 自定义数据标签 |
| 7 | `inCapacity` | Integer | 可入库容量 |
| 8 | `outCapacity` | Integer | 可出库容量 |
| 9 | `lockedOutCapacity` | Integer | 出库锁定容量 |
| 10 | `lockedInCapacity` | Integer | 入库锁定容量 |
| 11 | `indLock` | Integer | 锁定标记(0未锁定) -- 对于排队任务无效 |
| 12 | `lockSource` | String | 锁定源, 任务生成时锁定, 使用任务单号 |
| 13 | `subLockSource` | String | 锁定的子任务编呈 |
| 14 | `areaCode` | String | 区域编号 |
| 15 | `groupLabel` | String | 组标签 |
| 16 | `createTime` | OffsetDateTime | 创建日期 |
| 17 | `updateTime` | OffsetDateTime | 更新日期 |
| 18 | `createUser` | String | 创建人 |
| 19 | `updateUser` | String | 更新人 |
| 20 | `binCode` | String | 仓位CODE |
| 21 | `binCategory` | String | 仓位种类 |
| 22 | `storageCode` | String | 载具编号 |
| 23 | `mapCode` | String | 地图编号 |

<a id="opensdkbintype"></a>
<a id="domain-opensdkbintype"></a>
## OpenSdkBinType

基线类：`robot.glory.cms.domain.BinType`

| 项目 | 内容 |
| --- | --- |
| 字段总数 | 18 |
| 继承来源 | `BinType` |

| # | 字段名 | 类型 | 说明 |
| --- | --- | --- | --- |
| 1 | `binTypeCode` | String | 仓位类型编号 |
| 2 | `binTypeName` | String | 仓位类型名称 |
| 3 | `orgCode` | String | 组织编号 |
| 4 | `length` | Integer | 仓位长(深)(mm) |
| 5 | `height` | Integer | 仓位高(mm) |
| 6 | `width` | Integer | 仓位宽(mm) |
| 7 | `binTypeParam` | String | 仓位类型参数 |
| 8 | `maxCapacity` | Integer | 最大容量 |
| 9 | `stackType` | String | 堆叠类型：1.纵向堆叠，2.横向堆叠，CTU联箱场景使用 |
| 10 | `mrtaSelect` | Integer | 算法挑选\* |
| 11 | `flexible` | String | 是否弹性存储\* |
| 12 | `flexibleStructure` | String | 弹性存储json结构\* |
| 13 | `flexibleType` | String | 柔性类型：1.单面柔性存储，2.多面柔性存储\* |
| 14 | `zoneCode` | String | 柔性类型：1.单面柔性存储，2.多面柔性存储\* 关联仓储区域 |
| 15 | `createUser` | String | 创建人 |
| 16 | `createTime` | OffsetDateTime | 创建时间 |
| 17 | `updateUser` | String | 更新人 |
| 18 | `updateTime` | OffsetDateTime | 更新时间 |

<a id="opensdkcarrier"></a>
<a id="domain-opensdkcarrier"></a>
## OpenSdkCarrier

基线类：`robot.glory.cms.domain.Carrier`

| 项目 | 内容 |
| --- | --- |
| 字段总数 | 13 |
| 继承来源 | `Carrier` |

| # | 字段名 | 类型 | 说明 |
| --- | --- | --- | --- |
| 1 | `carrierCode` | String | 载具编号 |
| 2 | `carrierTypeCode` | String | 载具类型编号 |
| 3 | `carrierCategory` | String | 载具种类 |
| 4 | `carrierName` | String | 载具名称 |
| 5 | `enableFlag` | Integer | 是否可用 1是可用， 0为不可用（用户） |
| 6 | `orgCode` | String | 组织编号 |
| 7 | `mapCode` | String | 初始所属地图 |
| 8 | `initAreaCode` | String | 初始所属区域 |
| 9 | `dockingFlag` | Integer | 是否可接驳 |
| 10 | `createUser` | String | 创建人 |
| 11 | `createTime` | OffsetDateTime | 创建时间 |
| 12 | `updateUser` | String | 更新人 |
| 13 | `updateTime` | OffsetDateTime | 更新时间 |

<a id="opensdkcarrierstatus"></a>
<a id="domain-opensdkcarrierstatus"></a>
## OpenSdkCarrierStatus

基线类：`robot.glory.tas.module.status.domain.CarrierStatus`

| 项目 | 内容 |
| --- | --- |
| 字段总数 | 24 |
| 继承来源 | `CarrierStatus` |

| # | 字段名 | 类型 | 说明 |
| --- | --- | --- | --- |
| 1 | `carrierCode` | String | 载具编号 |
| 2 | `carrierTypeCode` | String | 载具类型编号 |
| 3 | `lockSource` | String | 货架锁定源 |
| 4 | `subLockSource` | String | 子任务锁定源 |
| 5 | `rcsLockSource` | String | 会将载具状态的锁定源和子锁定源清掉,但rcs锁定源不清,再次下发入库任务时还是优先拿rcsLockSource,这样解锁单号才对的上,正常解锁 |
| 6 | `executeStatus` | String | 执行状态：空闲\|已分配任务\|已举升\|在途\|占用状态 |
| 7 | `efStatus` | Integer | 空满状态 |
| 8 | `interrupt` | Integer | 能否打断 |
| 9 | `liftStatus` | Integer | 是否被举升状态(AGV上)， 1:是， 0：否 |
| 10 | `preSlotCode` | String | 上一个存储单元编号 |
| 11 | `preSlotCategory` | String | 上一个存储单元类型 |
| 12 | `slotCode` | String | 当前存储单元编号 |
| 13 | `slotCategory` | String | 存储单元类型 BIN or SITE |
| 14 | `temporaryCarrier` | Integer | 是否临时载具 |
| 15 | `offsetX` | String | X轴偏移 |
| 16 | `offsetY` | String | Y轴偏移 |
| 17 | `offsetT` | String | 偏移角度 |
| 18 | `dataLabel` | String | 自定义数据标签 |
| 19 | `outTimes` | Integer | 料箱出库次数 |
| 20 | `shareType` | String | 拼单类型，CTU使用，举起载具记录在载具上，放下就清空 |
| 21 | `createTime` | OffsetDateTime | 偏移角度 |
| 22 | `updateTime` | OffsetDateTime | 更新时间 |
| 23 | `createUser` | String | 创建人 |
| 24 | `updateUser` | String | 更新人 |

<a id="opensdkcarriertype"></a>
<a id="domain-opensdkcarriertype"></a>
## OpenSdkCarrierType

基线类：`robot.glory.cms.domain.CarrierType`

| 项目 | 内容 |
| --- | --- |
| 字段总数 | 12 |
| 继承来源 | `CarrierType` |

| # | 字段名 | 类型 | 说明 |
| --- | --- | --- | --- |
| 1 | `carrierTypeCode` | String | 编号 |
| 2 | `carrierTypeName` | String | 名称 |
| 3 | `carrierCategory` | String | 载具种类 |
| 4 | `orgCode` | String | 组织编号 |
| 5 | `carrierTypeInfoId` | String | 载具结构参数编号 |
| 6 | `dockingFlag` | Integer | 是否用于接驳业务 |
| 7 | `parseBinFlag` | Integer | 是否用于解析仓位 |
| 8 | `zoneCode` | String | 是否用于解析仓位 关联仓储区域 |
| 9 | `createUser` | String | 创建人 |
| 10 | `createTime` | OffsetDateTime | 创建时间 |
| 11 | `updateUser` | String | 更新人 |
| 12 | `updateTime` | OffsetDateTime | 更新时间 |

<a id="opensdkcarriertypeinfo"></a>
<a id="domain-opensdkcarriertypeinfo"></a>
## OpenSdkCarrierTypeInfo

基线类：`robot.glory.cms.domain.CarrierTypeInfo`

| 项目 | 内容 |
| --- | --- |
| 字段总数 | 80 |
| 继承来源 | `CarrierTypeInfo` |

| # | 字段名 | 类型 | 说明 |
| --- | --- | --- | --- |
| 1 | `id` | String | 载具结构编号 |
| 2 | `carrierTypeInfoName` | String | 载具结构名称 |
| 3 | `cfgId` | String | 小车配置编号 |
| 4 | `orgCode` | String | 组织编号 |
| 5 | `carrierCategory` | String | 载具种类 |
| 6 | `hasBodyFlag` | String | 货架有无框体 |
| 7 | `blindLiftFlag` | String | 是否为盲举(不识别码) |
| 8 | `carrierStructure` | String | 载具结构信息 |
| 9 | `carrierParam` | String | 载具搬运参数 |
| 10 | `createUser` | String | 创建人 |
| 11 | `createTime` | OffsetDateTime | 创建时间 |
| 12 | `updateUser` | String | 更新人 |
| 13 | `updateTime` | OffsetDateTime | 更新时间 |

<a id="opensdkchannel"></a>
<a id="domain-opensdkchannel"></a>
## OpenSdkChannel

基线类：`robot.glory.cms.domain.Channel`

| 项目 | 内容 |
| --- | --- |
| 字段总数 | 11 |
| 继承来源 | `Channel` |

| # | 字段名 | 类型 | 说明 |
| --- | --- | --- | --- |
| 1 | `code` | String | 编号 |
| 2 | `name` | String | 名称 |
| 3 | `orgCode` | String | 组织编号 |
| 4 | `mapCode` | String | 所属地图 |
| 5 | `coordinate` | String | 框选范围坐标 |
| 6 | `inCapacityLimit` | Integer | 上架水位 |
| 7 | `outCapacityLimit` | Integer | 下架水位 |
| 8 | `createUser` | String | 创建人 |
| 9 | `createTime` | OffsetDateTime | 创建时间 |
| 10 | `updateUser` | String | 更新人 |
| 11 | `updateTime` | OffsetDateTime | 更新时间 |

<a id="opensdkchargestrategy"></a>
<a id="domain-opensdkchargestrategy"></a>
## OpenSdkChargeStrategy

基线类：`robot.glory.cms.domain.ChargeStrategy`

| 项目 | 内容 |
| --- | --- |
| 字段总数 | 20 |
| 继承来源 | `ChargeStrategy` |

| # | 字段名 | 类型 | 说明 |
| --- | --- | --- | --- |
| 1 | `strategyCode` | String | 编号 |
| 2 | `orgCode` | String | 组织编号 |
| 3 | `mapCode` | String | 地图编号 |
| 4 | `amrTypeCodes` | String | 车型编号 |
| 5 | `strategyType` | String | 策略类型 |
| 6 | `chargeMapCode` | String | 充电地图编号 |
| 7 | `crossFloorCharge` | Integer | 跨楼层充电申请阈值 |
| 8 | `priority` | Integer | 挑选优先级 |
| 9 | `lowCharge` | Integer | 低电量充电阈值 |
| 10 | `middleCharge` | Integer | 正常充电阈值 |
| 11 | `topCharge` | Integer | 高电量充电阈值 |
| 12 | `queueCharge` | Integer | 排队电量充电阈值 |
| 13 | `startDate` | Date | 充电开始时间 |
| 14 | `endDate` | Date | 充电结束时间 |
| 15 | `considerDisCost` | Integer | 是否开启距离代价，0-否，1-是 |
| 16 | `enableFlag` | Integer | 是否启用 |
| 17 | `createUser` | String | 创建人 |
| 18 | `createTime` | OffsetDateTime | 创建时间 |
| 19 | `updateUser` | String | 更新人 |
| 20 | `updateTime` | OffsetDateTime | 更新时间 |

<a id="opensdkelcmap"></a>
<a id="domain-opensdkelcmap"></a>
## OpenSdkElcMap

基线类：`robot.glory.cms.domain.ElcMap`

| 项目 | 内容 |
| --- | --- |
| 字段总数 | 20 |
| 继承来源 | `ElcMap` |

| # | 字段名 | 类型 | 说明 |
| --- | --- | --- | --- |
| 1 | `mapCode` | String | 地图编号 |
| 2 | `mapName` | String | 地图名称 |
| 3 | `colCount` | Integer | 列数 |
| 4 | `contentUrl` | String | 地图XML内容(URL) |
| 5 | `height` | Integer | 每格高度(mm,默认1000) |
| 6 | `ip` | String | 当前登录IP |
| 7 | `mapAngle` | String | 地图方向 |
| 8 | `orgCode` | String | 组织编号 |
| 9 | `carrierDirConf` | String | 载具方向 |
| 10 | `refreshFlag` | String | 是否刷地图 |
| 11 | `carrierParam` | String | 默认货架参数 |
| 12 | `rowCount` | Integer | 行数 |
| 13 | `width` | Integer | 每格宽度(mm,默认1000) |
| 14 | `versionId` | Integer | 版本号,创建时为1 |
| 15 | `cooLength` | Integer | 站点编号中x,y的长度，默认是七位 |
| 16 | `createUser` | String | 版本号,创建时为1 创建人 |
| 17 | `createTime` | OffsetDateTime | 版本号,创建时为1 创建时间 |
| 18 | `updateUser` | String | 版本号,创建时为1 更新人 |
| 19 | `updateTime` | OffsetDateTime | 版本号,创建时为1 更新时间 |
| 20 | `editToken` | String | 版本号,创建时为1 编辑用户token |

<a id="opensdkeqpinfo"></a>
<a id="domain-opensdkeqpinfo"></a>
## OpenSdkEqpInfo

基线类：`robot.glory.cms.domain.EqpInfo`

| 项目 | 内容 |
| --- | --- |
| 字段总数 | 17 |
| 继承来源 | `EqpInfo` |

| # | 字段名 | 类型 | 说明 |
| --- | --- | --- | --- |
| 1 | `eqpCode` | String | 外设编号 |
| 2 | `eqpName` | String | 外设名称 |
| 3 | `eqpType` | String | 外设类型(详见EqpTypeEnum) |
| 4 | `orgCode` | String | 组织编号 |
| 5 | `mapCode` | String | 地图编号 |
| 6 | `enableFlag` | String | 是否启用 |
| 7 | `acquireStatus` | Integer | 外设wcs采集状态(1正常 0异常) |
| 8 | `ip` | String | IP |
| 9 | `port` | String | 端口 |
| 10 | `wcsCode` | String | WCS编号 |
| 11 | `siteCode` | String | 接驳位置 |
| 12 | `protocol` | String | 通信方式，占时只有缓存架pod会设置，io和控制器两种 |
| 13 | `extendParam` | String | 扩展参数 |
| 14 | `createUser` | String | 创建人 |
| 15 | `createTime` | OffsetDateTime | 创建时间 |
| 16 | `updateUser` | String | 更新人 |
| 17 | `updateTime` | OffsetDateTime | 更新时间 |

<a id="opensdkfieldext"></a>
<a id="domain-opensdkfieldext"></a>
## OpenSdkFieldExt

基线类：`robot.glory.cms.domain.FieldExt`

| 项目 | 内容 |
| --- | --- |
| 字段总数 | 20 |
| 继承来源 | `FieldExt` |

| # | 字段名 | 类型 | 说明 |
| --- | --- | --- | --- |
| 1 | `fieldCode` | String | 扩展字段编号 |
| 2 | `fieldName` | String | 扩展字段名称 |
| 3 | `fieldType` | String | 扩展字段类型 |
| 4 | `dictType` | String | 数据字典类型 |
| 5 | `fieldDisplayName` | String | 扩展字段展示名称 |
| 6 | `orgCode` | String | 组织编号 |
| 7 | `tableName` | String | 表名 |
| 8 | `amrCategory` | String | AMR系列 |
| 9 | `textType` | String | 输入框类型(letter/number/common) |
| 10 | `textTypeValue` | String | 输入框最大值或者最大长度 |
| 11 | `defaultValue` | String | 默认值 |
| 12 | `weight` | Integer | 排序,权重大的下沉 |
| 13 | `displayFlag` | Integer | 是否显示 |
| 14 | `defaultFlag` | Integer | 属性 0:自定义，1：默认 |
| 15 | `enableFlag` | Integer | 是否启用 |
| 16 | `remark` | String | 备注 |
| 17 | `createUser` | String | 创建人 |
| 18 | `createTime` | OffsetDateTime | 创建时间 |
| 19 | `updateUser` | String | 更新人 |
| 20 | `updateTime` | OffsetDateTime | 更新时间 |

<a id="opensdkfieldextvalue"></a>
<a id="domain-opensdkfieldextvalue"></a>
## OpenSdkFieldExtValue

基线类：`robot.glory.cms.domain.FieldExtValue`

| 项目 | 内容 |
| --- | --- |
| 字段总数 | 11 |
| 继承来源 | `FieldExtValue` |

| # | 字段名 | 类型 | 说明 |
| --- | --- | --- | --- |
| 1 | `id` | Integer | ID |
| 2 | `extFieldName` | String | 扩展字段名称 |
| 3 | `extFieldValue` | String | 扩展字段值 |
| 4 | `keyId` | String | 唯一键ID |
| 5 | `tableName` | String | 表名 |
| 6 | `orgCode` | String | 组织编号 |
| 7 | `mapCode` | String | 地图编号 |
| 8 | `createUser` | String | 地图编号 创建人 |
| 9 | `createTime` | OffsetDateTime | 地图编号 创建时间 |
| 10 | `updateUser` | String | 地图编号 更新人 |
| 11 | `updateTime` | OffsetDateTime | 地图编号 更新时间 |

<a id="opensdklabel"></a>
<a id="domain-opensdklabel"></a>
## OpenSdkLabel

基线类：`robot.glory.cms.module.label.domain.Label`

| 项目 | 内容 |
| --- | --- |
| 字段总数 | 12 |
| 继承来源 | `Label` |

| # | 字段名 | 类型 | 说明 |
| --- | --- | --- | --- |
| 1 | `labelCode` | String | 标签编号 |
| 2 | `parentCode` | String | 父节点编号 |
| 3 | `labelName` | String | 标签名称 |
| 4 | `labelType` | String | 标签类别 |
| 5 | `defaultFlag` | Integer | 是否系统默认标签 |
| 6 | `layer` | Integer | 层级，第一层为大类，第二层为分组 |
| 7 | `seq` | Integer | 排序 |
| 8 | `heat` | Integer | 热度 |
| 9 | `createTime` | OffsetDateTime | 创建时间 |
| 10 | `createUser` | String | 创建人 |
| 11 | `updateTime` | OffsetDateTime | 更新时间 |
| 12 | `updateUser` | String | 更新人 |

<a id="opensdklabelrelation"></a>
<a id="domain-opensdklabelrelation"></a>
## OpenSdkLabelRelation

基线类：`robot.glory.cms.module.label.domain.LabelRelation`

| 项目 | 内容 |
| --- | --- |
| 字段总数 | 8 |
| 继承来源 | `LabelRelation` |

| # | 字段名 | 类型 | 说明 |
| --- | --- | --- | --- |
| 1 | `labelRelationCode` | String | 标签关系编号 |
| 2 | `labelCode` | String | 标签编号 |
| 3 | `relationType` | String | 关联类型 |
| 4 | `resourceCode` | String | 资源编号 |
| 5 | `createUser` | String | 创建人 |
| 6 | `createTime` | OffsetDateTime | 创建时间 |
| 7 | `updateUser` | String | 更新人 |
| 8 | `updateTime` | OffsetDateTime | 更新时间 |

<a id="opensdklift"></a>
<a id="domain-opensdklift"></a>
## OpenSdkLift

基线类：`robot.glory.cms.domain.Lift`

| 项目 | 内容 |
| --- | --- |
| 字段总数 | 18 |
| 继承来源 | `Lift` |

| # | 字段名 | 类型 | 说明 |
| --- | --- | --- | --- |
| 1 | `liftCode` | String | 电梯编号 |
| 2 | `liftName` | String | 电梯名称 |
| 3 | `liftType` | String | 电梯类型， wcs需要 |
| 4 | `orgCode` | String | 电梯类型， wcs需要 组织编号 |
| 5 | `liftIp` | String | 电梯类型， wcs需要 IP |
| 6 | `liftPort` | String | 电梯类型， wcs需要 端口 |
| 7 | `layer` | Integer | 电梯类型， wcs需要 层数 |
| 8 | `wcsCode` | String | 电梯类型， wcs需要 WCS编号 |
| 9 | `amrIn` | String | 电梯类型， wcs需要 AMR是否上电梯(0:不随梯，1:随梯，2:通用) |
| 10 | `enableFlag` | Integer | 电梯类型， wcs需要 电梯启用状态(1:可用,0:禁用) |
| 11 | `acquireStatus` | Integer | 电梯类型， wcs需要 电梯wcs采集状态(1正常 0异常) |
| 12 | `totalTaskCount` | Integer | 电梯总任务数 |
| 13 | `multiAmrTypeMutex` | Integer | 是否启用多车型互斥 |
| 14 | `layoutType` | String | 布局类型，页面展示需要 |
| 15 | `createUser` | String | 布局类型，页面展示需要 创建人 |
| 16 | `createTime` | OffsetDateTime | 布局类型，页面展示需要 创建时间 |
| 17 | `updateUser` | String | 布局类型，页面展示需要 更新人 |
| 18 | `updateTime` | OffsetDateTime | 布局类型，页面展示需要 更新时间 |

<a id="opensdkliftfloor"></a>
<a id="domain-opensdkliftfloor"></a>
## OpenSdkLiftFloor

基线类：`robot.glory.cms.domain.LiftFloor`

| 项目 | 内容 |
| --- | --- |
| 字段总数 | 19 |
| 继承来源 | `LiftFloor` |

| # | 字段名 | 类型 | 说明 |
| --- | --- | --- | --- |
| 1 | `id` | Integer | ID |
| 2 | `liftCode` | String | 电梯编号 |
| 3 | `floor` | Integer | 楼层 |
| 4 | `orgCode` | String | 组织编号 |
| 5 | `mapCode` | String | 地图编号 |
| 6 | `connectionSiteCount` | Integer | 接驳点数量 |
| 7 | `enableFlag` | Integer | 电梯启用状态(1:可用,0:禁用) |
| 8 | `layoutJson` | String | 布局JSON(包括布局/站点编号/安全检测点) |
| 9 | `checkAreaJson` | String | 平层检测区域JSOn(前侧区域/内部区域/后侧区域) |
| 10 | `maxTaskInNum` | Integer | 入电梯任务数阈值 |
| 11 | `maxTaskOutNum` | Integer | 出电梯任务数阈值 |
| 12 | `openDirection` | String | 开门方向 1-前门 2-后门 |
| 13 | `doorTypeOptions` | String | 电梯门类型 1-单开门 2-双开门 |
| 14 | `semiManual` | String | 半人工楼层 1-是 0-否 |
| 15 | `linkedAreaCode` | String | 关联缓存区 |
| 16 | `createUser` | String | 关联缓存区 创建人 |
| 17 | `createTime` | OffsetDateTime | 关联缓存区 创建时间 |
| 18 | `updateUser` | String | 关联缓存区 更新人 |
| 19 | `updateTime` | OffsetDateTime | 关联缓存区 更新时间 |

<a id="opensdkliftfloorstatus"></a>
<a id="domain-opensdkliftfloorstatus"></a>
## OpenSdkLiftFloorStatus

基线类：`robot.glory.tas.module.status.domain.LiftFloorStatus`

| 项目 | 内容 |
| --- | --- |
| 字段总数 | 11 |
| 继承来源 | `LiftFloorStatus` |

| # | 字段名 | 类型 | 说明 |
| --- | --- | --- | --- |
| 1 | `id` | Integer | ID |
| 2 | `liftCode` | String | 电梯编号 |
| 3 | `floor` | Integer | 楼层 |
| 4 | `currentTaskInNum` | Integer | 当前入电梯任务数阈值 |
| 5 | `currentTaskOutNum` | Integer | 当前出电梯任务数阈值 |
| 6 | `openDirection` | String | 开门方向 0-前门 1-后门 |
| 7 | `semiManual` | String | 半人工楼层 1-是 0-否 |
| 8 | `createTime` | OffsetDateTime | 创建日期 |
| 9 | `updateTime` | OffsetDateTime | 更新日期 |
| 10 | `createUser` | String | 半人工楼层 1-是 0-否 |
| 11 | `updateUser` | String | 半人工楼层 1-是 0-否 |

<a id="opensdkliftwaitsite"></a>
<a id="domain-opensdkliftwaitsite"></a>
## OpenSdkLiftWaitSite

基线类：`robot.glory.cms.domain.LiftWaitSite`

| 项目 | 内容 |
| --- | --- |
| 字段总数 | 13 |
| 继承来源 | `LiftWaitSite` |

| # | 字段名 | 类型 | 说明 |
| --- | --- | --- | --- |
| 1 | `id` | Integer | ID |
| 2 | `liftCode` | String | 电梯编号 |
| 3 | `orgCode` | String | 组织编号 |
| 4 | `enableFlag` | Integer | 是否启用(1:可用,0:禁用) |
| 5 | `floor` | Integer | 楼层 |
| 6 | `doorType` | String | 门类型(前/后) |
| 7 | `waitSiteType` | String | 等待点类型 1:入口, 2:出口, 3:出入口, 4:关联点 5:入口点 |
| 8 | `waitSiteCode` | String | 等待点类型 1:入口, 2:出口, 3:出入口, 4:关联点 5:入口点 等待点编号 |
| 9 | `columnNo` | String | 列号，多拖分第一列、第二列 |
| 10 | `createUser` | String | 列号，多拖分第一列、第二列 创建人 |
| 11 | `createTime` | OffsetDateTime | 列号，多拖分第一列、第二列 创建时间 |
| 12 | `updateUser` | String | 列号，多拖分第一列、第二列 更新人 |
| 13 | `updateTime` | OffsetDateTime | 列号，多拖分第一列、第二列 更新时间 |

<a id="opensdkmsgrcv"></a>
<a id="domain-opensdkmsgrcv"></a>
## OpenSdkMsgRcv

基线类：`robot.glory.tas.module.msg.domain.MsgRcv`

| 项目 | 内容 |
| --- | --- |
| 字段总数 | 25 |
| 继承来源 | `MsgRcv` |

| # | 字段名 | 类型 | 说明 |
| --- | --- | --- | --- |
| 1 | `reqCode` | String | 请求编号 |
| 2 | `msgType` | String | 消息类型(对应RCS消息体的msgType) |
| 3 | `reqType` | String | 请求类型 (对应消息体上报类型或操作类型) 及事件转化，如任务结束转化为取消、打断、完成、取货完成、放货完成。 |
| 4 | `reqMsg` | String | 请求消息体 |
| 5 | `rcptStatus` | String | 处理状态(9:已处理, 1:未处理, 2: 异常消息) |
| 6 | `msgFrom` | String | 从哪个RCS或调用方过来, 存IP |
| 7 | `subTaskCode` | String | 任务ID号 |
| 8 | `preSubTaskCode` | String | 前置任务 |
| 9 | `preSubTaskType` | String | 前置任务类型(打断或切换) PreSubTaskTypeEnum |
| 10 | `tryTime` | Integer | 尝试次数 |
| 11 | `dataLabel` | String | 备用字段 |
| 12 | `handleServer` | String | 处理服务（记录哪台服务器处理该消息） |
| 13 | `carrierCode` | String | 货架编号 |
| 14 | `endSlotCode` | String | 任务终点用于消息编排能否执行判断 |
| 15 | `slotCategory` | String | 终点种类 |
| 16 | `errorMsg` | String | 异常信息 |
| 17 | `preErrorReqCode` | String | 消息不能处理的前一个消息的请求编号 |
| 18 | `resourceType` | String | 资源类型 |
| 19 | `resourceCode` | String | 资源编号 |
| 20 | `taskTime` | OffsetDateTime | rcs任务时间 |
| 21 | `retMsg` | String | 返回消息 |
| 22 | `createTime` | OffsetDateTime | 创建时间 |
| 23 | `updateTime` | OffsetDateTime | 完成时间 |
| 24 | `createUser` | String | 创建人 |
| 25 | `updateUser` | String | 更新人 |

<a id="opensdkmsgrcvthird"></a>
<a id="domain-opensdkmsgrcvthird"></a>
## OpenSdkMsgRcvThird

基线类：`robot.glory.tas.module.msg.domain.MsgRcvThird`

| 项目 | 内容 |
| --- | --- |
| 字段总数 | 16 |
| 继承来源 | `MsgRcvThird` |

| # | 字段名 | 类型 | 说明 |
| --- | --- | --- | --- |
| 1 | `reqCode` | String | 请求编号 |
| 2 | `reqType` | String | 请求类型 |
| 3 | `reqMsg` | String | 请求消息体 |
| 4 | `rcptStatus` | String | 处理状态(9:已处理, 1:未处理, 2: 异常消息) |
| 5 | `fromType` | String | 来源类型 |
| 6 | `msgFrom` | String | 从哪个RCS或调用方过来, 存IP |
| 7 | `taskCode` | String | 任务ID号 |
| 8 | `subTaskCode` | String | 子任务编号 |
| 9 | `handleServer` | String | 处理服务（记录哪台服务器处理该消息） |
| 10 | `retMsg` | String | 返回消息 |
| 11 | `resourceType` | String | 资源类型 |
| 12 | `resourceCode` | String | 资源编号 |
| 13 | `createTime` | OffsetDateTime | 创建时间 |
| 14 | `updateTime` | OffsetDateTime | 完成时间 |
| 15 | `createUser` | String | 资源编号 |
| 16 | `updateUser` | String | 资源编号 |

<a id="opensdkmsgsend"></a>
<a id="domain-opensdkmsgsend"></a>
## OpenSdkMsgSend

基线类：`robot.glory.tas.module.msg.domain.MsgSend`

| 项目 | 内容 |
| --- | --- |
| 字段总数 | 18 |
| 继承来源 | `MsgSend` |

| # | 字段名 | 类型 | 说明 |
| --- | --- | --- | --- |
| 1 | `reqCode` | String | 请求编号 |
| 2 | `reqType` | String | 请求类型, 如移动货架\移动机器人等 |
| 3 | `sendMsg` | String | 发送第三方平台的消息 |
| 4 | `sendStatus` | String | 发送状态(1已创建, 3正在发送, 9已完成, 0:发送异常) |
| 5 | `retMsg` | String | 返回的消息体 |
| 6 | `rcptStatus` | String | 处理状态(9:已处理, 1:未处理, 2: 异常消息) |
| 7 | `msgType` | String | 消息类型 |
| 8 | `msgFrom` | String | 从哪个RCS或调用方过来, 存IP |
| 9 | `subTaskCode` | String | 任务ID号 |
| 10 | `dataLabel` | String | 自定义数据标签 |
| 11 | `methodName` | String | 第三方的方法名 |
| 12 | `url` | String | 调用的完整URL |
| 13 | `resourceType` | String | 资源类型 |
| 14 | `resourceCode` | String | 资源编号 |
| 15 | `createTime` | OffsetDateTime | 创建时间 |
| 16 | `updateTime` | OffsetDateTime | 完成时间 |
| 17 | `createUser` | String | 资源编号 |
| 18 | `updateUser` | String | 资源编号 |

<a id="opensdkmsgsendthird"></a>
<a id="domain-opensdkmsgsendthird"></a>
## OpenSdkMsgSendThird

基线类：`robot.glory.tas.module.msg.domain.MsgSendThird`

| 项目 | 内容 |
| --- | --- |
| 字段总数 | 23 |
| 继承来源 | `MsgSendThird` |

| # | 字段名 | 类型 | 说明 |
| --- | --- | --- | --- |
| 1 | `reqCode` | String | 请求编号 |
| 2 | `reqType` | String | 请求类型, BusinessNotifyEnum枚举 |
| 3 | `toType` | String | 消息类型(业务系统, WCS服务) |
| 4 | `thirdInvokeType` | String | 调用第三方方式，webservice、rpc |
| 5 | `sendStatus` | String | 发送状态(1已创建, 3正在发送, 9已完成, 0:发送异常，5:已取消) |
| 6 | `rcptStatus` | String | 处理状态(9:已处理, 1:未处理, 2: 异常消息) |
| 7 | `repeatSend` | Integer | 发送失败是否重发标识 |
| 8 | `sendMsg` | String | 发送第三方平台的消息 |
| 9 | `retMsg` | String | 返回的消息体 |
| 10 | `msgTo` | String | 消息发送到哪里？ IP,appCode//域名 |
| 11 | `taskCode` | String | 任务编号 |
| 12 | `subTaskCode` | String | 子任务ID号 |
| 13 | `methodName` | String | 第三方的方法名 |
| 14 | `url` | String | 调用的完整URL,每次通知时从appCode和relativePath里更新 |
| 15 | `relativePath` | String | 通知第三方相对路径 |
| 16 | `isCancelMsg` | Integer | 是否取消消息，取消消息任务取消后继续发送 |
| 17 | `resourceType` | String | 资源类型 |
| 18 | `resourceCode` | String | 资源编号 |
| 19 | `tryTime` | Integer | 尝试次数 |
| 20 | `createTime` | OffsetDateTime | 创建时间 |
| 21 | `updateTime` | OffsetDateTime | 完成时间 |
| 22 | `createUser` | String | 资源编号 |
| 23 | `updateUser` | String | 资源编号 |

<a id="opensdkrack"></a>
<a id="domain-opensdkrack"></a>
## OpenSdkRack

基线类：`robot.glory.cms.domain.Rack`

| 项目 | 内容 |
| --- | --- |
| 字段总数 | 16 |
| 继承来源 | `Rack` |

| # | 字段名 | 类型 | 说明 |
| --- | --- | --- | --- |
| 1 | `rackCode` | String | 存储架编号 |
| 2 | `rowCount` | Integer | 行数 |
| 3 | `colCount` | Integer | 列数 |
| 4 | `binCount` | Integer | 总仓位数 |
| 5 | `channelCode` | String | 通道编号 |
| 6 | `orgCode` | String | 组织编号 |
| 7 | `rackCategory` | String | 存储架类型 |
| 8 | `mapCode` | String | 地图编号 |
| 9 | `siteCode` | String | 中心站点编号 |
| 10 | `rackStructure` | String | 存储架结构 |
| 11 | `binModFlag` | String | 是否人工修改过仓位 |
| 12 | `dir` | String | 存储架方向 |
| 13 | `createUser` | String | 创建人 |
| 14 | `createTime` | OffsetDateTime | 创建时间 |
| 15 | `updateUser` | String | 更新人 |
| 16 | `updateTime` | OffsetDateTime | 更新时间 |

<a id="opensdkresourceapply"></a>
<a id="domain-opensdkresourceapply"></a>
## OpenSdkResourceApply

基线类：`robot.glory.tas.module.status.domain.ResourceApply`

| 项目 | 内容 |
| --- | --- |
| 字段总数 | 18 |
| 继承来源 | `ResourceApply` |

| # | 字段名 | 类型 | 说明 |
| --- | --- | --- | --- |
| 1 | `resourceApplyCode` | String | 资源申请编号 |
| 2 | `taskChainCode` | String | 任务链编号 |
| 3 | `subTaskCode` | String | 子任务编号 |
| 4 | `applyType` | String | 申请类型 |
| 5 | `applyStrategy` | String | 申请策略,如：时间顺序申请、优先级高的先申请 |
| 6 | `applyParam` | String | 申请参数：多个维度的参数合集 |
| 7 | `paramSerial` | String | 参数序列(分组) |
| 8 | `applyValue` | Long | 申请值:通过申请策略计算出来的一个值。 |
| 9 | `applyStatus` | String | 申请状态 |
| 10 | `applyCount` | Integer | 已申请的次数 |
| 11 | `triggerMessage` | String | 触发消息,消息事件的编号 |
| 12 | `handleServer` | String | 处理服务（记录哪台服务器处理该消息） |
| 13 | `dataLabel` | String | 备用字段 |
| 14 | `errorMsg` | String | 异常信息 |
| 15 | `createTime` | OffsetDateTime | 创建日期 |
| 16 | `updateTime` | OffsetDateTime | 更新日期 |
| 17 | `createUser` | String | 备用字段 |
| 18 | `updateUser` | String | 备用字段 |

<a id="opensdkresourcerelation"></a>
<a id="domain-opensdkresourcerelation"></a>
## OpenSdkResourceRelation

基线类：`robot.glory.cms.domain.ResourceRelation`

| 项目 | 内容 |
| --- | --- |
| 字段总数 | 13 |
| 继承来源 | `ResourceRelation` |

| # | 字段名 | 类型 | 说明 |
| --- | --- | --- | --- |
| 1 | `id` | Integer | ID |
| 2 | `relationType` | String | 关系类型 |
| 3 | `orgCode` | String | 组织编号 |
| 4 | `mapCode` | String | 地图编号\* |
| 5 | `fromResourceType` | String | 起始资源类型 |
| 6 | `fromResourceCode` | String | 起始资源编号 |
| 7 | `toResourceType` | String | 目标资源类型 |
| 8 | `toResourceCode` | String | 目标资源编号 |
| 9 | `createUser` | String | 创建人 |
| 10 | `createTime` | OffsetDateTime | 创建时间 |
| 11 | `updateUser` | String | 更新人 |
| 12 | `updateTime` | OffsetDateTime | 更新时间 |
| 13 | `extra` | String | 额外扩展字段 |

<a id="opensdkresourcerelease"></a>
<a id="domain-opensdkresourcerelease"></a>
## OpenSdkResourceRelease

基线类：`robot.glory.tas.module.status.domain.ResourceRelease`

| 项目 | 内容 |
| --- | --- |
| 字段总数 | 11 |
| 继承来源 | `ResourceRelease` |

| # | 字段名 | 类型 | 说明 |
| --- | --- | --- | --- |
| 1 | `resourceReleaseCode` | String | 资源释放编号 |
| 2 | `taskChainCode` | String | 任务链编号 |
| 3 | `subTaskCode` | String | 子任务编号 |
| 4 | `resourceType` | String | 资源类型 |
| 5 | `resourceCode` | String | 资源编号 |
| 6 | `elKey` | String | EL表达式 |
| 7 | `elParam` | String | 表达式参数 |
| 8 | `createTime` | OffsetDateTime | 创建日期 |
| 9 | `updateTime` | OffsetDateTime | 更新日期 |
| 10 | `createUser` | String | 表达式参数 |
| 11 | `updateUser` | String | 表达式参数 |

<a id="opensdkrouteinfo"></a>
<a id="domain-opensdkrouteinfo"></a>
## OpenSdkRouteInfo

基线类：`robot.glory.cms.domain.RouteInfo`

| 项目 | 内容 |
| --- | --- |
| 字段总数 | 19 |
| 继承来源 | `RouteInfo` |

| # | 字段名 | 类型 | 说明 |
| --- | --- | --- | --- |
| 1 | `id` | Integer | ID |
| 2 | `routeCode` | String | 路径编号(添加时生成的uuid) |
| 3 | `startRouteType` | String | 起始点类型(SITE:站点, ZONE：区域) |
| 4 | `startRouteCode` | String | 起始点编号 |
| 5 | `startMapCode` | String | 起始点地图编号 |
| 6 | `endRouteType` | String | 目标点类型(SITE:站点, ZONE：区域) |
| 7 | `endRouteCode` | String | 目标点编号 |
| 8 | `endMapCode` | String | 目标点地图编号 |
| 9 | `routeLabel` | String | 线路标签 |
| 10 | `routeName` | String | 线路名称 |
| 11 | `orgCode` | String | 组织编号 |
| 12 | `layer` | Integer | 记录树形结构的层级 |
| 13 | `seqLabel` | Integer | 记录前端展示时的排序编号,仅为排序无层级或顺序关系 |
| 14 | `startRouteSign` | String | 记录高亮标记 |
| 15 | `endRouteSign` | String | 记录高亮标记 |
| 16 | `createUser` | String | 创建人 |
| 17 | `createTime` | OffsetDateTime | 创建时间 |
| 18 | `updateUser` | String | 更新人 |
| 19 | `updateTime` | OffsetDateTime | 更新时间 |

<a id="opensdkserver"></a>
<a id="domain-opensdkserver"></a>
## OpenSdkServer

基线类：`robot.glory.cms.domain.Server`

| 项目 | 内容 |
| --- | --- |
| 字段总数 | 26 |
| 继承来源 | `Server` |

| # | 字段名 | 类型 | 说明 |
| --- | --- | --- | --- |
| 1 | `serverCode` | String | 编号 |
| 2 | `serverName` | String | 名称 |
| 3 | `typeCode` | String | 类型编号 |
| 4 | `orgCode` | String | 组织编号 |
| 5 | `mapCodeStr` | String | 关联地图 |
| 6 | `mode` | Integer | 通信方式 |
| 7 | `enableFlag` | Integer | 是否开启信息采集 |
| 8 | `ip` | String | IP |
| 9 | `vip` | String | 虚拟IP，外部访问ip |
| 10 | `port` | Integer | 配置端口 保持和restPort一样，后面会去掉这个字段 |
| 11 | `logPort` | Integer | 日志端口 |
| 12 | `restPort` | Integer | rest端口 |
| 13 | `udpPort` | Integer | udp端口 |
| 14 | `allowIps` | String | 允许配置的IPs |
| 15 | `serverUrl` | String | 服务入口URL |
| 16 | `remoteConfParam` | String | 远程配置参数报文 |
| 17 | `extra` | String | 其他数据 |
| 18 | `sourceType` | String | 服务来源，1-运管同步过来，2-用户自己添加 |
| 19 | `serverStatus` | String | 服务状态，1有效，0失效 |
| 20 | `opsComponentCode` | String | 运管组件编号 |
| 21 | `amrRoute` | String | amr所在网域 |
| 22 | `useQr` | String | 是否使用二维码导航 |
| 23 | `createUser` | String | 创建人 |
| 24 | `createTime` | OffsetDateTime | 创建时间 |
| 25 | `updateUser` | String | 更新人 |
| 26 | `updateTime` | OffsetDateTime | 更新时间 |

<a id="opensdksite"></a>
<a id="domain-opensdksite"></a>
## OpenSdkSite

基线类：`robot.glory.cms.domain.Site`

| 项目 | 内容 |
| --- | --- |
| 字段总数 | 30 |
| 继承来源 | `Site` |

| # | 字段名 | 类型 | 说明 |
| --- | --- | --- | --- |
| 1 | `uuid` | String | UUID |
| 2 | `siteCode` | String | 站点编号 |
| 3 | `siteName` | String | 别名(呼叫站点) |
| 4 | `enableFlag` | Integer | 是否可用 |
| 5 | `length` | Integer | 长(mm) |
| 6 | `width` | Integer | 宽(mm) |
| 7 | `height` | Integer | 高(mm) |
| 8 | `cooX` | Float | 站点X坐标 |
| 9 | `cooY` | Float | 站点Y坐标 |
| 10 | `cooZ` | Float | 站点Z坐标 |
| 11 | `orgCode` | String | 组织编号 |
| 12 | `mapCode` | String | 所属地图编号 |
| 13 | `haveHolder` | Integer | 是否有支架 |
| 14 | `siteType` | String | 站点类型(地图元素类型) |
| 15 | `areaCode` | String | 区域编号 |
| 16 | `inOutFlag` | String | 内外层标识 |
| 17 | `maxCapacity` | Integer | 最大容量 |
| 18 | `sendSeqMax` | Integer | 下发任务数 |
| 19 | `mapSwitchCode` | String | 地图交接点编号 |
| 20 | `replenishCarrier` | String | 是否自动补充载具 0:否；1：是 |
| 21 | `taskChainType` | String | 任务类型 |
| 22 | `targetRouteParam` | String | 自动补充载具来源 |
| 23 | `heightLimit` | Integer | 限高 |
| 24 | `carrierDir` | String | 货架角度,地图属性中获取(carrierAngleForCms) |
| 25 | `navigateMode` | String | 导航方式 |
| 26 | `wbCodeGroup` | String | 工作台组编号 |
| 27 | `createUser` | String | 创建人 |
| 28 | `createTime` | OffsetDateTime | 创建时间 |
| 29 | `updateUser` | String | 更新人 |
| 30 | `updateTime` | OffsetDateTime | 更新时间 |

<a id="opensdksitestatus"></a>
<a id="domain-opensdksitestatus"></a>
## OpenSdkSiteStatus

基线类：`robot.glory.tas.module.status.domain.SiteStatus`

| 项目 | 内容 |
| --- | --- |
| 字段总数 | 21 |
| 继承来源 | `SlotStatus`, `SiteStatus` |

| # | 字段名 | 类型 | 说明 |
| --- | --- | --- | --- |
| 1 | `carrierCode` | String | 搬运对象编号 |
| 2 | `carrierDir` | String | 当前记录的货架方向 |
| 3 | `carrierType` | String | 搬运对象类型 载具搬运对象 OR 普通搬运对象 |
| 4 | `carrierCategory` | String | 搬运对象子类型 货架、料箱、托盘、车、包裹等 |
| 5 | `temporaryCarrier` | Integer | 是否临时搬运对象 |
| 6 | `dataLabel` | String | 自定义数据标签 |
| 7 | `inCapacity` | Integer | 可入库容量 |
| 8 | `outCapacity` | Integer | 可出库容量 |
| 9 | `lockedOutCapacity` | Integer | 出库锁定容量 |
| 10 | `lockedInCapacity` | Integer | 入库锁定容量 |
| 11 | `indLock` | Integer | 锁定标记(0未锁定) -- 对于排队任务无效 |
| 12 | `lockSource` | String | 锁定源, 任务生成时锁定, 使用任务单号 |
| 13 | `subLockSource` | String | 锁定的子任务编呈 |
| 14 | `areaCode` | String | 区域编号 |
| 15 | `groupLabel` | String | 组标签 |
| 16 | `createTime` | OffsetDateTime | 创建日期 |
| 17 | `updateTime` | OffsetDateTime | 更新日期 |
| 18 | `createUser` | String | 创建人 |
| 19 | `updateUser` | String | 更新人 |
| 20 | `uuid` | String | UUID |
| 21 | `siteCode` | String | 地图数据编号(地图编号+X坐标+Y坐标)1 |

<a id="opensdkslammap"></a>
<a id="domain-opensdkslammap"></a>
## OpenSdkSlamMap

基线类：`robot.glory.cms.domain.SlamMap`

| 项目 | 内容 |
| --- | --- |
| 字段总数 | 14 |
| 继承来源 | `SlamMap` |

| # | 字段名 | 类型 | 说明 |
| --- | --- | --- | --- |
| 1 | `id` | Integer |  |
| 2 | `navType` | String | 导航类型 |
| 3 | `slamMapCode` | String | 编号 |
| 4 | `slamMapName` | String | 名称 |
| 5 | `elcMapCode` | String | 地图编号 |
| 6 | `ip` | String | 正在编辑的用户ip |
| 7 | `inputFileName` | String | 文件名 |
| 8 | `slamMapVersion` | Integer | 待更新版本(未来版本) |
| 9 | `amrTypeCodes` | String | 设备类型 |
| 10 | `createUser` | String | 创建人 |
| 11 | `createTime` | OffsetDateTime | 创建时间 |
| 12 | `updateUser` | String | 更新人 |
| 13 | `updateTime` | OffsetDateTime | 更新时间 |
| 14 | `slamMapVersionReal` | Integer | 已更新版本号 |

<a id="opensdkslotlayer"></a>
<a id="domain-opensdkslotlayer"></a>
## OpenSdkSlotLayer

基线类：`robot.glory.tas.module.status.domain.SlotLayer`

| 项目 | 内容 |
| --- | --- |
| 字段总数 | 24 |
| 继承来源 | `SlotLayer` |

| # | 字段名 | 类型 | 说明 |
| --- | --- | --- | --- |
| 1 | `slotLayerCode` | String | 存储层次编号 |
| 2 | `slotCode` | String | 存储对象编号 |
| 3 | `colCount` | Integer | 行数 |
| 4 | `slotCategory` | String | 存储对象类型 |
| 5 | `cooZ` | Float | Z轴高度 |
| 6 | `carrierHeight` | Integer | 载具高度（含货物高度）\* |
| 7 | `inOutLock` | String | 标识出库或入库锁定 |
| 8 | `lockSource` | String | 锁定源, 任务生成时锁定, 使用任务单号 |
| 9 | `subLockSource` | String | 锁定的子任务编呈 |
| 10 | `executeStatus` | String | 执行状态：空闲\|已分配任务\|已举升\|在途\|占用状态 |
| 11 | `liftStatus` | Integer | 是否被举升状态(AGV上)， 1:是， 0：否 |
| 12 | `parentCarrierCode` | String | 父搬运对象编号 |
| 13 | `parentSlotLayerCode` | String | 父堆叠层次编号 |
| 14 | `dataLabel` | String | 备用字段 |
| 15 | `carrierCode` | String | 搬运对象编号 |
| 16 | `carrierDir` | String | 当前记录的货架方向 |
| 17 | `carrierType` | String | 搬运对象类型 载具搬运对象 OR 普通搬运对象 |
| 18 | `carrierCategory` | String | 搬运对象子类型 货架、料箱、托盘、车、包裹等 |
| 19 | `temporaryCarrier` | Integer | 是否临时搬运对象 |
| 20 | `efStatus` | Integer | 载具是否为空 |
| 21 | `createTime` | OffsetDateTime | 创建日期 |
| 22 | `updateTime` | OffsetDateTime | 更新日期 |
| 23 | `createUser` | String | 载具是否为空 |
| 24 | `updateUser` | String | 载具是否为空 |

<a id="opensdkstack"></a>
<a id="domain-opensdkstack"></a>
## OpenSdkStack

基线类：`robot.glory.cms.domain.Stack`

| 项目 | 内容 |
| --- | --- |
| 字段总数 | 15 |
| 继承来源 | `Stack` |

| # | 字段名 | 类型 | 说明 |
| --- | --- | --- | --- |
| 1 | `stackCode` | String | 巷道编号 |
| 2 | `stackName` | String | 巷道别称 |
| 3 | `orgCode` | String | 组织编号 |
| 4 | `mapCode` | String | 地图编号 |
| 5 | `stackCheck` | Integer | 巷道结构完整校验 |
| 6 | `areaCode` | String | 区域编号 |
| 7 | `openFlag` | Integer | 是否开启特征值 |
| 8 | `labelValue` | String | 巷道特征值 |
| 9 | `inOutType` | String | 进出方式 |
| 10 | `enableFlag` | Integer | 启用标识 1-启用 0-禁用 |
| 11 | `manual` | Integer | 是否为人工巷道：人工巷道可任意位置绑定解绑，不用按照顺序 |
| 12 | `createUser` | String | 创建人 |
| 13 | `createTime` | OffsetDateTime | 创建时间 |
| 14 | `updateUser` | String | 更新人 |
| 15 | `updateTime` | OffsetDateTime | 更新时间 |

<a id="opensdkstackdetail"></a>
<a id="domain-opensdkstackdetail"></a>
## OpenSdkStackDetail

基线类：`robot.glory.cms.domain.StackDetail`

| 项目 | 内容 |
| --- | --- |
| 字段总数 | 10 |
| 继承来源 | `StackDetail` |

| # | 字段名 | 类型 | 说明 |
| --- | --- | --- | --- |
| 1 | `siteCode` | String | 站点编号 |
| 2 | `siteType` | String | 站点属性类型(巷道头、巷道尾、巷道缓存区) |
| 3 | `orgCode` | String | 组织编号 |
| 4 | `mapCode` | String | 地图编号 |
| 5 | `stackCode` | String | 巷道编号 |
| 6 | `bufferSeq` | Integer | 巷道缓存区顺序 |
| 7 | `createUser` | String | 创建人 |
| 8 | `createTime` | OffsetDateTime | 创建时间 |
| 9 | `updateUser` | String | 更新人 |
| 10 | `updateTime` | OffsetDateTime | 更新时间 |

<a id="opensdkstacklinestatus"></a>
<a id="domain-opensdkstacklinestatus"></a>
## OpenSdkStackLineStatus

基线类：`robot.glory.tas.module.status.domain.StackLineStatus`

| 项目 | 内容 |
| --- | --- |
| 字段总数 | 7 |
| 继承来源 | `StackLineStatus` |

| # | 字段名 | 类型 | 说明 |
| --- | --- | --- | --- |
| 1 | `siteCode` | String | 地图数据编号 |
| 2 | `lockSource` | String | 锁定源 |
| 3 | `inOutLock` | String | 标识出库或入库锁定 |
| 4 | `stackCode` | String | 巷道编号 |
| 5 | `bufferSeq` | Integer | 序列 |
| 6 | `createTime` | OffsetDateTime | 创建时间 |
| 7 | `updateTime` | OffsetDateTime | 更新时间 |

<a id="opensdkstackstatus"></a>
<a id="domain-opensdkstackstatus"></a>
## OpenSdkStackStatus

基线类：`robot.glory.tas.module.status.domain.StackStatus`

| 项目 | 内容 |
| --- | --- |
| 字段总数 | 10 |
| 继承来源 | `StackStatus` |

| # | 字段名 | 类型 | 说明 |
| --- | --- | --- | --- |
| 1 | `stackCode` | String | 巷道编号 |
| 2 | `inCapacity` | Integer | 可入库容量 |
| 3 | `outCapacity` | Integer | 可出库容量 |
| 4 | `lockedOutCapacity` | Integer | 出库锁定容量 |
| 5 | `lockedInCapacity` | Integer | 入库锁定容量 |
| 6 | `labelValue` | String | 巷道特征值 |
| 7 | `createTime` | OffsetDateTime | 创建日期 |
| 8 | `updateTime` | OffsetDateTime | 更新日期 |
| 9 | `createUser` | String | 创建人 |
| 10 | `updateUser` | String | 更新人 |

<a id="opensdksubtask"></a>
<a id="domain-opensdksubtask"></a>
## OpenSdkSubTask

基线类：`robot.glory.tas.module.task.domain.SubTask`

| 项目 | 内容 |
| --- | --- |
| 字段总数 | 83 |
| 继承来源 | `SubTask` |

| # | 字段名 | 类型 | 说明 |
| --- | --- | --- | --- |
| 1 | `seqTask` | Integer | 是否顺序出库，1:是， 0:否 |
| 2 | `assign` | Integer | 是否已认领 |
| 3 | `nodeId` | String | 哪个节点生成的子任务 |
| 4 | `nodeName` | String | 节点名称 |
| 5 | `temporaryCarrier` | Integer | 是否临时搬运对象 |
| 6 | `groupSeq` | Long | 按组顺序出库 |
| 7 | `amrStatus` | String | 小车执行状态, 任务开始, 装载货架, 任务完成 |
| 8 | `sendTaskTime` | OffsetDateTime | 下发任务时间 |
| 9 | `taskStartTime` | OffsetDateTime | 任务开始时间 |
| 10 | `moveCompleteTime` | OffsetDateTime | 移动完成时间 |
| 11 | `liftCompleteTime` | OffsetDateTime | 举升货架完成时间 |
| 12 | `transportCompleteTime` | OffsetDateTime | 搬运货架完成时间 |
| 13 | `downCompleteTime` | OffsetDateTime | 放下货架完成时间 |
| 14 | `loadItemTime` | OffsetDateTime | 开始装载时间 |
| 15 | `enterQueueTime` | OffsetDateTime | 进入排队区时间 |
| 16 | `endTime` | OffsetDateTime | 任务完成时间 |
| 17 | `subTaskCode` | String | 子任务编号，对应流程实例的节点任务编号 |
| 18 | `taskNodeType` | String | 任务节点类型，对应流程实例的节点任务类型，如搬运任务节点，设备任务节点，外设任务节点。 |
| 19 | `subTaskType` | String | 子任务类型，对应CMS12个任务模板任务组节点，以及10个设备任务类型 |
| 20 | `taskChainCode` | String | 任务链编号, 对应流程实例编号 |
| 21 | `taskChainType` | String | 任务链类型，对应流程定义编号 |
| 22 | `businessKey` | String | 业务编号，对应流程实例的业务键，与流程实例编号一一对应 |
| 23 | `taskGroupCode` | String | 任务组编号，一个任务组，如按组分配 |
| 24 | `parentTaskCode` | String | 顺序出库父编号 |
| 25 | `seqId` | Long | 顺序出库序列 |
| 26 | `carrierCode` | String | 搬运的搬运对象，可以是载具，也可以是货物(CAR\包裹) |
| 27 | `carrierType` | String | 搬运对象的具体类型 |
| 28 | `carrierCategory` | String | 如果是载具, 子类型为(货架、托盘、料箱)，如果为普通，子类型为(CAR，包裹) |
| 29 | `carrierStartDir` | String | 搬运对象起点搬运方向 |
| 30 | `carrierEndDir` | String | 搬运对象终点搬运方向 |
| 31 | `taskStatus` | String | 任务状态(1:已创建，2:已发送， 5：已取消， 9：已完成) |
| 32 | `crossVisionDoor` | String | 是否经过视觉门 |
| 33 | `applyStatus` | String | 申请状态 |
| 34 | `interrupt` | Integer | 任务能够被打断， 能被打断的任务， 接收到打断消息后， 载具不用背到目标点，任务直接完成。 |
| 35 | `rootPiCode` | String | 根流程实例编号 |
| 36 | `startSlotCode` | String | 起始站点编号 |
| 37 | `startSlotCategory` | String | 起始槽类型(slot or bin) |
| 38 | `rootPdCode` | String | 根流程定义编号 |
| 39 | `endSlotCode` | String | 终点站点编号 |
| 40 | `endSlotCategory` | String | 终点站点类型(slot or bin) |
| 41 | `sourceEndSlotCode` | String | 原始终点站点编号 |
| 42 | `sourceEndSlotCategory` | String | 原始终点站点类型(slot or bin) |
| 43 | `startStackCode` | String | 起点巷道编号 |
| 44 | `endStackCode` | String | 终点巷道编号 |
| 45 | `amrCategory` | String | AMR系列 |
| 46 | `amrType` | String | 车型 |
| 47 | `amrCode` | String | AMR编号，任务开始时记录设备编号 |
| 48 | `robots` | `List<String>` | AMR编号车号集合 |
| 49 | `orgCode` | String | 组织编号 |
| 50 | `mapCode` | String | 该节点任务的起点地图编号 |
| 51 | `endMapCode` | String | 该节点任务的终点地图编号 |
| 52 | `amrStartDir` | String | 任务起始点方向 |
| 53 | `amrEndDir` | String | 任务终点方向 |
| 54 | `priority` | Integer | 任务优先级 |
| 55 | `subTaskGenParam` | String | 子任务生成参数 |
| 56 | `subTaskMsg` | String | 任务执行消息(已解析，待下发给RCS或WCS) |
| 57 | `cancelMsg` | String | 取消消息 |
| 58 | `restartX` | String | 重发任务的x坐标 |
| 59 | `restartY` | String | 重发任务的y坐标 |
| 60 | `cancelSubTaskCode` | String | 取消的任务编号，取消重发/换车时使用 |
| 61 | `interruptSubTaskCode` | String | 打断该任务的任务编号 |
| 62 | `switchSubTaskCode` | String | 切换终点的子任务编号 |
| 63 | `replaceAgvFlag` | Boolean | 是否是换车 |
| 64 | `cancelType` | String | 取消类型区分 cancelTypeEnum |
| 65 | `cancelFlag` | String | 取消标志 cancelFlagEnum |
| 66 | `customField` | String | 自定义字段, 存JSON格式 |
| 67 | `notifyFlag` | Integer | 是否通知业务系统 |
| 68 | `notifyValues` | String | [ |
| 69 | `labelValue` | String | 标签 |
| 70 | `trustRcsCarrierPos` | Integer | 是否信任rcs起点 |
| 71 | `createTime` | OffsetDateTime | 创建日期 |
| 72 | `updateTime` | OffsetDateTime | 状态变更日期 |
| 73 | `createUser` | String | [ |
| 74 | `updateUser` | String | [ |
| 75 | `amrAction` | String | 动作类型：滚动-ROLL，举升-LIFT，翻盖-RENOVATE |
| 76 | `operationType` | String | 执行机构对接操作：COLLECT-接料, DELIVERY-送料 |
| 77 | `startMileage` | String | 起始里程 |
| 78 | `endMileage` | String | 终点里程 |
| 79 | `startBattery` | Integer | 起始电量 |
| 80 | `endBattery` | Integer | 终点电量 |
| 81 | `remark` | String | 子任务的自动备注信息 |
| 82 | `cobot` | String | 合车任务，AMR编号 |
| 83 | `destCrossSiteCode` | String | 切地图目标地图切换点 |

<a id="opensdktaskchain"></a>
<a id="domain-opensdktaskchain"></a>
## OpenSdkTaskChain

基线类：`robot.glory.tas.module.task.domain.TaskChain`

| 项目 | 内容 |
| --- | --- |
| 字段总数 | 40 |
| 继承来源 | `TaskChain` |

| # | 字段名 | 类型 | 说明 |
| --- | --- | --- | --- |
| 1 | `taskChainCode` | String | 任务链编号, 唯一编号，初始值与businessKey一致 |
| 2 | `businessKey` | String | 业务编号，对应流程实例的业务键，与流程实例编号一一对应 |
| 3 | `piCode` | String | 流程实例编号(process instance) (任务流程编号) |
| 4 | `taskChainType` | String | 任务链类型，对应流程定义编号(任务流程类型) |
| 5 | `processDefId` | String | 流程定义ID |
| 6 | `rootProcessInstanceId` | String | 根节点任务流程实例编号 |
| 7 | `taskGroupCode` | String | 任务组编号，一个任务组，如按组顺序出库 |
| 8 | `groupSeq` | Long | 按组顺序出库 |
| 9 | `seqTask` | Integer | 是否顺序出库 |
| 10 | `parentTaskCode` | String | 顺序出库父编号 |
| 11 | `seqId` | Long | 顺序出库序列 |
| 12 | `mapCode` | String | 地图编号 |
| 13 | `amrCode` | String | AMR编号，任务开始时记录设备编号 |
| 14 | `taskStatus` | String | 任务状态(-1:顺序出库排队中,1:已创建，2:已执行， 5：已取消， 9：已完成) |
| 15 | `maxTime` | Integer | 流程最大执行时间S (超时时长) |
| 16 | `priority` | Integer | 任务优先级 |
| 17 | `taskGenParam` | String | 任务链生成参数 |
| 18 | `taskCancelParam` | String | 任务取消参数 |
| 19 | `cancelReason` | String | 取消参数 |
| 20 | `cancelReportConfig` | String | 取消上报的配置 |
| 21 | `cancelReportMsgBody` | String | 取消上报报文模板 |
| 22 | `sourceType` | String | 任务链来源类型，用户生成、软取消生成、系统自动生成 |
| 23 | `sendTaskTime` | OffsetDateTime | 下发任务时间 |
| 24 | `taskStartTime` | OffsetDateTime | 任务开始时间 |
| 25 | `loadItemTime` | OffsetDateTime | 开始装载时间 |
| 26 | `endTime` | OffsetDateTime | 任务完成时间 |
| 27 | `createTime` | OffsetDateTime | 创建日期 |
| 28 | `updateTime` | OffsetDateTime | 更新日期 |
| 29 | `createUser` | String | 流程定义ID |
| 30 | `updateUser` | String | 流程定义ID |
| 31 | `strategyValue` | String | GROUP_SEQ枚举时采用如下策略 |
| 32 | `dataLabel` | String | 自定义数据标签 |
| 33 | `startRouteType` | String | 起始站点类型 \* |
| 34 | `startRouteCode` | String | 起始站点值 \* |
| 35 | `endRouteType` | String | 终点站点类型 \* |
| 36 | `endRouteCode` | String | 终点站点类型 \* |
| 37 | `carrierCode` | String | 载具编号\* |
| 38 | `traceId` | String | 链路ID\* |
| 39 | `cobot` | String | 合车任务，AMR编号\* |
| 40 | `crossMapResources` | String | 关联电梯编号 |
