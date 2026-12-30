---
title: "数据传输对象"
section: "基线类封装"
type: category
source: "https://192.168.6.21/web/rcs/docs/sdk/#数据传输对象"
items: ["OpenSdkBinStatusDO", "OpenSdkPageParameterDTO", "OpenSdkServerDto"]
tags: ["数据传输对象"]
---

<a id="数据传输对象"></a>
# 数据传输对象

> 分区: 基线类封装 · 条目: 3 · 原页锚点: `数据传输对象`

## 目录

| 条目 | 说明 |
| --- | --- |
| [`OpenSdkBinStatusDO`](#opensdkbinstatusdo) | 基线类：robot.glory.tas.module.status.dto.BinStatusDO |
| [`OpenSdkPageParameterDTO`](#opensdkpageparameterdto) | 基线类：robot.glory.framework.core.common.PageParameterDTO |
| [`OpenSdkServerDto`](#opensdkserverdto) | 基线类：robot.glory.cms.dto.ServerDto |

<a id="opensdkbinstatusdo"></a>
<a id="dto-opensdkbinstatusdo"></a>
## OpenSdkBinStatusDO

基线类：`robot.glory.tas.module.status.dto.BinStatusDO`

| 项目 | 内容 |
| --- | --- |
| 字段总数 | 39 |
| 继承来源 | `BinStatusDO` |

| # | 字段名 | 类型 | 说明 |
| --- | --- | --- | --- |
| 1 | `binCode` | String | 仓位CODE |
| 2 | `carrierCode` | String | 搬运对象编号 |
| 3 | `carrierDir` | String | 当前记录的货架方向 |
| 4 | `carrierType` | String | 搬运对象类型 载具搬运对象 OR 普通搬运对象 |
| 5 | `carrierCategory` | String | 搬运对象子类型 货架、料箱、托盘、车、包裹等 |
| 6 | `dataLabel` | String | 自定义数据标签 |
| 7 | `indLock` | Integer | 锁定标记(0未锁定) |
| 8 | `lockSource` | String | 锁定源, 任务生成时锁定, 使用任务单号 |
| 9 | `binName` | String | 别名(客仓编号) |
| 10 | `enableFlag` | Integer | 1是可用， 0为不可用（用户） |
| 11 | `enableFlagText` | String | 是否可用名称 |
| 12 | `binCategory` | String | 所属类型 |
| 13 | `binTypeCode` | String | 仓位类型编号 |
| 14 | `cooX` | Float | X坐标 |
| 15 | `cooY` | Float | Y坐标 |
| 16 | `cooZ` | Float | Z坐标 |
| 17 | `rowCount` | Integer | 行 |
| 18 | `colCount` | Integer | 列数 |
| 19 | `level` | Integer | 层数\内层-2还是外层-1 |
| 20 | `singleFlag` | String | 是否单层 |
| 21 | `maxCapacity` | Integer | 最大容量 |
| 22 | `mrtaSelect` | Integer | 算法控制 |
| 23 | `storageType` | String | 载具类型 |
| 24 | `storageCode` | String | 载具编号 |
| 25 | `orgCode` | String | 组织编号 |
| 26 | `capacity` | Integer | 容量 |
| 27 | `blkReaCode` | String | 冻结原因 |
| 28 | `areaCode` | String | 区域编号\* |
| 29 | `inCapacity` | Integer | 可入库容量 |
| 30 | `outCapacity` | Integer | 可出库容量 |
| 31 | `lockedOutCapacity` | Integer | 出库锁定容量 |
| 32 | `lockedInCapacity` | Integer | 入库锁定容量 |
| 33 | `subLockSource` | String | 子锁定源 |
| 34 | `mapCode` | String | 地图编号 |
| 35 | `currentMapCode` | String | 当前地图编号 |
| 36 | `loadHeightOffset` | Integer | 满叉基准高度 |
| 37 | `machineDataCode` | String | 机台数据编号\* |
| 38 | `channelCode` | String | 通道编号 |
| 39 | `binDir` | String | 仓位方向\* |

<a id="opensdkpageparameterdto"></a>
<a id="dto-opensdkpageparameterdto"></a>
## OpenSdkPageParameterDTO

基线类：`robot.glory.framework.core.common.PageParameterDTO`

| 项目 | 内容 |
| --- | --- |
| 字段总数 | 0 |

*（无字段）*

<a id="opensdkserverdto"></a>
<a id="dto-opensdkserverdto"></a>
## OpenSdkServerDto

基线类：`robot.glory.cms.dto.ServerDto`

| 项目 | 内容 |
| --- | --- |
| 字段总数 | 24 |
| 继承来源 | `ServerDto` |

| # | 字段名 | 类型 | 说明 |
| --- | --- | --- | --- |
| 1 | `serverCode` | String | 编号 |
| 2 | `serverName` | String | 名称 |
| 3 | `typeCode` | String | 类型编号 |
| 4 | `typeName` | String | 类型名称 |
| 5 | `orgCode` | String | 组织编号 |
| 6 | `orgName` | String | 组织名称 |
| 7 | `mapCodeStr` | String | 关联地图编号 |
| 8 | `mapNameStr` | String | 关联地图名称 |
| 9 | `mode` | Integer | 通信方式 |
| 10 | `enableFlag` | Integer | 是否开启信息采集 |
| 11 | `enableFlagText` | String | 是否开启信息采集 |
| 12 | `ip` | String | IP |
| 13 | `vip` | String | VIP |
| 14 | `port` | Integer | 配置端口 |
| 15 | `logPort` | Integer | 日志端口 |
| 16 | `restPort` | Integer | rest端口 |
| 17 | `udpPort` | Integer | udp端口 |
| 18 | `allowIps` | String | 允许配置的IPs |
| 19 | `serverUrl` | String | 服务入口URL |
| 20 | `remoteConfParam` | String | 远程配置参数报文 |
| 21 | `sourceType` | String | 服务来源，1-运管同步过来，2-用户自己添加 |
| 22 | `serverStatus` | String | 服务状态，1有效，0失效 |
| 23 | `opsComponentCode` | String | 运管组件编号 |
| 24 | `aesKey` | String | 秘钥 |
