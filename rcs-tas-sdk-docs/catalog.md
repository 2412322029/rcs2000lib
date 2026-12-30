# 全量条目索引（catalog）
> RCS-2000 OPEN-SDK 的扁平化检索表：每一行是一个方法 / 类 / 枚举 / 常量组。
> 来源: <https://192.168.6.21/web/rcs/docs/sdk/> · 抓取日期: 2026-12-30
> 用法: `grep -n "关键词" catalog.md` → 命中的「条目」链接直达分类文件内的该条目。分区导航与调用约定见 [AGENTS.md](AGENTS.md)。
> 规模: 7 个分类分区 / 103 个分类文件 / 810 个条目（H3 664 个 + H4 146 个）；总览见 [00-overview.md](00-overview.md)

## 1. 业务API（`01-business-api/`）

| 条目 | 说明 | 所属分类 |
| --- | --- | --- |
| [`bind`](01-business-api/OpenSdkCarrierGbtApi.md#bind) | 载具绑定。 | OpenSdkCarrierGbtApi(载具相关接口) |
| [`unbind`](01-business-api/OpenSdkCarrierGbtApi.md#unbind) | 载具解绑。 | OpenSdkCarrierGbtApi(载具相关接口) |
| [`lock`](01-business-api/OpenSdkCarrierGbtApi.md#lock) | 载具禁用与启用接口。 | OpenSdkCarrierGbtApi(载具相关接口) |
| [`bind`](01-business-api/OpenSdkMatLabelGbtApi.md#bind-1) | 物料标签绑定。 | OpenSdkMatLabelGbtApi(物料相关接口) |
| [`unbind`](01-business-api/OpenSdkMatLabelGbtApi.md#unbind-1) | 物料标签解绑。 | OpenSdkMatLabelGbtApi(物料相关接口) |
| [`queryTaskStatus`](01-business-api/OpenSdkQueryGbtApi.md#querytaskstatus) | 查询任务状态接口。 | OpenSdkQueryGbtApi(查询相关接口) |
| [`queryRobotStatus`](01-business-api/OpenSdkQueryGbtApi.md#queryrobotstatus) | 查询机器人状态接口。 | OpenSdkQueryGbtApi(查询相关接口) |
| [`queryCarrierStatus`](01-business-api/OpenSdkQueryGbtApi.md#querycarrierstatus) | 查询载具状态接口。 | OpenSdkQueryGbtApi(查询相关接口) |
| [`group`](01-business-api/OpenSdkRobotTaskGbtApi.md#group) | 任务组接口。 | OpenSdkRobotTaskGbtApi(任务相关接口) |
| [`submit`](01-business-api/OpenSdkRobotTaskGbtApi.md#submit) | 任务下发接口。 | OpenSdkRobotTaskGbtApi(任务相关接口) |
| [`continueTaskExt`](01-business-api/OpenSdkRobotTaskGbtApi.md#continuetaskext) | 继续任务接口扩展功能。 | OpenSdkRobotTaskGbtApi(任务相关接口) |
| [`cancel`](01-business-api/OpenSdkRobotTaskGbtApi.md#cancel) | 任务取消接口。 | OpenSdkRobotTaskGbtApi(任务相关接口) |
| [`priority`](01-business-api/OpenSdkRobotTaskGbtApi.md#priority) | 调整任务优先级。 | OpenSdkRobotTaskGbtApi(任务相关接口) |
| [`preTask`](01-business-api/OpenSdkRobotTaskGbtApi.md#pretask) | 预调度任务下发接口。 | OpenSdkRobotTaskGbtApi(任务相关接口) |
| [`bind`](01-business-api/OpenSdkSlotGbtApi.md#bind-2) | 站点/仓位绑定。 | OpenSdkSlotGbtApi(储位相关接口) |
| [`lock`](01-business-api/OpenSdkSlotGbtApi.md#lock-1) | 站点禁用与启用接口。 | OpenSdkSlotGbtApi(储位相关接口) |
| [`lockBin`](01-business-api/OpenSdkSlotGbtApi.md#lockbin) | 仓位锁定。 | OpenSdkSlotGbtApi(储位相关接口) |
| [`clearStack`](01-business-api/OpenSdkSlotGbtApi.md#clearstack) | 清堆操作。 | OpenSdkSlotGbtApi(储位相关接口) |
| [`notify`](01-business-api/OpenSdkWcsTaskSpi.md#notify) | 外设执行通知接口。 | OpenSdkWcsTaskSpi(外设相关接口) |
| [`pause`](01-business-api/OpenSdkZoneGbtApi.md#pause) | 按区域暂停与恢复机器人接口。 | OpenSdkZoneGbtApi(区域控制相关接口) |
| [`homing`](01-business-api/OpenSdkZoneGbtApi.md#homing) | 机器人归巢接口。 | OpenSdkZoneGbtApi(区域控制相关接口) |
| [`banish`](01-business-api/OpenSdkZoneGbtApi.md#banish) | 机器人驱离接口。 | OpenSdkZoneGbtApi(区域控制相关接口) |
| [`blockade`](01-business-api/OpenSdkZoneGbtApi.md#blockade) | 按区域封锁接口。 | OpenSdkZoneGbtApi(区域控制相关接口) |
| [`doQueryAgvStatus`](01-business-api/OpenSdkRobotTaskApiV3.md#doqueryagvstatus) | 查询AGV状态。 | OpenSdkRobotTaskApiV3(v3查询相关接口) |
| [`doQueryTaskStatus`](01-business-api/OpenSdkRobotTaskApiV3.md#doquerytaskstatus) | 查询任务状态。 | OpenSdkRobotTaskApiV3(v3查询相关接口) |
| [`doOperateRobot`](01-business-api/OpenSdkRobotTaskApiV3.md#dooperaterobot) | 操作机器人（暂停/恢复/驱离等）。 | OpenSdkRobotTaskApiV3(v3查询相关接口) |
| [`doSyncSite`](01-business-api/OpenSdkRobotTaskApiV3.md#dosyncsite) | 同步站点数据。 | OpenSdkRobotTaskApiV3(v3查询相关接口) |

## 2. SDK（`02-sdk/`）

| 条目 | 说明 | 所属分类 |
| --- | --- | --- |
| [`getAmrBusinessStatusByDataLabel`](02-sdk/AmrOpenSdk.md#getamrbusinessstatusbydatalabel) | 根据扩展字段查询，获取车业务状态。 | AmrOpenSdk(设备SDK) |
| [`updateDataLabelByAmr`](02-sdk/AmrOpenSdk.md#updatedatalabelbyamr) | 根据车编号更新扩展值。 | AmrOpenSdk(设备SDK) |
| [`getSiteAmrCode`](02-sdk/AmrOpenSdk.md#getsiteamrcode) | 通过点位名称获取点位上记录的车号。 | AmrOpenSdk(设备SDK) |
| [`getAmr`](02-sdk/AmrOpenSdk.md#getamr) | 通过Amr编号获取车型对象。 | AmrOpenSdk(设备SDK) |
| [`getAmrModel`](02-sdk/AmrOpenSdk.md#getamrmodel) | — | AmrOpenSdk(设备SDK) |
| [`findAmr`](02-sdk/AmrOpenSdk.md#findamr) | 确定车型。 | AmrOpenSdk(设备SDK) |
| [`freeAmrToRcs`](02-sdk/AmrOpenSdk.md#freeamrtorcs) | 释放小车。 | AmrOpenSdk(设备SDK) |
| [`getAmrSlotCode`](02-sdk/AmrOpenSdk.md#getamrslotcode) | — | AmrOpenSdk(设备SDK) |
| [`getAmrSlot`](02-sdk/AmrOpenSdk.md#getamrslot) | — | AmrOpenSdk(设备SDK) |
| [`getSlotAmrCode`](02-sdk/AmrOpenSdk.md#getslotamrcode) | — | AmrOpenSdk(设备SDK) |
| [`getAmrBusinessStatus`](02-sdk/AmrOpenSdk.md#getamrbusinessstatus) | — | AmrOpenSdk(设备SDK) |
| [`lockAmr`](02-sdk/AmrOpenSdk.md#lockamr) | 锁定并挑选小车。 | AmrOpenSdk(设备SDK) |
| [`amrInSlotCode`](02-sdk/AmrOpenSdk.md#amrinslotcode) | 是否有AMR在指定位置。 | AmrOpenSdk(设备SDK) |
| [`getAmrNumControlCount`](02-sdk/AmrOpenSdk.md#getamrnumcontrolcount) | 地图该车类型的水位数 | AmrOpenSdk(设备SDK) |
| [`queryRobotStatus`](02-sdk/AmrOpenSdk.md#queryrobotstatus-1) | — | AmrOpenSdk(设备SDK) |
| [`pauseAmr`](02-sdk/AmrControlOpenSdk.md#pauseamr) | 暂停/继续AMR。 | AmrControlOpenSdk(设备控制SDK) |
| [`excludeAmr`](02-sdk/AmrControlOpenSdk.md#excludeamr) | 排除/恢复AMR。 | AmrControlOpenSdk(设备控制SDK) |
| [`removeAmr`](02-sdk/AmrControlOpenSdk.md#removeamr) | 移除AMR。 | AmrControlOpenSdk(设备控制SDK) |
| [`freeAmr`](02-sdk/AmrControlOpenSdk.md#freeamr) | 释放AMR。 | AmrControlOpenSdk(设备控制SDK) |
| [`getCarrier`](02-sdk/CarrierOpenSdk.md#getcarrier) | 通过搬运对象编号转化为CarrierNo。 | CarrierOpenSdk(载具SDK) |
| [`getCarrierType`](02-sdk/CarrierOpenSdk.md#getcarriertype) | 通过载具编号获取载具类型编号。 | CarrierOpenSdk(载具SDK) |
| [`getCarrierInfoStructure`](02-sdk/CarrierOpenSdk.md#getcarrierinfostructure) | 通过载具类型编号获取载具结构。 | CarrierOpenSdk(载具SDK) |
| [`getCarrierHeight`](02-sdk/CarrierOpenSdk.md#getcarrierheight) | 通过载具类型编号获取载具高度。 | CarrierOpenSdk(载具SDK) |
| [`hasTask`](02-sdk/CarrierOpenSdk.md#hastask) | 载具是否有任务。 | CarrierOpenSdk(载具SDK) |
| [`unAssigned`](02-sdk/CarrierOpenSdk.md#unassigned) | 取消载具分配。 | CarrierOpenSdk(载具SDK) |
| [`releaseCarrier`](02-sdk/CarrierOpenSdk.md#releasecarrier) | 通过载具对象、任务链编号释放载具。 | CarrierOpenSdk(载具SDK) |
| [`bindCarrierToSite`](02-sdk/CarrierOpenSdk.md#bindcarriertosite) | 载具与站点绑定。 | CarrierOpenSdk(载具SDK) |
| [`unbindFromSite`](02-sdk/CarrierOpenSdk.md#unbindfromsite) | 载具与站点解绑。 | CarrierOpenSdk(载具SDK) |
| [`unbindFromSiteOfCheckCarrierTask(3参数)`](02-sdk/CarrierOpenSdk.md#unbindfromsiteofcheckcarriertask-3参数) | 载具与站点解绑（校验载具任务）。 | CarrierOpenSdk(载具SDK) |
| [`unbindFromSiteOfCheckCarrierTask(4参数)`](02-sdk/CarrierOpenSdk.md#unbindfromsiteofcheckcarriertask-4参数) | 载具与站点解绑（含堆叠数量）。 | CarrierOpenSdk(载具SDK) |
| [`bindCarrierToMat`](02-sdk/CarrierOpenSdk.md#bindcarriertomat) | 载具与物料绑定。 | CarrierOpenSdk(载具SDK) |
| [`unbindFromMat`](02-sdk/CarrierOpenSdk.md#unbindfrommat) | 载具与物料解绑。 | CarrierOpenSdk(载具SDK) |
| [`enable`](02-sdk/CarrierOpenSdk.md#enable) | 启用载具。 | CarrierOpenSdk(载具SDK) |
| [`disable`](02-sdk/CarrierOpenSdk.md#disable) | 禁用载具。 | CarrierOpenSdk(载具SDK) |
| [`freeCarrier`](02-sdk/CarrierOpenSdk.md#freecarrier) | 解锁货架，向RCS发送释放载具消息。 | CarrierOpenSdk(载具SDK) |
| [`replaceCarrier`](02-sdk/CarrierOpenSdk.md#replacecarrier) | 替换载具。 | CarrierOpenSdk(载具SDK) |
| [`genTempCarrierCode`](02-sdk/CarrierOpenSdk.md#gentempcarriercode) | 生成临时载具编号。 | CarrierOpenSdk(载具SDK) |
| [`getCarrierCount`](02-sdk/CarrierOpenSdk.md#getcarriercount) | 获取电梯接驳点载具数量。 | CarrierOpenSdk(载具SDK) |
| [`getCarrierNoByCarrierCode`](02-sdk/CarrierOpenSdk.md#getcarriernobycarriercode) | 通过载具编号获取载具。 | CarrierOpenSdk(载具SDK) |
| [`getCarrierStatus`](02-sdk/CarrierOpenSdk.md#getcarrierstatus) | 根据搬运对象编号获取载具状态。 | CarrierOpenSdk(载具SDK) |
| [`checkAndSaveCarrierTask`](02-sdk/CarrierOpenSdk.md#checkandsavecarriertask) | 判断载具任务是否已存在，不存在则增加记录。 | CarrierOpenSdk(载具SDK) |
| [`findBoxFromPod`](02-sdk/CarrierOpenSdk.md#findboxfrompod) | 查找货架上的料箱。 | CarrierOpenSdk(载具SDK) |
| [`findCarrierListFromPod`](02-sdk/CarrierOpenSdk.md#findcarrierlistfrompod) | — | CarrierOpenSdk(载具SDK) |
| [`findCarrierFromSlot`](02-sdk/CarrierOpenSdk.md#findcarrierfromslot) | — | CarrierOpenSdk(载具SDK) |
| [`checkPodCarrierBinHasTask`](02-sdk/CarrierOpenSdk.md#checkpodcarrierbinhastask) | 校验料箱是否有任务，已有任务，返回失败 | CarrierOpenSdk(载具SDK) |
| [`checkBoxPodHasTask`](02-sdk/CarrierOpenSdk.md#checkboxpodhastask) | 料箱是否有任务 | CarrierOpenSdk(载具SDK) |
| [`getPodBoxBinTaskNum`](02-sdk/CarrierOpenSdk.md#getpodboxbintasknum) | 获取货架上的料箱和仓位所有任务数。 | CarrierOpenSdk(载具SDK) |
| [`getBoxPodTaskNum`](02-sdk/CarrierOpenSdk.md#getboxpodtasknum) | 获取料箱所在货架的任务数量。 | CarrierOpenSdk(载具SDK) |
| [`getPodIdleEmptyBinsNum`](02-sdk/CarrierOpenSdk.md#getpodidleemptybinsnum) | 获取货架空闲仓位个数。 | CarrierOpenSdk(载具SDK) |
| [`getPodIdleEmptyBins`](02-sdk/CarrierOpenSdk.md#getpodidleemptybins) | 获取货架空闲仓位。 | CarrierOpenSdk(载具SDK) |
| [`checkPodEfStatus`](02-sdk/CarrierOpenSdk.md#checkpodefstatus) | 判断货架是否放满。 | CarrierOpenSdk(载具SDK) |
| [`getCarrierTypeByCarrierInfo`](02-sdk/CarrierOpenSdk.md#getcarriertypebycarrierinfo) | 获取料箱类型。 | CarrierOpenSdk(载具SDK) |
| [`checkCarrierPosition`](02-sdk/CarrierOpenSdk.md#checkcarrierposition) | 校验料箱位置，已经绑定了该料箱，或者料箱已举升，返回失败 | CarrierOpenSdk(载具SDK) |
| [`isCarrierOnSite`](02-sdk/CarrierOpenSdk.md#iscarrieronsite) | 载具是否在站点上。 | CarrierOpenSdk(载具SDK) |
| [`carrierHasAmrTask(3参数)`](02-sdk/CarrierOpenSdk.md#carrierhasamrtask-3参数) | 载具是否有该种类amr任务。 | CarrierOpenSdk(载具SDK) |
| [`carrierHasAmrTask(4参数)`](02-sdk/CarrierOpenSdk.md#carrierhasamrtask-4参数) | 载具是否有该种类amr任务（含中断类型）。 | CarrierOpenSdk(载具SDK) |
| [`carrierHasAmrTaskLock`](02-sdk/CarrierOpenSdk.md#carrierhasamrtasklock) | — | CarrierOpenSdk(载具SDK) |
| [`carrierAmrTaskLock`](02-sdk/CarrierOpenSdk.md#carrieramrtasklock) | — | CarrierOpenSdk(载具SDK) |
| [`putDownAndFreeCarrier`](02-sdk/CarrierOpenSdk.md#putdownandfreecarrier) | 放下载具。 | CarrierOpenSdk(载具SDK) |
| [`releaseCarrierAndCleanupResources`](02-sdk/CarrierOpenSdk.md#releasecarrierandcleanupresources) | 放下载具更新载具状态及堆叠信息。 | CarrierOpenSdk(载具SDK) |
| [`isCarrierOnLiftWaitSite`](02-sdk/CarrierOpenSdk.md#iscarrieronliftwaitsite) | 载具是否在电梯等待点。 | CarrierOpenSdk(载具SDK) |
| [`cancelTaskCarrierIsLift`](02-sdk/CarrierOpenSdk.md#canceltaskcarrierislift) | 取消任务后载具是否在车上。 | CarrierOpenSdk(载具SDK) |
| [`genTempCarrierStatusAndBin`](02-sdk/CarrierOpenSdk.md#gentempcarrierstatusandbin) | — | CarrierOpenSdk(载具SDK) |
| [`getCarrierByDataLabel`](02-sdk/CarrierOpenSdk.md#getcarrierbydatalabel) | 根据扩展字段获取载具状态。 | CarrierOpenSdk(载具SDK) |
| [`updateDataLabelByCarrier`](02-sdk/CarrierOpenSdk.md#updatedatalabelbycarrier) | 更新载具状态扩展值。 | CarrierOpenSdk(载具SDK) |
| [`findByParam`](02-sdk/CarrierOpenSdk.md#findbyparam) | 条件查询载具。 | CarrierOpenSdk(载具SDK) |
| [`unBindCarrierInBin`](02-sdk/CarrierOpenSdk.md#unbindcarrierinbin) | 解绑仓位上的载具。 | CarrierOpenSdk(载具SDK) |
| [`unBindCarrierInSite`](02-sdk/CarrierOpenSdk.md#unbindcarrierinsite) | 解绑站点上的载具。 | CarrierOpenSdk(载具SDK) |
| [`findByParam`](02-sdk/EqptOpenSdk.md#findbyparam-1) | 条件查询外设信息。 | EqptOpenSdk(外设SDK) |
| [`trafficLightOperation`](02-sdk/EqptOpenSdk.md#trafficlightoperation) | 通知红绿灯功能。 | EqptOpenSdk(外设SDK) |
| [`getEqptBySlot`](02-sdk/EqptOpenSdk.md#geteqptbyslot) | 根据站点获取外设功能。 | EqptOpenSdk(外设SDK) |
| [`getEqpt`](02-sdk/EqptOpenSdk.md#geteqpt) | 获取设备信息。 | EqptOpenSdk(外设SDK) |
| [`getEqptBySite`](02-sdk/EqptOpenSdk.md#geteqptbysite) | 通过站点获取外设信息。 | EqptOpenSdk(外设SDK) |
| [`getEqptBySlotInner`](02-sdk/EqptOpenSdk.md#geteqptbyslotinner) | — | EqptOpenSdk(外设SDK) |
| [`getEqptBySlotCode`](02-sdk/EqptOpenSdk.md#geteqptbyslotcode) | — | EqptOpenSdk(外设SDK) |
| [`releaseByEqptCode`](02-sdk/EqptOpenSdk.md#releasebyeqptcode) | 通过外设编号释放外设。 | EqptOpenSdk(外设SDK) |
| [`findByParam`](02-sdk/LiftOpenSdk.md#findbyparam-2) | 条件查询资源排队信息。 | LiftOpenSdk(电梯SDK) |
| [`getLift`](02-sdk/LiftOpenSdk.md#getlift) | 获取电梯信息。 | LiftOpenSdk(电梯SDK) |
| [`getLiftFloor`](02-sdk/LiftOpenSdk.md#getliftfloor) | 获取电梯楼层。 | LiftOpenSdk(电梯SDK) |
| [`releaseLift`](02-sdk/LiftOpenSdk.md#releaselift) | 释放电梯任务（单部电梯）。 | LiftOpenSdk(电梯SDK) |
| [`releaseLine`](02-sdk/LiftOpenSdk.md#releaseline) | 释放分配的线路（多部电梯）。 | LiftOpenSdk(电梯SDK) |
| [`findLiftList`](02-sdk/LiftOpenSdk.md#findliftlist) | 通过起始地图与终点地图查找线路。 | LiftOpenSdk(电梯SDK) |
| [`getBinStatusByDataLabel`](02-sdk/BinOpenSdk.md#getbinstatusbydatalabel) | 根据扩展字段获取仓位状态。 | BinOpenSdk(仓位SDK) |
| [`updateDataLabelByBin`](02-sdk/BinOpenSdk.md#updatedatalabelbybin) | 更新仓位状态扩展值。 | BinOpenSdk(仓位SDK) |
| [`findByParam`](02-sdk/BinOpenSdk.md#findbyparam-3) | 条件查询仓位。 | BinOpenSdk(仓位SDK) |
| [`getSiteStatusByDataLabel`](02-sdk/SiteOpenSdk.md#getsitestatusbydatalabel) | 根据扩展字段查询站点状态。 | SiteOpenSdk(站点SDK) |
| [`updateDataLabelBySlot`](02-sdk/SiteOpenSdk.md#updatedatalabelbyslot) | 更新站点状态扩展值。 | SiteOpenSdk(站点SDK) |
| [`findByParam`](02-sdk/SiteOpenSdk.md#findbyparam-4) | 条件查询站点。 | SiteOpenSdk(站点SDK) |
| [`getDataLabelBySite`](02-sdk/SiteOpenSdk.md#getdatalabelbysite) | 查询点位上扩展字段信息。 | SiteOpenSdk(站点SDK) |
| [`getSiteCodesByArea`](02-sdk/SiteOpenSdk.md#getsitecodesbyarea) | 获取区域内的所有站点。 | SiteOpenSdk(站点SDK) |
| [`getSlotNoBySite(单参数)`](02-sdk/SiteOpenSdk.md#getslotnobysite-单参数) | 通过站点编号获取存储对象。 | SiteOpenSdk(站点SDK) |
| [`getSlotNoBySite(双参数)`](02-sdk/SiteOpenSdk.md#getslotnobysite-双参数) | 通过站点编号获取存储对象（控制级联）。 | SiteOpenSdk(站点SDK) |
| [`getSlotNoByBin`](02-sdk/SiteOpenSdk.md#getslotnobybin) | 通过仓位编号获取存储对象。 | SiteOpenSdk(站点SDK) |
| [`getSlotNoByTskReport`](02-sdk/SiteOpenSdk.md#getslotnobytskreport) | 获取上一步任务的终点。 | SiteOpenSdk(站点SDK) |
| [`releaseSite`](02-sdk/SiteOpenSdk.md#releasesite) | 释放存储对象。 | SiteOpenSdk(站点SDK) |
| [`getSiteStatus`](02-sdk/SiteOpenSdk.md#getsitestatus) | 站点状态锁定功能。 | SiteOpenSdk(站点SDK) |
| [`getBySiteCode`](02-sdk/SiteOpenSdk.md#getbysitecode) | 通过站点编号获取站点。 | SiteOpenSdk(站点SDK) |
| [`getSlotNo(SlotCategoryEnum)`](02-sdk/SiteOpenSdk.md#getslotno-slotcategoryenum) | 通过站点或仓位获取存储对象。 | SiteOpenSdk(站点SDK) |
| [`getSlotNo(String)`](02-sdk/SiteOpenSdk.md#getslotno-string) | 通过存储对象类型和编号获取存储对象。 | SiteOpenSdk(站点SDK) |
| [`getSlotNo(单字符串)`](02-sdk/SiteOpenSdk.md#getslotno-单字符串) | 通过编号获取存储对象。 | SiteOpenSdk(站点SDK) |
| [`enable`](02-sdk/SiteOpenSdk.md#enable-1) | 启用站点。 | SiteOpenSdk(站点SDK) |
| [`disable`](02-sdk/SiteOpenSdk.md#disable-1) | 禁用站点。 | SiteOpenSdk(站点SDK) |
| [`getSite`](02-sdk/SiteOpenSdk.md#getsite) | 获取站点（仓位则获取仓位所在货架关联的站点）。 | SiteOpenSdk(站点SDK) |
| [`getSiteByBinCode`](02-sdk/SiteOpenSdk.md#getsitebybincode) | 根据仓位号获取站点编号。 | SiteOpenSdk(站点SDK) |
| [`getSlotModel`](02-sdk/SiteOpenSdk.md#getslotmodel) | — | SiteOpenSdk(站点SDK) |
| [`getSlotNoByCodeOrName`](02-sdk/SiteOpenSdk.md#getslotnobycodeorname) | — | SiteOpenSdk(站点SDK) |
| [`findByParam`](02-sdk/SlotLayerOpenSdk.md#findbyparam-5) | 条件查询堆叠信息。 | SlotLayerOpenSdk(存储单元层次SDK) |
| [`getSlotLayerInSite`](02-sdk/SlotLayerOpenSdk.md#getslotlayerinsite) | 查询站点上的堆叠载具信息。 | SlotLayerOpenSdk(存储单元层次SDK) |
| [`findByParam`](02-sdk/StackLineOpenSdk.md#findbyparam-6) | 条件查询巷道行信息。 | StackLineOpenSdk(巷道行SDK) |
| [`findByParam`](02-sdk/StackOpenSdk.md#findbyparam-7) | 条件查询巷道信息。 | StackOpenSdk(巷道SDK) |
| [`getRouterByBin`](02-sdk/RouterInfoOpenSdk.md#getrouterbybin) | 通过仓位编号或者仓位名称查询关联线路数据。 | RouterInfoOpenSdk(路径SDK) |
| [`findNextRoute`](02-sdk/RouterInfoOpenSdk.md#findnextroute) | 从路径中获取终点位置信息。(查找不到会抛异常) | RouterInfoOpenSdk(路径SDK) |
| [`findPreRoute`](02-sdk/RouterInfoOpenSdk.md#findpreroute) | 从路径中获取起点位置信息。(查找不到会抛异常) | RouterInfoOpenSdk(路径SDK) |
| [`findNextRouteNoError`](02-sdk/RouterInfoOpenSdk.md#findnextroutenoerror) | 从路径中获取终点位置信息。(查找不到返回null) | RouterInfoOpenSdk(路径SDK) |
| [`findPreRouteNoError`](02-sdk/RouterInfoOpenSdk.md#findpreroutenoerror) | 从路径中获取起点位置信息。(查找不到返回null) | RouterInfoOpenSdk(路径SDK) |
| [`findByEnd`](02-sdk/RouterInfoOpenSdk.md#findbyend) | 查找目标站点的缓存路径。 | RouterInfoOpenSdk(路径SDK) |
| [`findByParam`](02-sdk/CarrierTaskOpenSdk.md#findbyparam-8) | 条件查询搬运对象任务。 | CarrierTaskOpenSdk(载具任务SDK) |
| [`findByParam`](02-sdk/CrossMapTaskOpenSdk.md#findbyparam-9) | 条件查询跨地图任务。 | CrossMapTaskOpenSdk(跨地图任务SDK) |
| [`findByParam`](02-sdk/SubTaskOpenSdk.md#findbyparam-10) | 条件查询子任务。 | SubTaskOpenSdk(子任务SDK) |
| [`getStatusBySubTaskCode`](02-sdk/SubTaskOpenSdk.md#getstatusbysubtaskcode) | 查询子任务对应任务阶段。 | SubTaskOpenSdk(子任务SDK) |
| [`getSubTask`](02-sdk/SubTaskOpenSdk.md#getsubtask) | 通过子任务编号获取子任务。 | SubTaskOpenSdk(子任务SDK) |
| [`getTransportTask`](02-sdk/SubTaskOpenSdk.md#gettransporttask) | 获取搬运任务。 | SubTaskOpenSdk(子任务SDK) |
| [`getMoveTask`](02-sdk/SubTaskOpenSdk.md#getmovetask) | 获取小车移动任务。 | SubTaskOpenSdk(子任务SDK) |
| [`cancelSubTask`](02-sdk/SubTaskOpenSdk.md#cancelsubtask) | 取消子任务。 | SubTaskOpenSdk(子任务SDK) |
| [`reExecSubTask`](02-sdk/SubTaskOpenSdk.md#reexecsubtask) | 重发子任务。 | SubTaskOpenSdk(子任务SDK) |
| [`getDetectTask`](02-sdk/SubTaskOpenSdk.md#getdetecttask) | 获取探测任务。 | SubTaskOpenSdk(子任务SDK) |
| [`getChargeTask`](02-sdk/SubTaskOpenSdk.md#getchargetask) | 获取充电任务。 | SubTaskOpenSdk(子任务SDK) |
| [`updateSubTaskEndSlot`](02-sdk/SubTaskOpenSdk.md#updatesubtaskendslot) | 更新子任务终点 | SubTaskOpenSdk(子任务SDK) |
| [`updateTaskToRcs`](02-sdk/SubTaskOpenSdk.md#updatetasktorcs) | — | SubTaskOpenSdk(子任务SDK) |
| [`getLatestSubTaskCode`](02-sdk/SubTaskOpenSdk.md#getlatestsubtaskcode) | 获取最新子任务。 | SubTaskOpenSdk(子任务SDK) |
| [`getActuatorTask`](02-sdk/SubTaskOpenSdk.md#getactuatortask) | 获取执行机构动作任务。 | SubTaskOpenSdk(子任务SDK) |
| [`getAmrScriptControlTask`](02-sdk/SubTaskOpenSdk.md#getamrscriptcontroltask) | — | SubTaskOpenSdk(子任务SDK) |
| [`getChangeMapTask`](02-sdk/SubTaskOpenSdk.md#getchangemaptask) | 获取切换地图任务。 | SubTaskOpenSdk(子任务SDK) |
| [`softCancelSubTask(单参数)`](02-sdk/SubTaskOpenSdk.md#softcancelsubtask-单参数) | 软取消结束子任务。 | SubTaskOpenSdk(子任务SDK) |
| [`softCancelSubTask(双参数)`](02-sdk/SubTaskOpenSdk.md#softcancelsubtask-双参数) | 软取消子任务，是否强制不生成回库任务。 | SubTaskOpenSdk(子任务SDK) |
| [`softCancelSubTaskSystemAuto(双参数)`](02-sdk/SubTaskOpenSdk.md#softcancelsubtasksystemauto-双参数) | 系统自动软取消子任务。 | SubTaskOpenSdk(子任务SDK) |
| [`softCancelSubTaskSystemAuto(三参数)`](02-sdk/SubTaskOpenSdk.md#softcancelsubtasksystemauto-三参数) | 系统自动软取消子任务（带原因）。 | SubTaskOpenSdk(子任务SDK) |
| [`softCancelSubTaskByTaskChain`](02-sdk/SubTaskOpenSdk.md#softcancelsubtaskbytaskchain) | 按任务链软取消子任务。 | SubTaskOpenSdk(子任务SDK) |
| [`checkNextTask`](02-sdk/SubTaskOpenSdk.md#checknexttask) | 检验同货架同终点是否存在下一个顺序出库任务，如果存在则强制结束 | SubTaskOpenSdk(子任务SDK) |
| [`getTaskChain`](02-sdk/TaskChainOpenSdk.md#gettaskchain) | 获取任务链。 | TaskChainOpenSdk(任务链SDK) |
| [`getTaskChainByDataLabel`](02-sdk/TaskChainOpenSdk.md#gettaskchainbydatalabel) | 根据扩展值获取任务链。 | TaskChainOpenSdk(任务链SDK) |
| [`updateDataLabelByTaskChain`](02-sdk/TaskChainOpenSdk.md#updatedatalabelbytaskchain) | 更新任务链扩展值。 | TaskChainOpenSdk(任务链SDK) |
| [`findByParam`](02-sdk/TaskChainOpenSdk.md#findbyparam-11) | 条件查询任务链。 | TaskChainOpenSdk(任务链SDK) |
| [`getTaskChainInner`](02-sdk/TaskChainOpenSdk.md#gettaskchaininner) | 获取任务链内部对象。 | TaskChainOpenSdk(任务链SDK) |
| [`cancelTaskForce`](02-sdk/TaskChainOpenSdk.md#canceltaskforce) | 强制取消任务单。 | TaskChainOpenSdk(任务链SDK) |
| [`cancel`](02-sdk/TaskChainOpenSdk.md#cancel-1) | 取消任务单（兼容流程里的取消）。 | TaskChainOpenSdk(任务链SDK) |
| [`getResourceByChainCode`](02-sdk/ResourceApplyOpenSdk.md#getresourcebychaincode) | 根据任务链编号获取资源排队。 | ResourceApplyOpenSdk(资源申请SDK) |
| [`getResourceByDataLabel`](02-sdk/ResourceApplyOpenSdk.md#getresourcebydatalabel) | 根据扩展字段获取资源排队。 | ResourceApplyOpenSdk(资源申请SDK) |
| [`updateApplyValue`](02-sdk/ResourceApplyOpenSdk.md#updateapplyvalue) | 根据扩展字段或任务链编号更新applyValue。 | ResourceApplyOpenSdk(资源申请SDK) |
| [`updateDataLabelByTaskChainCode`](02-sdk/ResourceApplyOpenSdk.md#updatedatalabelbytaskchaincode) | 根据任务链编号更新dataLabel。 | ResourceApplyOpenSdk(资源申请SDK) |
| [`findByParam`](02-sdk/ResourceApplyOpenSdk.md#findbyparam-12) | 条件查询资源排队信息。 | ResourceApplyOpenSdk(资源申请SDK) |
| [`findByParam`](02-sdk/MsgRcvOpenSdk.md#findbyparam-13) | 条件查询接收RCS消息。 | MsgRcvOpenSdk(接收RCS消息SDK) |
| [`findByParam`](02-sdk/MsgRcvThirdOpenSdk.md#findbyparam-14) | 条件查询接收其他消息。 | MsgRcvThirdOpenSdk(接收其他消息SDK) |
| [`findByParam`](02-sdk/MsgSendOpenSdk.md#findbyparam-15) | 条件查询发送RCS消息。 | MsgSendOpenSdk(发送RCS消息SDK) |
| [`findByParam`](02-sdk/MsgSendThirdOpenSdk.md#findbyparam-16) | 条件查询发送其他消息。 | MsgSendThirdOpenSdk(发送其他消息SDK) |
| [`report`](02-sdk/MessageReportOpenSdk.md#report) | 上报消息给第三方。 | MessageReportOpenSdk(消息上报SDK) |

## 3. 通信（`03-communication/`）

| 条目 | 说明 | 所属分类 |
| --- | --- | --- |
| [`invokeRcs(基础)`](03-communication/OpenSdkRcsCommMgr.md#invokercs-基础) | 向RCS发送消息。 | OpenSdkRcsCommMgr(RCS通信) |
| [`invokeRcs(带traceId)`](03-communication/OpenSdkRcsCommMgr.md#invokercs-带traceid) | — | OpenSdkRcsCommMgr(RCS通信) |
| [`invokeRcs(指定服务)`](03-communication/OpenSdkRcsCommMgr.md#invokercs-指定服务) | — | OpenSdkRcsCommMgr(RCS通信) |
| [`sendMsg(指定服务对象)`](03-communication/OpenSdkWcsCommMgr.md#sendmsg-指定服务对象) | — | OpenSdkWcsCommMgr(WCS通信) |
| [`sendMsg(服务编号)`](03-communication/OpenSdkWcsCommMgr.md#sendmsg-服务编号) | — | OpenSdkWcsCommMgr(WCS通信) |

## 4. 数据库查询（`04-database/`）

| 条目 | 说明 | 所属分类 |
| --- | --- | --- |
| [`findByParam`](04-database/OpenSdkAlarmLogMinService.md#findbyparam-17) | 条件查询告警日志。 | OpenSdkAlarmLogMinService(告警日志操作表) |
| [`findByParam`](04-database/OpenSdkAlarmTypeService.md#findbyparam-18) | 条件查询告警类型。 | OpenSdkAlarmTypeService(告警类型表) |
| [`get`](04-database/OpenSdkAlarmTypeService.md#get) | 根据ID获取告警类型。 | OpenSdkAlarmTypeService(告警类型表) |
| [`findByParam`](04-database/OpenSdkAmrService.md#findbyparam-19) | 条件查询AMR。 | OpenSdkAmrService(AMR配置表) |
| [`get`](04-database/OpenSdkAmrService.md#get-1) | 根据编号获取AMR。 | OpenSdkAmrService(AMR配置表) |
| [`findAll`](04-database/OpenSdkAmrService.md#findall) | 查询所有AMR。 | OpenSdkAmrService(AMR配置表) |
| [`findByParam`](04-database/OpenSdkAmrStatusService.md#findbyparam-20) | 条件查询AMR状态。 | OpenSdkAmrStatusService(AMR状态表) |
| [`get`](04-database/OpenSdkAmrStatusService.md#get-2) | 根据ID获取AMR状态。 | OpenSdkAmrStatusService(AMR状态表) |
| [`findByParam`](04-database/OpenSdkAmrTypeService.md#findbyparam-21) | 条件查询车型。 | OpenSdkAmrTypeService(AMR类型表) |
| [`get`](04-database/OpenSdkAmrTypeService.md#get-3) | 根据编号获取车型。 | OpenSdkAmrTypeService(AMR类型表) |
| [`findByParam`](04-database/OpenSdkAreaService.md#findbyparam-22) | 条件查询区域。 | OpenSdkAreaService(区域表) |
| [`get`](04-database/OpenSdkAreaService.md#get-4) | 根据编号获取区域。 | OpenSdkAreaService(区域表) |
| [`findByParam`](04-database/OpenSdkBeeperItemService.md#findbyparam-23) | 条件查询蜂鸣器项。 | OpenSdkBeeperItemService(呼叫器按钮配置表) |
| [`get`](04-database/OpenSdkBeeperItemService.md#get-5) | 根据编号获取蜂鸣器项。 | OpenSdkBeeperItemService(呼叫器按钮配置表) |
| [`findByParam`](04-database/OpenSdkBeeperService.md#findbyparam-24) | 条件查询蜂鸣器。 | OpenSdkBeeperService(呼叫器信息表) |
| [`get`](04-database/OpenSdkBeeperService.md#get-6) | 根据编号获取蜂鸣器。 | OpenSdkBeeperService(呼叫器信息表) |
| [`findByParam`](04-database/OpenSdkBinRelationService.md#findbyparam-25) | 条件查询仓位关联。 | OpenSdkBinRelationService(仓位关联关系表) |
| [`findByParam`](04-database/OpenSdkBinService.md#findbyparam-26) | 条件查询仓位。 | OpenSdkBinService(仓位表) |
| [`get`](04-database/OpenSdkBinService.md#get-7) | 根据编号获取仓位。 | OpenSdkBinService(仓位表) |
| [`findByParam`](04-database/OpenSdkBinTypeService.md#findbyparam-27) | 条件查询仓位类型。 | OpenSdkBinTypeService(仓位类型表) |
| [`get`](04-database/OpenSdkBinTypeService.md#get-8) | 根据编号获取仓位类型。 | OpenSdkBinTypeService(仓位类型表) |
| [`findByParam`](04-database/OpenSdkCarrierService.md#findbyparam-28) | 条件查询载具。 | OpenSdkCarrierService(载具表) |
| [`get`](04-database/OpenSdkCarrierService.md#get-9) | 根据编号获取载具。 | OpenSdkCarrierService(载具表) |
| [`findByParam`](04-database/OpenSdkCarrierTypeInfoService.md#findbyparam-29) | 条件查询载具类型信息。 | OpenSdkCarrierTypeInfoService(载具类型参数表) |
| [`get`](04-database/OpenSdkCarrierTypeInfoService.md#get-10) | 根据ID获取载具类型信息。 | OpenSdkCarrierTypeInfoService(载具类型参数表) |
| [`findByParam`](04-database/OpenSdkCarrierTypeService.md#findbyparam-30) | 条件查询载具类型。 | OpenSdkCarrierTypeService(载具类型表) |
| [`get`](04-database/OpenSdkCarrierTypeService.md#get-11) | 根据编号获取载具类型。 | OpenSdkCarrierTypeService(载具类型表) |
| [`findAll`](04-database/OpenSdkCarrierTypeService.md#findall-1) | 查询所有载具类型。 | OpenSdkCarrierTypeService(载具类型表) |
| [`findByParam`](04-database/OpenSdkChannelService.md#findbyparam-31) | 条件查询通道。 | OpenSdkChannelService(通道表) |
| [`get`](04-database/OpenSdkChannelService.md#get-12) | 根据编号获取通道。 | OpenSdkChannelService(通道表) |
| [`findByParam`](04-database/OpenSdkChargeStrategyService.md#findbyparam-32) | 条件查询充电策略。 | OpenSdkChargeStrategyService(AMR充电策略表) |
| [`get`](04-database/OpenSdkChargeStrategyService.md#get-13) | 根据编号获取充电策略。 | OpenSdkChargeStrategyService(AMR充电策略表) |
| [`findByParam`](04-database/OpenSdkElcMapService.md#findbyparam-33) | 条件查询地图。 | OpenSdkElcMapService(地图信息表) |
| [`get`](04-database/OpenSdkElcMapService.md#get-14) | 根据编号获取地图。 | OpenSdkElcMapService(地图信息表) |
| [`findWithOutXml`](04-database/OpenSdkElcMapService.md#findwithoutxml) | 查询地图（不含XML）。 | OpenSdkElcMapService(地图信息表) |
| [`findAll`](04-database/OpenSdkElcMapService.md#findall-2) | 查询所有地图。 | OpenSdkElcMapService(地图信息表) |
| [`findByParam`](04-database/OpenSdkEqpInfoService.md#findbyparam-34) | 条件查询设备信息。 | OpenSdkEqpInfoService(外设配置表) |
| [`get`](04-database/OpenSdkEqpInfoService.md#get-15) | 根据编号获取设备信息。 | OpenSdkEqpInfoService(外设配置表) |
| [`getByEqpCodeOrName`](04-database/OpenSdkEqpInfoService.md#getbyeqpcodeorname) | 根据编号或名称获取设备信息。 | OpenSdkEqpInfoService(外设配置表) |
| [`findByParam`](04-database/OpenSdkFieldExtService.md#findbyparam-35) | 条件查询扩展字段。 | OpenSdkFieldExtService(扩展字段对象表) |
| [`get`](04-database/OpenSdkFieldExtService.md#get-16) | 根据编号获取扩展字段。 | OpenSdkFieldExtService(扩展字段对象表) |
| [`findByParam`](04-database/OpenSdkFieldExtValueService.md#findbyparam-36) | 条件查询扩展字段值。 | OpenSdkFieldExtValueService(扩展字段数据表) |
| [`get`](04-database/OpenSdkFieldExtValueService.md#get-17) | 根据ID获取扩展字段值。 | OpenSdkFieldExtValueService(扩展字段数据表) |
| [`findFieldExtValue`](04-database/OpenSdkFieldExtValueService.md#findfieldextvalue) | 根据keyId、字段名、表名查询。 | OpenSdkFieldExtValueService(扩展字段数据表) |
| [`findByParam`](04-database/OpenSdkLabelRelationService.md#findbyparam-37) | 条件查询标签关联。 | OpenSdkLabelRelationService(标签关系表) |
| [`get`](04-database/OpenSdkLabelRelationService.md#get-18) | 根据编号获取标签关联。 | OpenSdkLabelRelationService(标签关系表) |
| [`findByParam`](04-database/OpenSdkLabelService.md#findbyparam-38) | 条件查询标签。 | OpenSdkLabelService(标签表) |
| [`get`](04-database/OpenSdkLabelService.md#get-19) | 根据编号获取标签。 | OpenSdkLabelService(标签表) |
| [`findByParam`](04-database/OpenSdkLiftFloorService.md#findbyparam-39) | 条件查询电梯楼层。 | OpenSdkLiftFloorService(电梯楼层详情表) |
| [`get`](04-database/OpenSdkLiftFloorService.md#get-20) | 根据ID获取电梯楼层。 | OpenSdkLiftFloorService(电梯楼层详情表) |
| [`findByParam`](04-database/OpenSdkLiftService.md#findbyparam-40) | 条件查询电梯。 | OpenSdkLiftService(电梯表) |
| [`get`](04-database/OpenSdkLiftService.md#get-21) | 根据编号获取电梯。 | OpenSdkLiftService(电梯表) |
| [`findByParam`](04-database/OpenSdkLiftWaitSiteService.md#findbyparam-41) | 条件查询电梯等待点。 | OpenSdkLiftWaitSiteService(电梯等待点详情表) |
| [`findById`](04-database/OpenSdkLiftWaitSiteService.md#findbyid) | 根据ID获取电梯等待点。 | OpenSdkLiftWaitSiteService(电梯等待点详情表) |
| [`findByParam`](04-database/OpenSdkRackService.md#findbyparam-42) | 条件查询存储架。 | OpenSdkRackService(存储架表) |
| [`get`](04-database/OpenSdkRackService.md#get-22) | 根据编号获取存储架。 | OpenSdkRackService(存储架表) |
| [`findByParam`](04-database/OpenSdkResourceRelationService.md#findbyparam-43) | 条件查询资源关联。 | OpenSdkResourceRelationService(资源关联关系表) |
| [`findByParam`](04-database/OpenSdkRouteInfoService.md#findbyparam-44) | 条件查询路径信息。 | OpenSdkRouteInfoService(路径信息表) |
| [`saveAll`](04-database/OpenSdkRouteInfoService.md#saveall) | 批量保存路径信息。 | OpenSdkRouteInfoService(路径信息表) |
| [`findByParam`](04-database/OpenSdkServerService.md#findbyparam-45) | 条件查询服务。 | OpenSdkServerService(服务配置表) |
| [`findAllServerWithAesKey`](04-database/OpenSdkServerService.md#findallserverwithaeskey) | 查询所有服务含AES密钥。 | OpenSdkServerService(服务配置表) |
| [`get`](04-database/OpenSdkServerService.md#get-23) | 根据编号获取服务。 | OpenSdkServerService(服务配置表) |
| [`findByParam`](04-database/OpenSdkSiteService.md#findbyparam-46) | 条件查询站点。 | OpenSdkSiteService(站点表) |
| [`get`](04-database/OpenSdkSiteService.md#get-24) | 根据UUID获取站点。 | OpenSdkSiteService(站点表) |
| [`getSiteByCoordinate`](04-database/OpenSdkSiteService.md#getsitebycoordinate) | 根据坐标获取站点。 | OpenSdkSiteService(站点表) |
| [`getSitesByCoordinates`](04-database/OpenSdkSiteService.md#getsitesbycoordinates) | 根据坐标列表获取站点列表。 | OpenSdkSiteService(站点表) |
| [`getByCode`](04-database/OpenSdkSiteService.md#getbycode) | 根据站点编号获取站点。 | OpenSdkSiteService(站点表) |
| [`findByParam`](04-database/OpenSdkSlamMapService.md#findbyparam-47) | 条件查询SLAM地图。 | OpenSdkSlamMapService(SLAM地图信息表) |
| [`get`](04-database/OpenSdkSlamMapService.md#get-25) | 根据ID获取SLAM地图。 | OpenSdkSlamMapService(SLAM地图信息表) |
| [`findByParam`](04-database/OpenSdkStackDetailService.md#findbyparam-48) | 条件查询巷道详情。 | OpenSdkStackDetailService(巷道结构详情表) |
| [`get`](04-database/OpenSdkStackDetailService.md#get-26) | 根据站点编号获取巷道详情。 | OpenSdkStackDetailService(巷道结构详情表) |
| [`findByParam`](04-database/OpenSdkStackService.md#findbyparam-49) | 条件查询巷道。 | OpenSdkStackService(巷道表) |
| [`get`](04-database/OpenSdkStackService.md#get-27) | 根据编号获取巷道。 | OpenSdkStackService(巷道表) |
| [`findByParam`](04-database/OpenSdkAmrBusinessStatusService.md#findbyparam-50) | 条件查询AMR业务状态。 | OpenSdkAmrBusinessStatusService(AMR业务状态表) |
| [`get`](04-database/OpenSdkAmrBusinessStatusService.md#get-28) | 根据编号获取AMR业务状态。 | OpenSdkAmrBusinessStatusService(AMR业务状态表) |
| [`findByParam`](04-database/OpenSdkBinStatusService.md#findbyparam-51) | 条件查询仓位状态。 | OpenSdkBinStatusService(仓位状态表) |
| [`get`](04-database/OpenSdkBinStatusService.md#get-29) | 根据编号获取仓位状态。 | OpenSdkBinStatusService(仓位状态表) |
| [`findByModelPage`](04-database/OpenSdkBinStatusService.md#findbymodelpage) | 分页查询仓位状态。 | OpenSdkBinStatusService(仓位状态表) |
| [`findByParam`](04-database/OpenSdkCarrierStatusService.md#findbyparam-52) | 条件查询载具状态。 | OpenSdkCarrierStatusService(载具状态表) |
| [`get`](04-database/OpenSdkCarrierStatusService.md#get-30) | 根据编号获取载具状态。 | OpenSdkCarrierStatusService(载具状态表) |
| [`findByMapCodes`](04-database/OpenSdkCarrierStatusService.md#findbymapcodes) | 根据地图编号集合查询载具状态。 | OpenSdkCarrierStatusService(载具状态表) |
| [`findByParam`](04-database/OpenSdkLiftFloorStatusService.md#findbyparam-53) | 条件查询电梯楼层状态。 | OpenSdkLiftFloorStatusService(电梯楼层状态表) |
| [`get`](04-database/OpenSdkLiftFloorStatusService.md#get-31) | 根据ID获取电梯楼层状态。 | OpenSdkLiftFloorStatusService(电梯楼层状态表) |
| [`getByFloor`](04-database/OpenSdkLiftFloorStatusService.md#getbyfloor) | 根据电梯编号和楼层查询。 | OpenSdkLiftFloorStatusService(电梯楼层状态表) |
| [`findByParam`](04-database/OpenSdkMsgRcvService.md#findbyparam-54) | 条件查询接收RCS消息。 | OpenSdkMsgRcvService(接收RCS消息处理表) |
| [`get`](04-database/OpenSdkMsgRcvService.md#get-32) | 根据编号获取接收消息。 | OpenSdkMsgRcvService(接收RCS消息处理表) |
| [`findByParam`](04-database/OpenSdkMsgRcvThirdService.md#findbyparam-55) | 条件查询接收第三方消息。 | OpenSdkMsgRcvThirdService(接收其他消息处理表) |
| [`get`](04-database/OpenSdkMsgRcvThirdService.md#get-33) | 根据编号获取接收第三方消息。 | OpenSdkMsgRcvThirdService(接收其他消息处理表) |
| [`findByParam`](04-database/OpenSdkMsgSendService.md#findbyparam-56) | 条件查询发送RCS消息。 | OpenSdkMsgSendService(发送RCS消息处理表) |
| [`get`](04-database/OpenSdkMsgSendService.md#get-34) | 根据编号获取发送消息。 | OpenSdkMsgSendService(发送RCS消息处理表) |
| [`findByParam`](04-database/OpenSdkMsgSendThirdService.md#findbyparam-57) | 条件查询发送第三方消息。 | OpenSdkMsgSendThirdService(发送其他消息处理表) |
| [`get`](04-database/OpenSdkMsgSendThirdService.md#get-35) | 根据编号获取发送第三方消息。 | OpenSdkMsgSendThirdService(发送其他消息处理表) |
| [`findByParam`](04-database/OpenSdkResourceApplyService.md#findbyparam-58) | 条件查询资源申请。 | OpenSdkResourceApplyService(资源申请表) |
| [`get`](04-database/OpenSdkResourceApplyService.md#get-36) | 根据编号获取资源申请。 | OpenSdkResourceApplyService(资源申请表) |
| [`findByParam`](04-database/OpenSdkResourceReleaseService.md#findbyparam-59) | 条件查询资源释放。 | OpenSdkResourceReleaseService(资源释放表表) |
| [`get`](04-database/OpenSdkResourceReleaseService.md#get-37) | 根据编号获取资源释放。 | OpenSdkResourceReleaseService(资源释放表表) |
| [`findByParam`](04-database/OpenSdkSiteStatusService.md#findbyparam-60) | 条件查询站点状态。 | OpenSdkSiteStatusService(站点状态表) |
| [`findHasCarrierSiteStatus`](04-database/OpenSdkSiteStatusService.md#findhascarriersitestatus) | 查询有载具的站点状态。 | OpenSdkSiteStatusService(站点状态表) |
| [`get`](04-database/OpenSdkSiteStatusService.md#get-38) | 根据编号获取站点状态。 | OpenSdkSiteStatusService(站点状态表) |
| [`findEmptySiteStatus`](04-database/OpenSdkSiteStatusService.md#findemptysitestatus) | 查询空的站点状态。 | OpenSdkSiteStatusService(站点状态表) |
| [`findByParam`](04-database/OpenSdkSlotLayerService.md#findbyparam-61) | 条件查询堆叠层。 | OpenSdkSlotLayerService(存储单元层次表) |
| [`get`](04-database/OpenSdkSlotLayerService.md#get-39) | 根据编号获取堆叠层。 | OpenSdkSlotLayerService(存储单元层次表) |
| [`findByParam`](04-database/OpenSdkStackLineStatusService.md#findbyparam-62) | 条件查询巷道行状态。 | OpenSdkStackLineStatusService(巷道行状态表) |
| [`get`](04-database/OpenSdkStackLineStatusService.md#get-40) | 根据站点编号获取巷道行状态。 | OpenSdkStackLineStatusService(巷道行状态表) |
| [`findByParam`](04-database/OpenSdkStackStatusService.md#findbyparam-63) | 条件查询巷道状态。 | OpenSdkStackStatusService(巷道状态表) |
| [`get`](04-database/OpenSdkStackStatusService.md#get-41) | 根据编号获取巷道状态。 | OpenSdkStackStatusService(巷道状态表) |
| [`findByParam`](04-database/OpenSdkSubTaskService.md#findbyparam-64) | 条件查询子任务。 | OpenSdkSubTaskService(子任务表) |
| [`get`](04-database/OpenSdkSubTaskService.md#get-42) | 根据编号获取子任务。 | OpenSdkSubTaskService(子任务表) |
| [`findByParam`](04-database/OpenSdkTaskChainService.md#findbyparam-65) | 条件查询任务链。 | OpenSdkTaskChainService(任务链表) |
| [`get`](04-database/OpenSdkTaskChainService.md#get-43) | 根据编号获取任务链。 | OpenSdkTaskChainService(任务链表) |

## 5. 工具类（`05-utils/`）

| 条目 | 说明 | 所属分类 |
| --- | --- | --- |
| [`getLangType`](05-utils/OpenSdkLocaleContext.md#getlangtype) | 获取当前语言类型。 | OpenSdkLocaleContext(语言上下文解析工具) |
| [`内部枚举`](05-utils/OpenSdkDateUtil.md#内部枚举) | 两种时间格式枚举，用于调用该时间转化工具 | OpenSdkDateUtil(时间转换工具) |
| [`OpenSdkDateUtil.F_DATA_FORMAT`](05-utils/OpenSdkDateUtil.md#opensdkdateutil-f-data-format) | 表: # / 枚举 / 格式 | OpenSdkDateUtil(时间转换工具) |
| [`OpenSdkDateUtil.DATE_FORMAT`](05-utils/OpenSdkDateUtil.md#opensdkdateutil-date-format) | 表: # / 枚举 / 格式 | OpenSdkDateUtil(时间转换工具) |
| [`formatISODateString`](05-utils/OpenSdkDateUtil.md#formatisodatestring) | 格式化为ISO日期字符串。 | OpenSdkDateUtil(时间转换工具) |
| [`formatISODate`](05-utils/OpenSdkDateUtil.md#formatisodate) | 解析ISO日期字符串。 | OpenSdkDateUtil(时间转换工具) |
| [`formatDateStringToUTC`](05-utils/OpenSdkDateUtil.md#formatdatestringtoutc) | 日期字符串转UTC。 | OpenSdkDateUtil(时间转换工具) |
| [`formatDateStringToTimeZone`](05-utils/OpenSdkDateUtil.md#formatdatestringtotimezone) | 日期字符串转指定时区。 | OpenSdkDateUtil(时间转换工具) |
| [`utcToDate`](05-utils/OpenSdkDateUtil.md#utctodate) | UTC字符串转Date。 | OpenSdkDateUtil(时间转换工具) |
| [`offsetDateTime2String`](05-utils/OpenSdkDateUtil.md#offsetdatetime2string) | OffsetDateTime转字符串。 | OpenSdkDateUtil(时间转换工具) |
| [`currentDate2String`](05-utils/OpenSdkDateUtil.md#currentdate2string) | 当前时间转字符串。 | OpenSdkDateUtil(时间转换工具) |
| [`date2String`](05-utils/OpenSdkDateUtil.md#date2string) | Date转字符串。 | OpenSdkDateUtil(时间转换工具) |
| [`toDate`](05-utils/OpenSdkDateUtil.md#todate) | 字符串转Date。 | OpenSdkDateUtil(时间转换工具) |
| [`相关对象`](05-utils/OpenSdkDictHelper.md#相关对象) | — | OpenSdkDictHelper(数据字典工具) |
| [`OpenSdkDictEntryNotifyDTO`](05-utils/OpenSdkDictHelper.md#opensdkdictentrynotifydto) | 基线类：robot.glory.framework.sdk.unify.model.DictEntryNotifyDTO | OpenSdkDictHelper(数据字典工具) |
| [`OpenSdkDictNodeNotifyDTO`](05-utils/OpenSdkDictHelper.md#opensdkdictnodenotifydto) | 基线类：robot.glory.framework.sdk.unify.model.DictNodeNotifyDTO | OpenSdkDictHelper(数据字典工具) |
| [`listByNode`](05-utils/OpenSdkDictHelper.md#listbynode) | 根据节点编号查询字典条目。 | OpenSdkDictHelper(数据字典工具) |
| [`get`](05-utils/OpenSdkDictHelper.md#get-44) | 根据字典编号查询字典条目。 | OpenSdkDictHelper(数据字典工具) |
| [`listChildNodes`](05-utils/OpenSdkDictHelper.md#listchildnodes) | 查询子节点列表。 | OpenSdkDictHelper(数据字典工具) |
| [`listByParentNode(单参数)`](05-utils/OpenSdkDictHelper.md#listbyparentnode-单参数) | 根据父节点编号查询。 | OpenSdkDictHelper(数据字典工具) |
| [`listByParentNode(双参数)`](05-utils/OpenSdkDictHelper.md#listbyparentnode-双参数) | 根据父节点编号和语言查询。 | OpenSdkDictHelper(数据字典工具) |
| [`相关对象`](05-utils/OpenSdkExcelUtils.md#相关对象-1) | — | OpenSdkExcelUtils(Excel工具) |
| [`OpenSdkColumnName`](05-utils/OpenSdkExcelUtils.md#opensdkcolumnname) | 基线类：robot.glory.framework.core.excel.ColumnName | OpenSdkExcelUtils(Excel工具) |
| [`OpenSdkExcelHead`](05-utils/OpenSdkExcelUtils.md#opensdkexcelhead) | 基线类：robot.glory.framework.core.excel.ExcelHead | OpenSdkExcelUtils(Excel工具) |
| [`exportExcel`](05-utils/OpenSdkExcelUtils.md#exportexcel) | 导出Excel。 | OpenSdkExcelUtils(Excel工具) |
| [`getHeadList`](05-utils/OpenSdkExcelUtils.md#getheadlist) | 获取Excel表头列表。 | OpenSdkExcelUtils(Excel工具) |
| [`write`](05-utils/OpenSdkExcelUtils.md#write) | 写入Excel数据。 | OpenSdkExcelUtils(Excel工具) |
| [`jsonToList`](05-utils/OpenSdkJsonUtil.md#jsontolist) | JSON转List。 | OpenSdkJsonUtil(Json工具) |
| [`toJson`](05-utils/OpenSdkJsonUtil.md#tojson) | 对象转JSON。 | OpenSdkJsonUtil(Json工具) |
| [`fromJson`](05-utils/OpenSdkJsonUtil.md#fromjson) | JSON转对象。 | OpenSdkJsonUtil(Json工具) |
| [`toCollection`](05-utils/OpenSdkJsonUtil.md#tocollection) | JSON串转换为Java泛型对象，可以是各种类型，此方法最为强大。用法看测试用例。 | OpenSdkJsonUtil(Json工具) |
| [`toPojo(TypeRef)`](05-utils/OpenSdkJsonUtil.md#topojo-typeref) | JSON串转换为Java泛型对象，可以是各种类型，且泛型可嵌套 | OpenSdkJsonUtil(Json工具) |
| [`toPojo(内外类)`](05-utils/OpenSdkJsonUtil.md#topojo-内外类) | JSON串转换为Java泛型对象，可以是各种类型，且泛型可嵌套 | OpenSdkJsonUtil(Json工具) |
| [`json2map`](05-utils/OpenSdkJsonUtil.md#json2map) | JSON转Map。 | OpenSdkJsonUtil(Json工具) |
| [`xmlToJson`](05-utils/OpenSdkJsonUtil.md#xmltojson) | XML转JSON。 | OpenSdkJsonUtil(Json工具) |
| [`set`](05-utils/OpenSdkRedisCacheUtils.md#set) | 设置缓存。 | OpenSdkRedisCacheUtils(redis缓存工具) |
| [`get(带类型)`](05-utils/OpenSdkRedisCacheUtils.md#get-带类型) | 获取缓存(泛型)。 | OpenSdkRedisCacheUtils(redis缓存工具) |
| [`get`](05-utils/OpenSdkRedisCacheUtils.md#get-45) | 获取缓存。 | OpenSdkRedisCacheUtils(redis缓存工具) |
| [`ttl`](05-utils/OpenSdkRedisCacheUtils.md#ttl) | 获取过期时间。 | OpenSdkRedisCacheUtils(redis缓存工具) |
| [`hasKey`](05-utils/OpenSdkRedisCacheUtils.md#haskey) | 判断key是否存在。 | OpenSdkRedisCacheUtils(redis缓存工具) |
| [`del(单键)`](05-utils/OpenSdkRedisCacheUtils.md#del-单键) | 删除缓存。 | OpenSdkRedisCacheUtils(redis缓存工具) |
| [`del(多键)`](05-utils/OpenSdkRedisCacheUtils.md#del-多键) | 批量删除缓存。 | OpenSdkRedisCacheUtils(redis缓存工具) |
| [`setEx(毫秒)`](05-utils/OpenSdkRedisCacheUtils.md#setex-毫秒) | 设置缓存并指定过期毫秒数。 | OpenSdkRedisCacheUtils(redis缓存工具) |
| [`setNX(无超时)`](05-utils/OpenSdkRedisCacheUtils.md#setnx-无超时) | SETNX。 | OpenSdkRedisCacheUtils(redis缓存工具) |
| [`setNX(带超时)`](05-utils/OpenSdkRedisCacheUtils.md#setnx-带超时) | SETNX（带超时）。 | OpenSdkRedisCacheUtils(redis缓存工具) |
| [`getInt`](05-utils/OpenSdkRedisCacheUtils.md#getint) | 获取整数缓存。 | OpenSdkRedisCacheUtils(redis缓存工具) |
| [`getStr`](05-utils/OpenSdkRedisCacheUtils.md#getstr) | 获取字符串缓存。 | OpenSdkRedisCacheUtils(redis缓存工具) |
| [`increment`](05-utils/OpenSdkRedisCacheUtils.md#increment) | 自增。 | OpenSdkRedisCacheUtils(redis缓存工具) |
| [`decrement`](05-utils/OpenSdkRedisCacheUtils.md#decrement) | 自减。 | OpenSdkRedisCacheUtils(redis缓存工具) |
| [`removeKey`](05-utils/OpenSdkRedisCacheUtils.md#removekey) | 移除本地key缓存。 | OpenSdkRedisCacheUtils(redis缓存工具) |
| [`publishMessage`](05-utils/OpenSdkRedisCacheUtils.md#publishmessage) | 向redis发布消息 | OpenSdkRedisCacheUtils(redis缓存工具) |
| [`tryLock`](05-utils/OpenSdkRedisLockHelper.md#trylock) | 尝试获取锁。 | OpenSdkRedisLockHelper(redis锁工具) |
| [`releaseLock`](05-utils/OpenSdkRedisLockHelper.md#releaselock) | 释放锁。 | OpenSdkRedisLockHelper(redis锁工具) |
| [`相关对象`](05-utils/OpenSdkSysParamHelper.md#相关对象-2) | — | OpenSdkSysParamHelper(系统参数工具) |
| [`OpenSdkSysParamNotifyDTO`](05-utils/OpenSdkSysParamHelper.md#opensdksysparamnotifydto) | 基线类：robot.glory.framework.sdk.unify.model.SysParamNotifyDTO | OpenSdkSysParamHelper(系统参数工具) |
| [`OpenSdkSysParamAddDTO`](05-utils/OpenSdkSysParamHelper.md#opensdksysparamadddto) | 基线类：robot.glory.framework.sdk.unify.model.SysParamAddDTO | OpenSdkSysParamHelper(系统参数工具) |
| [`getValue(带系统)`](05-utils/OpenSdkSysParamHelper.md#getvalue-带系统) | 获取系统参数值。 | OpenSdkSysParamHelper(系统参数工具) |
| [`getValue(不带系统)`](05-utils/OpenSdkSysParamHelper.md#getvalue-不带系统) | 获取系统参数值。 | OpenSdkSysParamHelper(系统参数工具) |
| [`getIntValue(带系统)`](05-utils/OpenSdkSysParamHelper.md#getintvalue-带系统) | 获取整数参数值。 | OpenSdkSysParamHelper(系统参数工具) |
| [`getIntValue(不带系统)`](05-utils/OpenSdkSysParamHelper.md#getintvalue-不带系统) | 获取整数参数值。 | OpenSdkSysParamHelper(系统参数工具) |
| [`getBooleanValue(带系统)`](05-utils/OpenSdkSysParamHelper.md#getbooleanvalue-带系统) | 获取布尔参数值。 | OpenSdkSysParamHelper(系统参数工具) |
| [`getBooleanValue(不带系统)`](05-utils/OpenSdkSysParamHelper.md#getbooleanvalue-不带系统) | 获取布尔参数值。 | OpenSdkSysParamHelper(系统参数工具) |
| [`getParam(带系统)`](05-utils/OpenSdkSysParamHelper.md#getparam-带系统) | 获取系统参数。 | OpenSdkSysParamHelper(系统参数工具) |
| [`getParam(不带系统)`](05-utils/OpenSdkSysParamHelper.md#getparam-不带系统) | 获取系统参数。 | OpenSdkSysParamHelper(系统参数工具) |
| [`modifyParam(带系统)`](05-utils/OpenSdkSysParamHelper.md#modifyparam-带系统) | 修改系统参数。 | OpenSdkSysParamHelper(系统参数工具) |
| [`modifyParam(不带系统)`](05-utils/OpenSdkSysParamHelper.md#modifyparam-不带系统) | 修改系统参数。 | OpenSdkSysParamHelper(系统参数工具) |
| [`addParam`](05-utils/OpenSdkSysParamHelper.md#addparam) | 添加系统参数。 | OpenSdkSysParamHelper(系统参数工具) |
| [`getText`](05-utils/OpenSdkUnifyLocaleHelper.md#gettext) | 获取国际化文本。 | OpenSdkUnifyLocaleHelper(统一构架多语言词条获取工具) |
| [`相关对象`](05-utils/OpenSdkUnifyApplicationHelper.md#相关对象-3) | — | OpenSdkUnifyApplicationHelper(统一构架服务注册工具) |
| [`OpenSdkApplicationDTO`](05-utils/OpenSdkUnifyApplicationHelper.md#opensdkapplicationdto) | 基线类：robot.glory.framework.sdk.unify.model.ApplicationDTO | OpenSdkUnifyApplicationHelper(统一构架服务注册工具) |
| [`OpenSdkApplicationQueryDTO`](05-utils/OpenSdkUnifyApplicationHelper.md#opensdkapplicationquerydto) | 基线类：robot.glory.framework.sdk.unify.model.ApplicationQueryDTO | OpenSdkUnifyApplicationHelper(统一构架服务注册工具) |
| [`listByParam`](05-utils/OpenSdkUnifyApplicationHelper.md#listbyparam) | 条件查询应用。 | OpenSdkUnifyApplicationHelper(统一构架服务注册工具) |
| [`listServers(带系统)`](05-utils/OpenSdkUnifyApplicationHelper.md#listservers-带系统) | 查询系统下的所有服务。 | OpenSdkUnifyApplicationHelper(统一构架服务注册工具) |
| [`listServers`](05-utils/OpenSdkUnifyApplicationHelper.md#listservers) | 查询所有服务。 | OpenSdkUnifyApplicationHelper(统一构架服务注册工具) |
| [`getServerByName(带系统)`](05-utils/OpenSdkUnifyApplicationHelper.md#getserverbyname-带系统) | 根据服务名获取服务。 | OpenSdkUnifyApplicationHelper(统一构架服务注册工具) |
| [`getServerByName`](05-utils/OpenSdkUnifyApplicationHelper.md#getserverbyname) | 根据服务名获取服务。 | OpenSdkUnifyApplicationHelper(统一构架服务注册工具) |
| [`getServerById(带系统)`](05-utils/OpenSdkUnifyApplicationHelper.md#getserverbyid-带系统) | 根据服务ID获取服务。 | OpenSdkUnifyApplicationHelper(统一构架服务注册工具) |
| [`getServerById`](05-utils/OpenSdkUnifyApplicationHelper.md#getserverbyid) | 根据服务ID获取服务。 | OpenSdkUnifyApplicationHelper(统一构架服务注册工具) |
| [`addApplication`](05-utils/OpenSdkUnifyApplicationHelper.md#addapplication) | 添加应用。 | OpenSdkUnifyApplicationHelper(统一构架服务注册工具) |
| [`generateUuid`](05-utils/OpenSdkUuidUtil.md#generateuuid) | 生成UUID。 | OpenSdkUuidUtil(UUID工具) |
| [`generateUuid32`](05-utils/OpenSdkUuidUtil.md#generateuuid32) | 生成32位UUID。 | OpenSdkUuidUtil(UUID工具) |
| [`generateUuid64`](05-utils/OpenSdkUuidUtil.md#generateuuid64) | 生成64位UUID。 | OpenSdkUuidUtil(UUID工具) |
| [`generateUuid128`](05-utils/OpenSdkUuidUtil.md#generateuuid128) | 生成128位UUID。 | OpenSdkUuidUtil(UUID工具) |
| [`相关对象`](05-utils/OpenSdkHttpUtil.md#相关对象-4) | — | OpenSdkHttpUtil(http工具) |
| [`OpenSdkApiMsg`](05-utils/OpenSdkHttpUtil.md#opensdkapimsg) | 基线类：robot.glory.framework.util.param.ApiMsg | OpenSdkHttpUtil(http工具) |
| [`OpenSdkHeaderParam`](05-utils/OpenSdkHttpUtil.md#opensdkheaderparam) | 基线类：robot.glory.framework.util.param.HeaderParam | OpenSdkHttpUtil(http工具) |
| [`responseEntity`](05-utils/OpenSdkHttpUtil.md#responseentity) | 构建响应实体。 | OpenSdkHttpUtil(http工具) |
| [`postEncrypt`](05-utils/OpenSdkHttpUtil.md#postencrypt) | POST加密请求。 | OpenSdkHttpUtil(http工具) |
| [`getCode(OpenSdkResult)`](05-utils/OpenSdkRobotTaskApiUtil.md#getcode-opensdkresult) | 从OpenSdkResult提取code。 | OpenSdkRobotTaskApiUtil(接口结果code转换工具) |
| [`getCode(String)`](05-utils/OpenSdkRobotTaskApiUtil.md#getcode-string) | 从code和errorCode获取最终code。 | OpenSdkRobotTaskApiUtil(接口结果code转换工具) |

## 6. 基线类封装（`06-baseline/`）

| 条目 | 说明 | 所属分类 |
| --- | --- | --- |
| [`OpenSdkCmsConstants`](06-baseline/constants.md#opensdkcmsconstants) | 基线类：robot.glory.cms.constant.CmsConstants | 常量类 |
| [`OpenSdkCmsConstants.ServerTypeCode`](06-baseline/constants.md#opensdkcmsconstants-servertypecode) | 服务器类型 | 常量类 |
| [`OpenSdkCmsConstants.ServerSyncConstants`](06-baseline/constants.md#opensdkcmsconstants-serversyncconstants) | 服务类型需要同步数据的基础常量 | 常量类 |
| [`OpenSdkCmsConstants.ConnectionTestType`](06-baseline/constants.md#opensdkcmsconstants-connectiontesttype) | 连接测试类型 | 常量类 |
| [`OpenSdkCmsConstants.DbType`](06-baseline/constants.md#opensdkcmsconstants-dbtype) | 数据库类型 | 常量类 |
| [`OpenSdkCmsConstants.OracleConnectionType`](06-baseline/constants.md#opensdkcmsconstants-oracleconnectiontype) | Oracle数据库连接类型 | 常量类 |
| [`OpenSdkCmsConstants.RestartType`](06-baseline/constants.md#opensdkcmsconstants-restarttype) | 是否需要重启 | 常量类 |
| [`OpenSdkCmsConstants.AESKey`](06-baseline/constants.md#opensdkcmsconstants-aeskey) | 密钥配置常量 | 常量类 |
| [`OpenSdkCmsConstants.RcsCollectStatus`](06-baseline/constants.md#opensdkcmsconstants-rcscollectstatus) | rcs服务是否开启信息采集 | 常量类 |
| [`OpenSdkCmsConstants.SyncStatus`](06-baseline/constants.md#opensdkcmsconstants-syncstatus) | 数据同步状态 | 常量类 |
| [`OpenSdkCmsConstants.SyncMode`](06-baseline/constants.md#opensdkcmsconstants-syncmode) | 字段2个: RABBIT_MQ, REST | 常量类 |
| [`OpenSdkCmsConstants.OperType`](06-baseline/constants.md#opensdkcmsconstants-opertype) | 操作类型 | 常量类 |
| [`OpenSdkCmsConstants.BeeperConstants`](06-baseline/constants.md#opensdkcmsconstants-beeperconstants) | 字段1个: DEV_PORT | 常量类 |
| [`OpenSdkCmsConstants.CarrierCrossBeamAngel`](06-baseline/constants.md#opensdkcmsconstants-carriercrossbeamangel) | 字段4个: ANGEL_0, ANGEL_N90, ANGEL_180, ANGEL_90 | 常量类 |
| [`OpenSdkCmsConstants.SiteFieldExtName`](06-baseline/constants.md#opensdkcmsconstants-sitefieldextname) | 站点扩展字段名 | 常量类 |
| [`OpenSdkCmsConstants.AmrFieldExtName`](06-baseline/constants.md#opensdkcmsconstants-amrfieldextname) | 字段1个: CTU_MECH_CARRY | 常量类 |
| [`OpenSdkCmsConstants.DefaultServerType`](06-baseline/constants.md#opensdkcmsconstants-defaultservertype) | 历史数据保留数量 | 常量类 |
| [`OpenSdkCmsConstants.RouteInfoType`](06-baseline/constants.md#opensdkcmsconstants-routeinfotype) | 路径类型 | 常量类 |
| [`OpenSdkCmsConstants.MapElementType`](06-baseline/constants.md#opensdkcmsconstants-mapelementtype) | 地图元素类型 | 常量类 |
| [`OpenSdkCmsConstants.DictGlobalLimit`](06-baseline/constants.md#opensdkcmsconstants-dictgloballimit) | 数据字典中配置的全局限制 | 常量类 |
| [`OpenSdkCmsConstants.SysParam`](06-baseline/constants.md#opensdkcmsconstants-sysparam) | 系统参数编号 | 常量类 |
| [`OpenSdkCmsConstants.LICENSE_SALE_ITEM`](06-baseline/constants.md#opensdkcmsconstants-license-sale-item) | 路径类型 | 常量类 |
| [`OpenSdkCmsConstants.CTU_CTRL_AREA_MODE`](06-baseline/constants.md#opensdkcmsconstants-ctu-ctrl-area-mode) | 车数管控区 控制模式：0.最大作业车数，1.最大途径车数；2.两者皆有 | 常量类 |
| [`OpenSdkCmsConstants.CTU_CTRL_AREA_SUBTYPE`](06-baseline/constants.md#opensdkcmsconstants-ctu-ctrl-area-subtype) | 车数管控区 功能：2:车数控制 3:优先作业 4:车数控制、优先作业(兼有) | 常量类 |
| [`OpenSdkCmsConstants.TASK_STATUS`](06-baseline/constants.md#opensdkcmsconstants-task-status) | 热力图任务状态 | 常量类 |
| [`OpenSdkCmsConstants.AMR_DOCKING_DATA_TYPE`](06-baseline/constants.md#opensdkcmsconstants-amr-docking-data-type) | AMR对接数据类型 | 常量类 |
| [`OpenSdkCmsConstants.BIN_CHECK_STATUS`](06-baseline/constants.md#opensdkcmsconstants-bin-check-status) | 仓位校验状态 | 常量类 |
| [`OpenSdkCmsConstants.MAP_ARG_CODE`](06-baseline/constants.md#opensdkcmsconstants-map-arg-code) | 地图参数 | 常量类 |
| [`OpenSdkCmsConstants.ManualMaintain`](06-baseline/constants.md#opensdkcmsconstants-manualmaintain) | 手动维保数据字段节点 | 常量类 |
| [`OpenSdkCmsConstants.ALARM_CLASSIFICATION`](06-baseline/constants.md#opensdkcmsconstants-alarm-classification) | 字段3个: FAULT, JOURNAL, ALARM | 常量类 |
| [`OpenSdkCmsConstants.MapArguments`](06-baseline/constants.md#opensdkcmsconstants-maparguments) | 字段1个: AMRCATEGORY_FOR_AMR_NUM_CTL_AREA | 常量类 |
| [`OpenSdkCmsConstants.STRATEGY_TYPE`](06-baseline/constants.md#opensdkcmsconstants-strategy-type) | 策略类型 | 常量类 |
| [`OpenSdkCmsConstants.NETWORK_ACCESS`](06-baseline/constants.md#opensdkcmsconstants-network-access) | AMR网络接入方式 | 常量类 |
| [`OpenSdkCmsConstants.ROUTE_LABLE`](06-baseline/constants.md#opensdkcmsconstants-route-lable) | routeLable固定类型 | 常量类 |
| [`OpenSdkCmsConstants.MQTT_TOPIC`](06-baseline/constants.md#opensdkcmsconstants-mqtt-topic) | 对应slamMapVersion的dataType常量 * | 常量类 |
| [`OpenSdkCmsConstants.SHUT_DOWN_MODE`](06-baseline/constants.md#opensdkcmsconstants-shut-down-mode) | 关机模式(0-收工后关机,2-立即关机) | 常量类 |
| [`OpenSdkCmsConstants.ShutdownStrategyExecutionResult`](06-baseline/constants.md#opensdkcmsconstants-shutdownstrategyexecutionresult) | 执行结果 | 常量类 |
| [`OpenSdkCmsConstants.SpiType`](06-baseline/constants.md#opensdkcmsconstants-spitype) | 字段16个: POD_EXPORT, POD_IMPORT, BOX_EXPORT, BOX_IMPORT, SITE_EXPORT, SITE_IMPORT, BIN_EXPORT, BIN_IMPORT … | 常量类 |
| [`OpenSdkTasBaseConstants`](06-baseline/constants.md#opensdktasbaseconstants) | 基线类：robot.glory.tas.common.constant.TasBaseConstants | 常量类 |
| [`OpenSdkTasBaseConstants.RCS_MSG_RCV_REQ_TYPE`](06-baseline/constants.md#opensdktasbaseconstants-rcs-msg-rcv-req-type) | RCS上报消息请求类型 | 常量类 |
| [`OpenSdkTasBaseConstants.THIRD_MSG_RCV_REQ_TYPE`](06-baseline/constants.md#opensdktasbaseconstants-third-msg-rcv-req-type) | 第三方上报消息请求类型 | 常量类 |
| [`OpenSdkTasBaseConstants.RCS_MSG_SEND_RSP_TYPE`](06-baseline/constants.md#opensdktasbaseconstants-rcs-msg-send-rsp-type) | 发送RCS消息请求类型 | 常量类 |
| [`OpenSdkTasBaseConstants.DATA_TYPE`](06-baseline/constants.md#opensdktasbaseconstants-data-type) | 数据类型 | 常量类 |
| [`OpenSdkTasBaseConstants.BIND_TYPE`](06-baseline/constants.md#opensdktasbaseconstants-bind-type) | 字段2个: UNBIND, BIND | 常量类 |
| [`OpenSdkTasBaseConstants.ScriptLangType`](06-baseline/constants.md#opensdktasbaseconstants-scriptlangtype) | 字段1个: GROOVY | 常量类 |
| [`OpenSdkTasBaseConstants.ActionType`](06-baseline/constants.md#opensdktasbaseconstants-actiontype) | 字段4个: MOVE, LIFT, TRANSPORT, DOWN | 常量类 |
| [`OpenSdkTasBaseConstants.CancelFromType`](06-baseline/constants.md#opensdktasbaseconstants-cancelfromtype) | 字段2个: SUBTASK, ORDER | 常量类 |
| [`OpenSdkTasBaseConstants.CtuDockTaskStage`](06-baseline/constants.md#opensdktasbaseconstants-ctudocktaskstage) | 字段2个: Take, Put | 常量类 |
| [`OpenSdkTasBaseConstants.ANALYSE`](06-baseline/constants.md#opensdktasbaseconstants-analyse) | 字段5个: CARRIER, SITE, BIN, STACK, LINK | 常量类 |
| [`OpenSdkTasBaseConstants.ExtraValues`](06-baseline/constants.md#opensdktasbaseconstants-extravalues) | 字段2个: ROLL_INFO, MULTI_DST_OPT | 常量类 |
| [`OpenSdkTasBaseConstants.ThirdEqpt`](06-baseline/constants.md#opensdktasbaseconstants-thirdeqpt) | 第三方外设通知路径 | 常量类 |
| [`OpenSdkTasBaseConstants.BusinessNotifyTopic`](06-baseline/constants.md#opensdktasbaseconstants-businessnotifytopic) | 字段7个: AMR_ALARM, TASK_ALARM, CLEAR_CARRIER, ZONE_BANISH, ZONE_HOMING, WORKSTATION_CHECK_CARRIER, ZONE_BLOCK | 常量类 |
| [`OpenSdkTasBaseConstants.ProcessDefinitionType`](06-baseline/constants.md#opensdktasbaseconstants-processdefinitiontype) | 字段4个: SUB_SCENE, SUBPROCESS, TEMPLATE, WMS_TEMPLATE | 常量类 |
| [`OpenSdkTasBaseContext`](06-baseline/constants.md#opensdktasbasecontext) | 基线类：robot.glory.tas.common.constant.TasBaseContext | 常量类 |
| [`OpenSdkAmrCategoryEnum`](06-baseline/enums.md#opensdkamrcategoryenum) | 基线类：robot.glory.cms.constant.AmrCategoryEnum | 枚举类 |
| [`OpenSdkAreaCategoryEnum`](06-baseline/enums.md#opensdkareacategoryenum) | 基线类：robot.glory.tas.module.strategy.enums.AreaCategoryEnum | 枚举类 |
| [`OpenSdkBinCategoryEnum`](06-baseline/enums.md#opensdkbincategoryenum) | 基线类：robot.glory.tas.module.strategy.enums.BinCategoryEnum | 枚举类 |
| [`OpenSdkCancelTypeEnum`](06-baseline/enums.md#opensdkcanceltypeenum) | 基线类：robot.glory.tas.frame.model.task.enums.CancelTypeEnum | 枚举类 |
| [`OpenSdkCarrierCategoryEnum`](06-baseline/enums.md#opensdkcarriercategoryenum) | 基线类：robot.glory.tas.frame.model.item.enums.CarrierCategoryEnum | 枚举类 |
| [`OpenSdkCarrierExecuteStatusEnum`](06-baseline/enums.md#opensdkcarrierexecutestatusenum) | 基线类：robot.glory.tas.module.status.enums.CarrierExecuteStatusEnum | 枚举类 |
| [`OpenSdkContinueTriggerTypeEnum`](06-baseline/enums.md#opensdkcontinuetriggertypeenum) | 基线类：robot.glory.tas.frame.model.task.enums.ContinueTriggerTypeEnum | 枚举类 |
| [`OpenSdkEqptTypeEnum`](06-baseline/enums.md#opensdkeqpttypeenum) | 基线类：robot.glory.tas.frame.model.eqpt.enums.EqptTypeEnum | 枚举类 |
| [`OpenSdkErrorCodeTypeEnum`](06-baseline/enums.md#opensdkerrorcodetypeenum) | 基线类：robot.glory.tas.frame.model.common.enums.ErrorCodeTypeEnum | 枚举类 |
| [`OpenSdkGlobalTermEnum`](06-baseline/enums.md#opensdkglobaltermenum) | 基线类：robot.glory.tas.frame.common.i18n.GlobalTermEnum | 枚举类 |
| [`OpenSdkHeaderEnum`](06-baseline/enums.md#opensdkheaderenum) | 基线类：robot.glory.framework.util.param.HeaderEnum | 枚举类 |
| [`OpenSdkLangTypeEnum`](06-baseline/enums.md#opensdklangtypeenum) | 基线类：robot.glory.framework.locale.enums.LangTypeEnum | 枚举类 |
| [`OpenSdkMsgRcptStatusEnum`](06-baseline/enums.md#opensdkmsgrcptstatusenum) | 基线类：robot.glory.tas.common.enums.MsgRcptStatusEnum | 枚举类 |
| [`OpenSdkPositionTypeEnum`](06-baseline/enums.md#opensdkpositiontypeenum) | 基线类：robot.glory.tas.frame.msg.v3.enums.PositionTypeEnum | 枚举类 |
| [`OpenSdkResourceRelationTypeEnum`](06-baseline/enums.md#opensdkresourcerelationtypeenum) | 基线类：robot.glory.cms.constant.ResourceRelationTypeEnum | 枚举类 |
| [`OpenSdkResourceTypeEnum`](06-baseline/enums.md#opensdkresourcetypeenum) | 基线类：robot.glory.cms.constant.ResourceTypeEnum | 枚举类 |
| [`OpenSdkRouteLabelEnum`](06-baseline/enums.md#opensdkroutelabelenum) | 基线类：robot.glory.tas.module.strategy.enums.RouteLabelEnum | 枚举类 |
| [`OpenSdkRouteTypeEnum`](06-baseline/enums.md#opensdkroutetypeenum) | 基线类：robot.glory.tas.module.strategy.enums.RouteTypeEnum | 枚举类 |
| [`OpenSdkSiteLockEnum`](06-baseline/enums.md#opensdksitelockenum) | 基线类：robot.glory.tas.frame.model.fixresource.slot.msg.enums.SiteLockEnum | 枚举类 |
| [`OpenSdkSiteStoreTypeEnum`](06-baseline/enums.md#opensdksitestoretypeenum) | 基线类：robot.glory.tas.module.strategy.enums.SiteStoreTypeEnum | 枚举类 |
| [`OpenSdkSiteTypeEnum`](06-baseline/enums.md#opensdksitetypeenum) | 基线类：robot.glory.tas.module.strategy.enums.SiteTypeEnum | 枚举类 |
| [`OpenSdkSlotBindEnum`](06-baseline/enums.md#opensdkslotbindenum) | 基线类：robot.glory.tas.frame.model.fixresource.slot.msg.enums.SlotBindEnum | 枚举类 |
| [`OpenSdkSlotCategoryEnum`](06-baseline/enums.md#opensdkslotcategoryenum) | 基线类：robot.glory.tas.module.strategy.enums.SlotCategoryEnum | 枚举类 |
| [`OpenSdkStackInOutLockEnum`](06-baseline/enums.md#opensdkstackinoutlockenum) | 基线类：robot.glory.tas.frame.model.fixresource.storage.enums.StackInOutLockEnum | 枚举类 |
| [`OpenSdkSubTaskStatusEnum`](06-baseline/enums.md#opensdksubtaskstatusenum) | 枚举值4个: NO_EXIST, TASK_START, OUT_STORAGE, TASK_COMPLETE | 枚举类 |
| [`OpenSdkTargetRouteEnum`](06-baseline/enums.md#opensdktargetrouteenum) | 基线类：robot.glory.tas.frame.model.task.enums.TargetRouteEnum | 枚举类 |
| [`OpenSdkTargetRouteEnum.TargetRouteType`](06-baseline/enums.md#opensdktargetrouteenum-targetroutetype) | 字段19个: ZONE, SITE, STORAGE, BIN, MAT_LABEL, CARRIER, STACK, STACK_LABEL … | 枚举类 |
| [`OpenSdkTaskChainStatusEnum`](06-baseline/enums.md#opensdktaskchainstatusenum) | 基线类：robot.glory.tas.module.task.enums.TaskChainStatusEnum | 枚举类 |
| [`OpenSdkTasUnifyErrorCode`](06-baseline/enums.md#opensdktasunifyerrorcode) | 基线类：robot.glory.tas.common.errorcode.TasUnifyErrorCode | 枚举类 |
| [`OpenSdkTasUnifyErrorCode.GBT`](06-baseline/enums.md#opensdktasunifyerrorcode-gbt) | 字段15个: VALID_FAIL, ERROR_UNKNOWN, TASK_NOT_START, ROBOT_GROUPS_NOT_MATCH, ROBOT_CODE_NOT_MATCH, REQUEST_DUPLICATE, TASK_FINISHED, TASK_INIT … | 枚举类 |
| [`OpenSdkTasUnifyErrorCode.MODULE`](06-baseline/enums.md#opensdktasunifyerrorcode-module) | 字段34个: MODULE_SYS_START, MODULE_DB, MODULE_REDIS, MODULE_RABBIT_MQ, MODULE_MQTT, MODULE_MINIO, MODULE_UPGRADE, MODULE_INTERFACE_VALIDATION … | 枚举类 |
| [`OpenSdkTrafficLightOperateEnum`](06-baseline/enums.md#opensdktrafficlightoperateenum) | 枚举值3个: Green, Red, Yellow | 枚举类 |
| [`OpenSdkWhetherEnum`](06-baseline/enums.md#opensdkwhetherenum) | 基线类：robot.glory.tas.common.enums.WhetherEnum | 枚举类 |
| [`OpenSdkZoneBanishEnum`](06-baseline/enums.md#opensdkzonebanishenum) | 基线类：robot.glory.tas.frame.model.robot.msg.gbt.zone.enums.ZoneBanishEnum | 枚举类 |
| [`OpenSdkZoneBlockadeEnum`](06-baseline/enums.md#opensdkzoneblockadeenum) | 基线类：robot.glory.tas.frame.model.robot.msg.gbt.zone.enums.ZoneBlockadeEnum | 枚举类 |
| [`OpenSdkAlarmLogMin`](06-baseline/domain-models.md#opensdkalarmlogmin) | 基线类：robot.glory.cms.domain.AlarmLogMin | 数据模型实体类 |
| [`OpenSdkAlarmType`](06-baseline/domain-models.md#opensdkalarmtype) | 基线类：robot.glory.cms.domain.AlarmType | 数据模型实体类 |
| [`OpenSdkAmr`](06-baseline/domain-models.md#opensdkamr) | 基线类：robot.glory.cms.domain.Amr | 数据模型实体类 |
| [`OpenSdkAmrBusinessStatus`](06-baseline/domain-models.md#opensdkamrbusinessstatus) | 基线类：robot.glory.tas.module.status.domain.AmrBusinessStatus | 数据模型实体类 |
| [`OpenSdkAmrStatus`](06-baseline/domain-models.md#opensdkamrstatus) | 基线类：robot.glory.cms.domain.AmrStatus | 数据模型实体类 |
| [`OpenSdkAmrType`](06-baseline/domain-models.md#opensdkamrtype) | 基线类：robot.glory.cms.domain.AmrType | 数据模型实体类 |
| [`OpenSdkArea`](06-baseline/domain-models.md#opensdkarea) | 基线类：robot.glory.cms.domain.Area | 数据模型实体类 |
| [`OpenSdkBeeper`](06-baseline/domain-models.md#opensdkbeeper) | 基线类：robot.glory.cms.domain.Beeper | 数据模型实体类 |
| [`OpenSdkBeeperItem`](06-baseline/domain-models.md#opensdkbeeperitem) | 基线类：robot.glory.cms.domain.BeeperItem | 数据模型实体类 |
| [`OpenSdkBin`](06-baseline/domain-models.md#opensdkbin) | 基线类：robot.glory.cms.domain.Bin | 数据模型实体类 |
| [`OpenSdkBinRelation`](06-baseline/domain-models.md#opensdkbinrelation) | 基线类：robot.glory.cms.domain.BinRelation | 数据模型实体类 |
| [`OpenSdkBinStatus`](06-baseline/domain-models.md#opensdkbinstatus) | 基线类：robot.glory.tas.module.status.domain.BinStatus | 数据模型实体类 |
| [`OpenSdkBinType`](06-baseline/domain-models.md#opensdkbintype) | 基线类：robot.glory.cms.domain.BinType | 数据模型实体类 |
| [`OpenSdkCarrier`](06-baseline/domain-models.md#opensdkcarrier) | 基线类：robot.glory.cms.domain.Carrier | 数据模型实体类 |
| [`OpenSdkCarrierStatus`](06-baseline/domain-models.md#opensdkcarrierstatus) | 基线类：robot.glory.tas.module.status.domain.CarrierStatus | 数据模型实体类 |
| [`OpenSdkCarrierType`](06-baseline/domain-models.md#opensdkcarriertype) | 基线类：robot.glory.cms.domain.CarrierType | 数据模型实体类 |
| [`OpenSdkCarrierTypeInfo`](06-baseline/domain-models.md#opensdkcarriertypeinfo) | 基线类：robot.glory.cms.domain.CarrierTypeInfo | 数据模型实体类 |
| [`OpenSdkChannel`](06-baseline/domain-models.md#opensdkchannel) | 基线类：robot.glory.cms.domain.Channel | 数据模型实体类 |
| [`OpenSdkChargeStrategy`](06-baseline/domain-models.md#opensdkchargestrategy) | 基线类：robot.glory.cms.domain.ChargeStrategy | 数据模型实体类 |
| [`OpenSdkElcMap`](06-baseline/domain-models.md#opensdkelcmap) | 基线类：robot.glory.cms.domain.ElcMap | 数据模型实体类 |
| [`OpenSdkEqpInfo`](06-baseline/domain-models.md#opensdkeqpinfo) | 基线类：robot.glory.cms.domain.EqpInfo | 数据模型实体类 |
| [`OpenSdkFieldExt`](06-baseline/domain-models.md#opensdkfieldext) | 基线类：robot.glory.cms.domain.FieldExt | 数据模型实体类 |
| [`OpenSdkFieldExtValue`](06-baseline/domain-models.md#opensdkfieldextvalue) | 基线类：robot.glory.cms.domain.FieldExtValue | 数据模型实体类 |
| [`OpenSdkLabel`](06-baseline/domain-models.md#opensdklabel) | 基线类：robot.glory.cms.module.label.domain.Label | 数据模型实体类 |
| [`OpenSdkLabelRelation`](06-baseline/domain-models.md#opensdklabelrelation) | 基线类：robot.glory.cms.module.label.domain.LabelRelation | 数据模型实体类 |
| [`OpenSdkLift`](06-baseline/domain-models.md#opensdklift) | 基线类：robot.glory.cms.domain.Lift | 数据模型实体类 |
| [`OpenSdkLiftFloor`](06-baseline/domain-models.md#opensdkliftfloor) | 基线类：robot.glory.cms.domain.LiftFloor | 数据模型实体类 |
| [`OpenSdkLiftFloorStatus`](06-baseline/domain-models.md#opensdkliftfloorstatus) | 基线类：robot.glory.tas.module.status.domain.LiftFloorStatus | 数据模型实体类 |
| [`OpenSdkLiftWaitSite`](06-baseline/domain-models.md#opensdkliftwaitsite) | 基线类：robot.glory.cms.domain.LiftWaitSite | 数据模型实体类 |
| [`OpenSdkMsgRcv`](06-baseline/domain-models.md#opensdkmsgrcv) | 基线类：robot.glory.tas.module.msg.domain.MsgRcv | 数据模型实体类 |
| [`OpenSdkMsgRcvThird`](06-baseline/domain-models.md#opensdkmsgrcvthird) | 基线类：robot.glory.tas.module.msg.domain.MsgRcvThird | 数据模型实体类 |
| [`OpenSdkMsgSend`](06-baseline/domain-models.md#opensdkmsgsend) | 基线类：robot.glory.tas.module.msg.domain.MsgSend | 数据模型实体类 |
| [`OpenSdkMsgSendThird`](06-baseline/domain-models.md#opensdkmsgsendthird) | 基线类：robot.glory.tas.module.msg.domain.MsgSendThird | 数据模型实体类 |
| [`OpenSdkRack`](06-baseline/domain-models.md#opensdkrack) | 基线类：robot.glory.cms.domain.Rack | 数据模型实体类 |
| [`OpenSdkResourceApply`](06-baseline/domain-models.md#opensdkresourceapply) | 基线类：robot.glory.tas.module.status.domain.ResourceApply | 数据模型实体类 |
| [`OpenSdkResourceRelation`](06-baseline/domain-models.md#opensdkresourcerelation) | 基线类：robot.glory.cms.domain.ResourceRelation | 数据模型实体类 |
| [`OpenSdkResourceRelease`](06-baseline/domain-models.md#opensdkresourcerelease) | 基线类：robot.glory.tas.module.status.domain.ResourceRelease | 数据模型实体类 |
| [`OpenSdkRouteInfo`](06-baseline/domain-models.md#opensdkrouteinfo) | 基线类：robot.glory.cms.domain.RouteInfo | 数据模型实体类 |
| [`OpenSdkServer`](06-baseline/domain-models.md#opensdkserver) | 基线类：robot.glory.cms.domain.Server | 数据模型实体类 |
| [`OpenSdkSite`](06-baseline/domain-models.md#opensdksite) | 基线类：robot.glory.cms.domain.Site | 数据模型实体类 |
| [`OpenSdkSiteStatus`](06-baseline/domain-models.md#opensdksitestatus) | 基线类：robot.glory.tas.module.status.domain.SiteStatus | 数据模型实体类 |
| [`OpenSdkSlamMap`](06-baseline/domain-models.md#opensdkslammap) | 基线类：robot.glory.cms.domain.SlamMap | 数据模型实体类 |
| [`OpenSdkSlotLayer`](06-baseline/domain-models.md#opensdkslotlayer) | 基线类：robot.glory.tas.module.status.domain.SlotLayer | 数据模型实体类 |
| [`OpenSdkStack`](06-baseline/domain-models.md#opensdkstack) | 基线类：robot.glory.cms.domain.Stack | 数据模型实体类 |
| [`OpenSdkStackDetail`](06-baseline/domain-models.md#opensdkstackdetail) | 基线类：robot.glory.cms.domain.StackDetail | 数据模型实体类 |
| [`OpenSdkStackLineStatus`](06-baseline/domain-models.md#opensdkstacklinestatus) | 基线类：robot.glory.tas.module.status.domain.StackLineStatus | 数据模型实体类 |
| [`OpenSdkStackStatus`](06-baseline/domain-models.md#opensdkstackstatus) | 基线类：robot.glory.tas.module.status.domain.StackStatus | 数据模型实体类 |
| [`OpenSdkSubTask`](06-baseline/domain-models.md#opensdksubtask) | 基线类：robot.glory.tas.module.task.domain.SubTask | 数据模型实体类 |
| [`OpenSdkTaskChain`](06-baseline/domain-models.md#opensdktaskchain) | 基线类：robot.glory.tas.module.task.domain.TaskChain | 数据模型实体类 |
| [`OpenSdkBinStatusDO`](06-baseline/dto.md#opensdkbinstatusdo) | 基线类：robot.glory.tas.module.status.dto.BinStatusDO | 数据传输对象 |
| [`OpenSdkPageParameterDTO`](06-baseline/dto.md#opensdkpageparameterdto) | 基线类：robot.glory.framework.core.common.PageParameterDTO | 数据传输对象 |
| [`OpenSdkServerDto`](06-baseline/dto.md#opensdkserverdto) | 基线类：robot.glory.cms.dto.ServerDto | 数据传输对象 |
| [`OpenSdkActuatorTask`](06-baseline/info.md#opensdkactuatortask) | 基线类：robot.glory.tas.frame.process.node.activity.execution.robotaction.actuator.ActuatorTask | 信息对象 |
| [`OpenSdkAmrModel`](06-baseline/info.md#opensdkamrmodel) | 基线类：robot.glory.tas.frame.model.basic.AmrModel | 信息对象 |
| [`OpenSdkAmrNo`](06-baseline/info.md#opensdkamrno) | 基线类：robot.glory.tas.frame.model.robot.dto.AmrNo | 信息对象 |
| [`OpenSdkAmrScriptControlTask`](06-baseline/info.md#opensdkamrscriptcontroltask) | 基线类：robot.glory.tas.frame.process.node.activity.execution.robotaction.scriptcontrol.AmrScriptControlTask | 信息对象 |
| [`OpenSdkAngleInfo`](06-baseline/info.md#opensdkangleinfo) | 基线类：robot.glory.tas.frame.model.task.dto.AngleInfo | 信息对象 |
| [`OpenSdkBaseAmrTask`](06-baseline/info.md#opensdkbaseamrtask) | 基线类：robot.glory.tas.frame.model.robot.msg.rcs.send.api.task.param.BaseAmrTask | 信息对象 |
| [`OpenSdkBaseAmrTask.Carrier`](06-baseline/info.md#opensdkbaseamrtask-carrier) | 字段3个: carrierCategory, carrierType, carrierCode | 信息对象 |
| [`OpenSdkBaseAmrTask.Task`](06-baseline/info.md#opensdkbaseamrtask-task) | 字段6个: orderUid, taskUid, unlockOrderUid, unlockTaskUid, taskType, priority | 信息对象 |
| [`OpenSdkBaseAmrTask.Amr`](06-baseline/info.md#opensdkbaseamrtask-amr) | 字段6个: amrCategory, amrType, amrCode, bin, capacity, amrCodeList | 信息对象 |
| [`OpenSdkBaseAmrTask.Bin`](06-baseline/info.md#opensdkbaseamrtask-bin) | 字段7个: rowCount, colCount, levelCount, direction, operation, binCode, carrier | 信息对象 |
| [`OpenSdkBaseCarrier`](06-baseline/info.md#opensdkbasecarrier) | 基线类：robot.glory.tas.frame.model.item.carrier.BaseCarrier | 信息对象 |
| [`OpenSdkBaseSlot`](06-baseline/info.md#opensdkbaseslot) | 基线类：robot.glory.tas.frame.model.fixresource.slot.property.BaseSlot | 信息对象 |
| [`OpenSdkCarrierByStrategyDto`](06-baseline/info.md#opensdkcarrierbystrategydto) | 基线类：robot.glory.tas.module.strategy.dto.CarrierByStrategyDto | 信息对象 |
| [`OpenSdkCarrierInfo`](06-baseline/info.md#opensdkcarrierinfo) | 基线类：robot.glory.tas.frame.model.task.dto.CarrierInfo | 信息对象 |
| [`OpenSdkCarrierInfoStructure`](06-baseline/info.md#opensdkcarrierinfostructure) | 基线类：robot.glory.cms.domain.CarrierTypeInfo.CarrierInfoStructure | 信息对象 |
| [`OpenSdkCarrierInfoStructure.OpenSdkCarrierChain`](06-baseline/info.md#opensdkcarrierinfostructure-opensdkcarrierchain) | 基线类：robot.glory.cms.domain.CarrierTypeInfo.CarrierChain | 信息对象 |
| [`OpenSdkCarrierInfoStructure.OpenSdkCarrierCrossBeam`](06-baseline/info.md#opensdkcarrierinfostructure-opensdkcarriercrossbeam) | 基线类：robot.glory.cms.domain.CarrierTypeInfo.CarrierCrossBeam | 信息对象 |
| [`OpenSdkCarrierModel`](06-baseline/info.md#opensdkcarriermodel) | 基线类：robot.glory.tas.frame.model.basic.CarrierModel | 信息对象 |
| [`OpenSdkCarrierNo`](06-baseline/info.md#opensdkcarrierno) | 基线类：robot.glory.tas.frame.model.item.carrier.dto.CarrierNo | 信息对象 |
| [`OpenSdkCarrierNo.OpenSdkSlot`](06-baseline/info.md#opensdkcarrierno-opensdkslot) | 字段9个: slotCode, slotName, slotType, slotCategory, inOutFlag, singleFlag, channelCode, preSiteCode … | 信息对象 |
| [`OpenSdkCarrierNo.OpenSdkStack`](06-baseline/info.md#opensdkcarrierno-opensdkstack) | 字段5个: stackCode, inOutType, headSiteCode, tailSiteCode, waitSiteCode | 信息对象 |
| [`OpenSdkCarrierNo.OpenSdkArea`](06-baseline/info.md#opensdkcarrierno-opensdkarea) | 字段3个: areaCode, areaName, areaCategory | 信息对象 |
| [`OpenSdkChangeMapTask`](06-baseline/info.md#opensdkchangemaptask) | 基线类：robot.glory.tas.frame.process.node.activity.execution.robotaction.changemap.ChangeMapTask | 信息对象 |
| [`OpenSdkChargeTask`](06-baseline/info.md#opensdkchargetask) | 基线类：robot.glory.tas.frame.process.node.activity.execution.robotaction.charge.ChargeTask | 信息对象 |
| [`OpenSdkDetectTask`](06-baseline/info.md#opensdkdetecttask) | 基线类：robot.glory.tas.frame.process.node.activity.execution.robotaction.detect.DetectTask | 信息对象 |
| [`OpenSdkEqptNo`](06-baseline/info.md#opensdkeqptno) | 基线类：robot.glory.tas.frame.model.eqpt.dto.EqptNo | 信息对象 |
| [`OpenSdkEvacuationArea`](06-baseline/info.md#opensdkevacuationarea) | 基线类：robot.glory.tas.frame.model.robot.msg.rcs.receive.spi.clear.param.EvacuationArea | 信息对象 |
| [`OpenSdkEvacuationArea.Data`](06-baseline/info.md#opensdkevacuationarea-data) | 字段5个: areaCode, posUpLeft, posDownRight, type, targetAreaPos | 信息对象 |
| [`OpenSdkEvacuationArea.TargetAreaPos`](06-baseline/info.md#opensdkevacuationarea-targetareapos) | 字段2个: posUpLeft, posDownRight | 信息对象 |
| [`OpenSdkEvacuationArea.PosUpLeft`](06-baseline/info.md#opensdkevacuationarea-posupleft) | 字段2个: cooX, cooY | 信息对象 |
| [`OpenSdkEvacuationArea.PosDownRight`](06-baseline/info.md#opensdkevacuationarea-posdownright) | 字段2个: cooX, cooY | 信息对象 |
| [`OpenSdkEvacuationArea.Attribution`](06-baseline/info.md#opensdkevacuationarea-attribution) | 字段6个: amrStatusIdle, amrStatusExecTask, amrStatusCharge, amrStatusLock, report, pause | 信息对象 |
| [`OpenSdkExtra`](06-baseline/info.md#opensdkextra) | 基线类：robot.glory.tas.frame.model.common.dto.Extra | 信息对象 |
| [`OpenSdkExtra.Bin`](06-baseline/info.md#opensdkextra-bin) | 字段6个: rowCount, colCount, levelCount, binCode, binCategory, binType | 信息对象 |
| [`OpenSdkLiftFloorNo`](06-baseline/info.md#opensdkliftfloorno) | 基线类：robot.glory.tas.frame.model.eqpt.dto.LiftFloorNo | 信息对象 |
| [`OpenSdkLiftNo`](06-baseline/info.md#opensdkliftno) | 基线类：robot.glory.tas.frame.model.eqpt.dto.LiftNo | 信息对象 |
| [`OpenSdkLineNo`](06-baseline/info.md#opensdklineno) | 基线类：robot.glory.tas.frame.process.node.activity.logic.findline.LineNo | 信息对象 |
| [`OpenSdkLineNo.Segment`](06-baseline/info.md#opensdklineno-segment) | 基线类：robot.glory.tas.frame.process.node.activity.logic.findline.LineNo.Segment | 信息对象 |
| [`OpenSdkSegmentPoint`](06-baseline/info.md#opensdksegmentpoint) | 基线类：robot.glory.tas.frame.process.node.activity.logic.findline.SegmentPoint | 信息对象 |
| [`OpenSdkMoveTask`](06-baseline/info.md#opensdkmovetask) | 基线类：robot.glory.tas.frame.process.node.activity.execution.robotaction.move.MoveTask | 信息对象 |
| [`OpenSdkRouteInfoNo`](06-baseline/info.md#opensdkrouteinfono) | 基线类：robot.glory.tas.frame.model.fixresource.route.dto.RouteInfoNo | 信息对象 |
| [`OpenSdkSlotBindCarrier`](06-baseline/info.md#opensdkslotbindcarrier) | 基线类：robot.glory.tas.frame.model.fixresource.slot.dto.param.SlotBindCarrier | 信息对象 |
| [`OpenSdkSlotModel`](06-baseline/info.md#opensdkslotmodel) | 基线类：robot.glory.tas.frame.model.basic.SlotModel | 信息对象 |
| [`OpenSdkSlotNo`](06-baseline/info.md#opensdkslotno) | 基线类：robot.glory.tas.frame.model.fixresource.slot.dto.SlotNo | 信息对象 |
| [`OpenSdkSlotNo.Stack`](06-baseline/info.md#opensdkslotno-stack) | 字段0个: | 信息对象 |
| [`OpenSdkSlotNo.Carrier`](06-baseline/info.md#opensdkslotno-carrier) | 字段0个: | 信息对象 |
| [`OpenSdkSlotNo.Eqpt`](06-baseline/info.md#opensdkslotno-eqpt) | 字段0个: | 信息对象 |
| [`OpenSdkTargetRoute`](06-baseline/info.md#opensdktargetroute) | 基线类：robot.glory.tas.frame.model.task.dto.TargetRoute | 信息对象 |
| [`OpenSdkTaskChainNo`](06-baseline/info.md#opensdktaskchainno) | 基线类：robot.glory.tas.frame.model.task.property.TaskChainNo | 信息对象 |
| [`OpenSdkTaskReport`](06-baseline/info.md#opensdktaskreport) | 基线类：robot.glory.tas.frame.model.robot.msg.rcs.receive.spi.task.param.TaskReport | 信息对象 |
| [`OpenSdkTaskReport.Statistics`](06-baseline/info.md#opensdktaskreport-statistics) | 字段3个: amrRunningDistance, amrBattery, subTaskInfo | 信息对象 |
| [`OpenSdkTaskReport.SubTaskInfo`](06-baseline/info.md#opensdktaskreport-subtaskinfo) | 字段3个: sequence, actionType, finishTime | 信息对象 |
| [`OpenSdkTaskReport.Work`](06-baseline/info.md#opensdktaskreport-work) | 字段3个: cancel, interrupt, scriptReport | 信息对象 |
| [`OpenSdkTaskReport.ScriptReport`](06-baseline/info.md#opensdktaskreport-scriptreport) | 字段2个: status, content | 信息对象 |
| [`OpenSdkTaskReport.Interrupt`](06-baseline/info.md#opensdktaskreport-interrupt) | 字段2个: abortTaskUid, interruptTaskUid | 信息对象 |
| [`OpenSdkTaskReport.Cancel`](06-baseline/info.md#opensdktaskreport-cancel) | 字段1个: taskStage | 信息对象 |
| [`OpenSdkTaskReport.FinishInfo`](06-baseline/info.md#opensdktaskreport-finishinfo) | 字段9个: cooX, cooY, cooZ, slot, amrLock, carrierDir, amrKeepCarrier, amrGetCarrier … | 信息对象 |
| [`OpenSdkTaskReport.Carrier`](06-baseline/info.md#opensdktaskreport-carrier) | 字段3个: carrierCategory, carrierType, carrierCode | 信息对象 |
| [`OpenSdkTaskReport.Task`](06-baseline/info.md#opensdktaskreport-task) | 字段3个: orderUid, taskUid, taskType | 信息对象 |
| [`OpenSdkTaskReport.Amr`](06-baseline/info.md#opensdktaskreport-amr) | 字段5个: amrCategory, amrCode, bin, startPos, cobot | 信息对象 |
| [`OpenSdkTaskReport.Bin`](06-baseline/info.md#opensdktaskreport-bin) | 字段7个: rowCount, colCount, levelCount, direction, operation, binCode, carrier | 信息对象 |
| [`OpenSdkTaskReport.StartPos`](06-baseline/info.md#opensdktaskreport-startpos) | 字段2个: cooX, cooY | 信息对象 |
| [`OpenSdkTaskReport.Slot`](06-baseline/info.md#opensdktaskreport-slot) | 字段2个: slotCategory, slotCode | 信息对象 |
| [`OpenSdkTransportTask`](06-baseline/info.md#opensdktransporttask) | 基线类：robot.glory.tas.frame.model.task.property.TransportTask | 信息对象 |
| [`OpenSdkUpdateTask`](06-baseline/info.md#opensdkupdatetask) | 基线类：robot.glory.tas.frame.model.robot.msg.rcs.send.api.task.param.UpdateTask | 信息对象 |
| [`OpenSdkUpdateTask.Task`](06-baseline/info.md#opensdkupdatetask-task) | 字段4个: taskUid, taskType, priority, timestamp | 信息对象 |
| [`OpenSdkUpdateTask.Carrier`](06-baseline/info.md#opensdkupdatetask-carrier) | 字段3个: carrierCategory, carrierType, carrierCode | 信息对象 |
| [`OpenSdkUpdateTask.Start`](06-baseline/info.md#opensdkupdatetask-start) | 字段0个: | 信息对象 |
| [`OpenSdkUpdateTask.End`](06-baseline/info.md#opensdkupdatetask-end) | 字段7个: cooX, cooY, cooZ, amrDir, carrierDir, protectDis, mrtaSelect | 信息对象 |
| [`OpenSdkUpdateTask.Slot`](06-baseline/info.md#opensdkupdatetask-slot) | 字段5个: binType, slotCategory, slotCode, areaCode, shareType | 信息对象 |
| [`OpenSdkUpdateTask.Work`](06-baseline/info.md#opensdkupdatetask-work) | 字段7个: denseTask, taskApplyReport, taskApplyReport, slot, slot, ctuPickStation, ctuPickStation | 信息对象 |
| [`OpenSdkUpdateTask.TaskApplyReport`](06-baseline/info.md#opensdkupdatetask-taskapplyreport) | 字段1个: reportList | 信息对象 |
| [`OpenSdkUpdateTask.ApplyReport`](06-baseline/info.md#opensdkupdatetask-applyreport) | 字段5个: operation, continuePermission, timing, distance, taskLock | 信息对象 |
| [`OpenSdkUpdateTask.DenseTask`](06-baseline/info.md#opensdkupdatetask-densetask) | 字段2个: carrierPos, depthOffset | 信息对象 |
| [`OpenSdkUpdateTask.Timestamp`](06-baseline/info.md#opensdkupdatetask-timestamp) | 字段2个: deadline, expectedStartTime | 信息对象 |
| [`OpenSdkUpdateTask.CtuPickStation`](06-baseline/info.md#opensdkupdatetask-ctupickstation) | 字段1个: pickStationCode | 信息对象 |
| [`OpenSdkUpdateTaskResult`](06-baseline/info.md#opensdkupdatetaskresult) | 基线类：robot.glory.tas.frame.model.robot.msg.rcs.send.api.task.result.UpdateTaskResult | 信息对象 |
| [`OpenSdkUpdateTaskResult.Task`](06-baseline/info.md#opensdkupdatetaskresult-task) | 字段2个: taskUid, taskType | 信息对象 |
| [`OpenSdkAbstractParam`](06-baseline/param.md#opensdkabstractparam) | 基线类：robot.glory.tas.frame.msg.v3.api.param.AbstractParam | 参数对象 |
| [`OpenSdkAlarmLogMinParam`](06-baseline/param.md#opensdkalarmlogminparam) | 基线类：robot.glory.cms.param.AlarmLogMinParam | 参数对象 |
| [`OpenSdkAlarmTypeParam`](06-baseline/param.md#opensdkalarmtypeparam) | 基线类：robot.glory.cms.param.AlarmTypeParam | 参数对象 |
| [`OpenSdkAmrBusinessStatusParam`](06-baseline/param.md#opensdkamrbusinessstatusparam) | 基线类：robot.glory.tas.module.status.param.AmrBusinessStatusParam | 参数对象 |
| [`OpenSdkAmrParam`](06-baseline/param.md#opensdkamrparam) | 基线类：robot.glory.cms.param.AmrParam | 参数对象 |
| [`OpenSdkAmrStatusParam`](06-baseline/param.md#opensdkamrstatusparam) | 基线类：robot.glory.cms.param.AmrStatusParam | 参数对象 |
| [`OpenSdkAmrTypeParam`](06-baseline/param.md#opensdkamrtypeparam) | 基线类：robot.glory.cms.param.AmrTypeParam | 参数对象 |
| [`OpenSdkAreaParam`](06-baseline/param.md#opensdkareaparam) | 基线类：robot.glory.cms.param.AreaParam | 参数对象 |
| [`OpenSdkBanishParam`](06-baseline/param.md#opensdkbanishparam) | 基线类：java.io.Serializable | 参数对象 |
| [`OpenSdkBanishParam.Extra`](06-baseline/param.md#opensdkbanishparam-extra) | 字段3个: posUpLeft, posDownRight, values | 参数对象 |
| [`OpenSdkBaseParam`](06-baseline/param.md#opensdkbaseparam) | 基线类：robot.glory.tas.frame.msg.v3.api.param.BaseParam | 参数对象 |
| [`OpenSdkBeeperItemParam`](06-baseline/param.md#opensdkbeeperitemparam) | 基线类：robot.glory.cms.param.BeeperItemParam | 参数对象 |
| [`OpenSdkBeeperParam`](06-baseline/param.md#opensdkbeeperparam) | 基线类：robot.glory.cms.param.BeeperParam | 参数对象 |
| [`OpenSdkBindBinParam`](06-baseline/param.md#opensdkbindbinparam) | 基线类：robot.glory.tas.frame.msg.v3.api.param.BindBinParam | 参数对象 |
| [`OpenSdkBindMatParam`](06-baseline/param.md#opensdkbindmatparam) | 基线类：robot.glory.tas.frame.msg.v3.api.param.BindMatParam | 参数对象 |
| [`OpenSdkBindSiteParam`](06-baseline/param.md#opensdkbindsiteparam) | 基线类：robot.glory.tas.frame.msg.v3.api.param.BindSiteParam | 参数对象 |
| [`OpenSdkBinLockParam`](06-baseline/param.md#opensdkbinlockparam) | 基线类：robot.glory.tas.frame.model.fixresource.slot.msg.dto.param.BinLockParam | 参数对象 |
| [`OpenSdkBinLockParam.StgBinInfo`](06-baseline/param.md#opensdkbinlockparam-stgbininfo) | 字段2个: stgBinCode, action | 参数对象 |
| [`OpenSdkBinLockParamV3`](06-baseline/param.md#opensdkbinlockparamv3) | 基线类：robot.glory.tas.frame.msg.v3.api.param.BinLockParamV3 | 参数对象 |
| [`OpenSdkBinLockParamV3.StgBinInfo`](06-baseline/param.md#opensdkbinlockparamv3-stgbininfo) | 字段2个: stgBinCode, action | 参数对象 |
| [`OpenSdkBinParam`](06-baseline/param.md#opensdkbinparam) | 基线类：robot.glory.cms.param.BinParam | 参数对象 |
| [`OpenSdkBinRelationParam`](06-baseline/param.md#opensdkbinrelationparam) | 基线类：robot.glory.cms.param.BinRelationParam | 参数对象 |
| [`OpenSdkBinStatusParam`](06-baseline/param.md#opensdkbinstatusparam) | 基线类：robot.glory.tas.module.status.param.BinStatusParam | 参数对象 |
| [`OpenSdkBinTypeParam`](06-baseline/param.md#opensdkbintypeparam) | 基线类：robot.glory.cms.param.BinTypeParam | 参数对象 |
| [`OpenSdkBlockadeParam`](06-baseline/param.md#opensdkblockadeparam) | 基线类：java.io.Serializable | 参数对象 |
| [`OpenSdkBlockadeParam.Extra`](06-baseline/param.md#opensdkblockadeparam-extra) | 字段3个: posUpLeft, posDownRight, values | 参数对象 |
| [`OpenSdkBlockAreaParam`](06-baseline/param.md#opensdkblockareaparam) | 基线类：robot.glory.tas.frame.msg.v3.api.param.BlockAreaParam | 参数对象 |
| [`OpenSdkCancelParam`](06-baseline/param.md#opensdkcancelparam) | 基线类：java.io.Serializable | 参数对象 |
| [`OpenSdkCancelParam.ReturnTaskCarrier`](06-baseline/param.md#opensdkcancelparam-returntaskcarrier) | 字段2个: returnTaskChainCode, carrierCode | 参数对象 |
| [`OpenSdkCancelTaskParam`](06-baseline/param.md#opensdkcanceltaskparam) | 基线类：robot.glory.tas.frame.msg.v3.api.param.CancelTaskParam | 参数对象 |
| [`OpenSdkCarrierBindParam`](06-baseline/param.md#opensdkcarrierbindparam) | 基线类：java.io.Serializable | 参数对象 |
| [`OpenSdkCarrierLockParam`](06-baseline/param.md#opensdkcarrierlockparam) | 基线类：java.io.Serializable | 参数对象 |
| [`OpenSdkCarrierParam`](06-baseline/param.md#opensdkcarrierparam) | 基线类：robot.glory.cms.param.CarrierParam | 参数对象 |
| [`OpenSdkCarrierQueryParam`](06-baseline/param.md#opensdkcarrierqueryparam) | 基线类：robot.glory.tas.frame.model.item.msg.gbt.query.dto.param.CarrierQueryParam | 参数对象 |
| [`OpenSdkCarrierStatusParam`](06-baseline/param.md#opensdkcarrierstatusparam) | 基线类：robot.glory.tas.module.status.param.CarrierStatusParam | 参数对象 |
| [`OpenSdkCarrierTaskParam`](06-baseline/param.md#opensdkcarriertaskparam) | 基线类：robot.glory.tas.module.task.param.CarrierTaskParam | 参数对象 |
| [`OpenSdkCarrierTypeInfoParam`](06-baseline/param.md#opensdkcarriertypeinfoparam) | 基线类：robot.glory.cms.param.CarrierTypeInfoParam | 参数对象 |
| [`OpenSdkCarrierTypeParam`](06-baseline/param.md#opensdkcarriertypeparam) | 基线类：robot.glory.cms.param.CarrierTypeParam | 参数对象 |
| [`OpenSdkCarrierUnBindParam`](06-baseline/param.md#opensdkcarrierunbindparam) | 基线类：java.io.Serializable | 参数对象 |
| [`OpenSdkChannelParam`](06-baseline/param.md#opensdkchannelparam) | 基线类：robot.glory.cms.param.ChannelParam | 参数对象 |
| [`OpenSdkChargeStrategyParam`](06-baseline/param.md#opensdkchargestrategyparam) | 基线类：robot.glory.cms.param.ChargeStrategyParam | 参数对象 |
| [`OpenSdkClearRoadWayParam`](06-baseline/param.md#opensdkclearroadwayparam) | 基线类：robot.glory.tas.frame.msg.v3.api.param.ClearRoadWayParam | 参数对象 |
| [`OpenSdkClearStackParam`](06-baseline/param.md#opensdkclearstackparam) | 基线类：robot.glory.tas.frame.model.fixresource.slot.msg.dto.param.ClearStackParam | 参数对象 |
| [`OpenSdkContinueParam`](06-baseline/param.md#opensdkcontinueparam) | 基线类：java.io.Serializable | 参数对象 |
| [`OpenSdkContinueTaskParam`](06-baseline/param.md#opensdkcontinuetaskparam) | 基线类：robot.glory.tas.frame.msg.v3.api.param.ContinueTaskParam | 参数对象 |
| [`OpenSdkCrossMapTaskParam`](06-baseline/param.md#opensdkcrossmaptaskparam) | 基线类：robot.glory.tas.module.task.param.CrossMapTaskParam | 参数对象 |
| [`OpenSdkElcMapParam`](06-baseline/param.md#opensdkelcmapparam) | 基线类：robot.glory.cms.param.ElcMapParam | 参数对象 |
| [`OpenSdkEqpInfoParam`](06-baseline/param.md#opensdkeqpinfoparam) | 基线类：robot.glory.cms.param.EqpInfoParam | 参数对象 |
| [`OpenSdkEqptNotifyParam`](06-baseline/param.md#opensdkeqptnotifyparam) | 基线类：robot.glory.tas.frame.model.common.dto.param.BpmnParam | 参数对象 |
| [`OpenSdkFieldExtParam`](06-baseline/param.md#opensdkfieldextparam) | 基线类：robot.glory.cms.param.FieldExtParam | 参数对象 |
| [`OpenSdkFieldExtValueParam`](06-baseline/param.md#opensdkfieldextvalueparam) | 基线类：robot.glory.cms.param.FieldExtValueParam | 参数对象 |
| [`OpenSdkFindAmrParam`](06-baseline/param.md#opensdkfindamrparam) | 基线类：robot.glory.tas.frame.model.robot.param.FindAmrParam | 参数对象 |
| [`OpenSdkFindLiftByStrategyParam`](06-baseline/param.md#opensdkfindliftbystrategyparam) | 基线类：robot.glory.tas.module.strategy.param.FindLiftByStrategyParam | 参数对象 |
| [`OpenSdkGenTaskParam`](06-baseline/param.md#opensdkgentaskparam) | 基线类：robot.glory.tas.frame.msg.v3.api.param.GenTaskParam | 参数对象 |
| [`OpenSdkGroupParam`](06-baseline/param.md#opensdkgroupparam) | 基线类：java.io.Serializable | 参数对象 |
| [`OpenSdkGroupParam.Data`](06-baseline/param.md#opensdkgroupparam-data) | 字段3个: robotTaskCode, sequence, extra | 参数对象 |
| [`OpenSdkHomingParam`](06-baseline/param.md#opensdkhomingparam) | 基线类：robot.glory.tas.frame.model.robot.msg.gbt.zone.dto.param.HomingParam | 参数对象 |
| [`OpenSdkLabelParam`](06-baseline/param.md#opensdklabelparam) | 基线类：robot.glory.cms.module.label.param.LabelParam | 参数对象 |
| [`OpenSdkLabelRelationParam`](06-baseline/param.md#opensdklabelrelationparam) | 基线类：robot.glory.cms.module.label.param.LabelRelationParam | 参数对象 |
| [`OpenSdkLiftFloorParam`](06-baseline/param.md#opensdkliftfloorparam) | 基线类：robot.glory.cms.param.LiftFloorParam | 参数对象 |
| [`OpenSdkLiftFloorStatusParam`](06-baseline/param.md#opensdkliftfloorstatusparam) | 基线类：robot.glory.tas.module.status.param.LiftFloorStatusParam | 参数对象 |
| [`OpenSdkLiftParam`](06-baseline/param.md#opensdkliftparam) | 基线类：robot.glory.cms.param.LiftParam | 参数对象 |
| [`OpenSdkLiftWaitSiteParam`](06-baseline/param.md#opensdkliftwaitsiteparam) | 基线类：robot.glory.cms.param.LiftWaitSiteParam | 参数对象 |
| [`OpenSdkMatLabelBindParam`](06-baseline/param.md#opensdkmatlabelbindparam) | 基线类：java.io.Serializable | 参数对象 |
| [`OpenSdkMatLabelUnBindParam`](06-baseline/param.md#opensdkmatlabelunbindparam) | 基线类：java.io.Serializable | 参数对象 |
| [`OpenSdkMsgRcvParam`](06-baseline/param.md#opensdkmsgrcvparam) | 基线类：robot.glory.cms.common.BaseParam | 参数对象 |
| [`OpenSdkMsgRcvThirdParam`](06-baseline/param.md#opensdkmsgrcvthirdparam) | 基线类：robot.glory.cms.common.BaseParam | 参数对象 |
| [`OpenSdkMsgSendParam`](06-baseline/param.md#opensdkmsgsendparam) | 基线类：robot.glory.cms.common.BaseParam | 参数对象 |
| [`OpenSdkMsgSendThirdParam`](06-baseline/param.md#opensdkmsgsendthirdparam) | 基线类：robot.glory.cms.common.BaseParam | 参数对象 |
| [`OpenSdkOperateRobotParamV3`](06-baseline/param.md#opensdkoperaterobotparamv3) | 基线类：robot.glory.tas.frame.msg.v3.api.param.OperateRobotParamV3 | 参数对象 |
| [`OpenSdkPauseParam`](06-baseline/param.md#opensdkpauseparam) | 基线类：java.io.Serializable | 参数对象 |
| [`OpenSdkPauseParam.Extra`](06-baseline/param.md#opensdkpauseparam-extra) | 字段3个: posUpLeft, posDownRight, values | 参数对象 |
| [`OpenSdkPositionCode`](06-baseline/param.md#opensdkpositioncode) | 基线类：robot.glory.tas.frame.msg.v3.api.param.PositionCode | 参数对象 |
| [`OpenSdkPreTaskParam`](06-baseline/param.md#opensdkpretaskparam) | 基线类：java.io.Serializable | 参数对象 |
| [`OpenSdkPreTaskParamV3`](06-baseline/param.md#opensdkpretaskparamv3) | 基线类：robot.glory.tas.frame.msg.v3.api.param.PreTaskParamV3 | 参数对象 |
| [`OpenSdkPriorityParam`](06-baseline/param.md#opensdkpriorityparam) | 基线类：java.io.Serializable | 参数对象 |
| [`OpenSdkQueryAgvStatusParamV3`](06-baseline/param.md#opensdkqueryagvstatusparamv3) | 基线类：robot.glory.tas.frame.msg.v3.api.param.QueryAgvStatusParamV3 | 参数对象 |
| [`OpenSdkQueryPodBerthParamV3`](06-baseline/param.md#opensdkquerypodberthparamv3) | 基线类：robot.glory.tas.frame.msg.v3.api.param.QueryPodBerthParamV3 | 参数对象 |
| [`OpenSdkQueryTaskStatusParamV3`](06-baseline/param.md#opensdkquerytaskstatusparamv3) | 基线类：robot.glory.tas.frame.msg.v3.api.param.QueryTaskStatusParamV3 | 参数对象 |
| [`OpenSdkRackParam`](06-baseline/param.md#opensdkrackparam) | 基线类：robot.glory.cms.param.RackParam | 参数对象 |
| [`OpenSdkResourceApplyParam`](06-baseline/param.md#opensdkresourceapplyparam) | 基线类：robot.glory.cms.common.BaseParam | 参数对象 |
| [`OpenSdkResourceRelationParam`](06-baseline/param.md#opensdkresourcerelationparam) | 基线类：robot.glory.cms.param.ResourceRelationParam | 参数对象 |
| [`OpenSdkResourceReleaseParam`](06-baseline/param.md#opensdkresourcereleaseparam) | 基线类: robot.glory.tas.module.status.param.ResourceReleaseParam | 参数对象 |
| [`OpenSdkRobotQueryParam`](06-baseline/param.md#opensdkrobotqueryparam) | 基线类：robot.glory.tas.frame.model.robot.msg.gbt.query.dto.param.RobotQueryParam | 参数对象 |
| [`OpenSdkRouteInfoParam`](06-baseline/param.md#opensdkrouteinfoparam) | 基线类：robot.glory.cms.param.RouteInfoParam | 参数对象 |
| [`OpenSdkServerParam`](06-baseline/param.md#opensdkserverparam) | 基线类：robot.glory.cms.param.ServerParam | 参数对象 |
| [`OpenSdkSiteLockParam`](06-baseline/param.md#opensdksitelockparam) | 基线类：java.io.Serializable | 参数对象 |
| [`OpenSdkSiteLockParamV3`](06-baseline/param.md#opensdksitelockparamv3) | 基线类：robot.glory.tas.frame.msg.v3.api.param.SiteLockParamV3 | 参数对象 |
| [`OpenSdkSiteParam`](06-baseline/param.md#opensdksiteparam) | 基线类：robot.glory.cms.param.SiteParam | 参数对象 |
| [`OpenSdkSiteStatusParam`](06-baseline/param.md#opensdksitestatusparam) | 基线类：robot.glory.tas.module.status.param.SiteStatusParam | 参数对象 |
| [`OpenSdkSlamMapParam`](06-baseline/param.md#opensdkslammapparam) | 基线类：robot.glory.cms.param.SlamMapParam | 参数对象 |
| [`OpenSdkSlotBindParam`](06-baseline/param.md#opensdkslotbindparam) | 基线类：robot.glory.tas.frame.model.fixresource.slot.dto.param.SlotBindParam | 参数对象 |
| [`OpenSdkSlotLayerParam`](06-baseline/param.md#opensdkslotlayerparam) | 基线类：robot.glory.tas.module.status.param.SlotLayerParam | 参数对象 |
| [`OpenSdkStackDetailParam`](06-baseline/param.md#opensdkstackdetailparam) | 基线类：robot.glory.cms.param.StackDetailParam | 参数对象 |
| [`OpenSdkStackLineStatusParam`](06-baseline/param.md#opensdkstacklinestatusparam) | 基线类：robot.glory.tas.module.status.param.StackLineStatusParam | 参数对象 |
| [`OpenSdkStackParam`](06-baseline/param.md#opensdkstackparam) | 基线类：robot.glory.cms.param.StackParam | 参数对象 |
| [`OpenSdkStackStatusParam`](06-baseline/param.md#opensdkstackstatusparam) | 基线类：robot.glory.tas.module.status.param.StackStatusParam | 参数对象 |
| [`OpenSdkStationPlanParam`](06-baseline/param.md#opensdkstationplanparam) | 基线类：robot.glory.cms.common.BaseParam | 参数对象 |
| [`OpenSdkStationPlanParam.Coordinate`](06-baseline/param.md#opensdkstationplanparam-coordinate) | 字段2个: cooX, cooY | 参数对象 |
| [`OpenSdkSubmitParam`](06-baseline/param.md#opensdksubmitparam) | 基线类：robot.glory.tas.frame.model.task.dto.param.SubmitParam | 参数对象 |
| [`OpenSdkSubTaskParam`](06-baseline/param.md#opensdksubtaskparam) | 基线类：robot.glory.cms.common.BaseParam | 参数对象 |
| [`OpenSdkSyncSiteParam`](06-baseline/param.md#opensdksyncsiteparam) | 基线类：robot.glory.tas.frame.msg.v3.api.param.SyncSiteParam | 参数对象 |
| [`OpenSdkTaskChainParam`](06-baseline/param.md#opensdktaskchainparam) | 基线类：robot.glory.tas.module.task.param.TaskChainParam | 参数对象 |
| [`OpenSdkTaskPriority`](06-baseline/param.md#opensdktaskpriority) | 基线类：robot.glory.tas.frame.msg.v3.api.param.TaskPriority | 参数对象 |
| [`OpenSdkTaskPriorityParam`](06-baseline/param.md#opensdktaskpriorityparam) | 基线类：robot.glory.tas.frame.msg.v3.api.param.TaskPriorityParam | 参数对象 |
| [`OpenSdkTaskQueryParam`](06-baseline/param.md#opensdktaskqueryparam) | 基线类：robot.glory.tas.frame.model.task.msg.gbt.api.query.dto.param.TaskQueryParam | 参数对象 |
| [`OpenSdkTypeValue`](06-baseline/param.md#opensdktypevalue) | 基线类：robot.glory.tas.frame.model.fixresource.route.dto.TypeValue | 参数对象 |
| [`OpenSdkBanishResult`](06-baseline/result.md#opensdkbanishresult) | 基线类：robot.glory.tas.frame.model.robot.msg.gbt.zone.dto.result.BanishResult | 结果对象 |
| [`OpenSdkBanishResult.Data`](06-baseline/result.md#opensdkbanishresult-data) | 字段2个: banishCode, extra | 结果对象 |
| [`OpenSdkBaseResult`](06-baseline/result.md#opensdkbaseresult) | 基线类：robot.glory.framework.core.common.BaseResult | 结果对象 |
| [`OpenSdkBlockadeResult`](06-baseline/result.md#opensdkblockaderesult) | 基线类：robot.glory.tas.frame.model.robot.msg.gbt.zone.dto.result.BlockadeResult | 结果对象 |
| [`OpenSdkBlockadeResult.Data`](06-baseline/result.md#opensdkblockaderesult-data) | 字段1个: extra | 结果对象 |
| [`OpenSdkCancelResult`](06-baseline/result.md#opensdkcancelresult) | 基线类：robot.glory.tas.frame.model.task.dto.result.CancelResult | 结果对象 |
| [`OpenSdkCancelResult.Data`](06-baseline/result.md#opensdkcancelresult-data) | 字段2个: robotTaskCode, extra | 结果对象 |
| [`OpenSdkCarrierQueryResult`](06-baseline/result.md#opensdkcarrierqueryresult) | 基线类：robot.glory.tas.frame.model.item.msg.gbt.query.dto.result.CarrierQueryResult | 结果对象 |
| [`OpenSdkCarrierQueryResult.ResultData`](06-baseline/result.md#opensdkcarrierqueryresult-resultdata) | 字段11个: carrierCode, robotTaskCode, siteCode, siteName, x, y, carrierDir, carrierStatus … | 结果对象 |
| [`OpenSdkContinueResult`](06-baseline/result.md#opensdkcontinueresult) | 基线类：robot.glory.tas.frame.model.task.dto.result.ContinueResult | 结果对象 |
| [`OpenSdkContinueResult.Data`](06-baseline/result.md#opensdkcontinueresult-data) | 字段3个: robotTaskCode, nextSeq, extra | 结果对象 |
| [`OpenSdkGroupResult`](06-baseline/result.md#opensdkgroupresult) | 基线类：robot.glory.tas.frame.model.task.dto.result.GroupResult | 结果对象 |
| [`OpenSdkGroupResult.Data`](06-baseline/result.md#opensdkgroupresult-data) | 字段2个: robotTaskCode, extra | 结果对象 |
| [`OpenSdkHomingResult`](06-baseline/result.md#opensdkhomingresult) | 基线类：robot.glory.tas.frame.model.robot.msg.gbt.zone.dto.result.HomingResult | 结果对象 |
| [`OpenSdkHomingResult.Data`](06-baseline/result.md#opensdkhomingresult-data) | 字段3个: homingCode, robotCount, extra | 结果对象 |
| [`OpenSdkPauseResult`](06-baseline/result.md#opensdkpauseresult) | 基线类：robot.glory.tas.frame.model.robot.msg.gbt.zone.dto.result.PauseResult | 结果对象 |
| [`OpenSdkPauseResult.Data`](06-baseline/result.md#opensdkpauseresult-data) | 字段1个: extra | 结果对象 |
| [`OpenSdkPreTaskResult`](06-baseline/result.md#opensdkpretaskresult) | 基线类：robot.glory.tas.frame.model.task.dto.result.PreTaskResult | 结果对象 |
| [`OpenSdkPreTaskResult.Data`](06-baseline/result.md#opensdkpretaskresult-data) | 字段2个: robotTaskCode, extra | 结果对象 |
| [`OpenSdkPriorityResult`](06-baseline/result.md#opensdkpriorityresult) | 基线类：robot.glory.tas.frame.model.task.dto.result.PriorityResult | 结果对象 |
| [`OpenSdkPriorityResult.Data`](06-baseline/result.md#opensdkpriorityresult-data) | 字段2个: robotTaskCode, extra | 结果对象 |
| [`OpenSdkResult`](06-baseline/result.md#opensdkresult) | 基线类：robot.glory.tas.frame.model.common.dto.result.Result | 结果对象 |
| [`OpenSdkResultV3`](06-baseline/result.md#opensdkresultv3) | 基线类：robot.glory.tas.frame.msg.v3.api.result.ResultV3 | 结果对象 |
| [`OpenSdkRobotQueryResult`](06-baseline/result.md#opensdkrobotqueryresult) | 基线类：robot.glory.tas.frame.model.robot.msg.gbt.query.dto.result.RobotQueryResult | 结果对象 |
| [`OpenSdkRobotQueryResult.ResultData`](06-baseline/result.md#opensdkrobotqueryresult-resultdata) | 字段14个: singleRobotCode, robotDir, robotIp, mapCode, battery, x, y, speed … | 结果对象 |
| [`OpenSdkRobotQueryResult.RobotStatus`](06-baseline/result.md#opensdkrobotqueryresult-robotstatus) | 字段7个: abnormal, charging, network, taskable, manual, emergency, extra | 结果对象 |
| [`OpenSdkRobotQueryResult.Warnings`](06-baseline/result.md#opensdkrobotqueryresult-warnings) | 字段6个: taskWarnCode, singleRobotCode, startTime, errorCode, errorMsg, extra | 结果对象 |
| [`OpenSdkRobotResult`](06-baseline/result.md#opensdkrobotresult) | 基线类：robot.glory.tas.frame.model.robot.msg.rcs.send.api.query.result.RobotResult | 结果对象 |
| [`OpenSdkRobotResult.StatusInfo`](06-baseline/result.md#opensdkrobotresult-statusinfo) | 字段19个: amrCode, ip, cooX, cooY, direction, battery, speed, signalLevel … | 结果对象 |
| [`OpenSdkRobotResult.Target`](06-baseline/result.md#opensdkrobotresult-target) | 字段3个: cooX, cooY, distance | 结果对象 |
| [`OpenSdkRobotResult.Alarm`](06-baseline/result.md#opensdkrobotresult-alarm) | 字段2个: mainCode, subCode | 结果对象 |
| [`OpenSdkRobotResult.LmrInfo`](06-baseline/result.md#opensdkrobotresult-lmrinfo) | 字段4个: carrierCode, carrierDir, weight, loadStatus | 结果对象 |
| [`OpenSdkRobotResult.FmrInfo`](06-baseline/result.md#opensdkrobotresult-fmrinfo) | 字段1个: carrierCode | 结果对象 |
| [`OpenSdkRobotResult.CtuInfo`](06-baseline/result.md#opensdkrobotresult-ctuinfo) | 字段2个: actuatorInfo, binList | 结果对象 |
| [`OpenSdkRobotResult.ActuatorInfo`](06-baseline/result.md#opensdkrobotresult-actuatorinfo) | 字段4个: height, carrierCode, binCode, actTheta | 结果对象 |
| [`OpenSdkRobotResult.CmrInfo`](06-baseline/result.md#opensdkrobotresult-cmrinfo) | 字段1个: binList | 结果对象 |
| [`OpenSdkRobotResult.BinList`](06-baseline/result.md#opensdkrobotresult-binlist) | 字段4个: row, column, level, bin | 结果对象 |
| [`OpenSdkRobotResult.Bin`](06-baseline/result.md#opensdkrobotresult-bin) | 字段4个: rowCount, colCount, levelCount, carrierCode | 结果对象 |
| [`OpenSdkRobotResult.LoadStatus`](06-baseline/result.md#opensdkrobotresult-loadstatus) | 字段2个: storageId, status | 结果对象 |
| [`OpenSdkSubmitResult`](06-baseline/result.md#opensdksubmitresult) | 基线类：robot.glory.tas.frame.model.task.dto.result.SubmitResult | 结果对象 |
| [`OpenSdkSubmitResult.Data`](06-baseline/result.md#opensdksubmitresult-data) | 字段2个: robotTaskCode, extra | 结果对象 |
| [`OpenSdkTaskQueryResult`](06-baseline/result.md#opensdktaskqueryresult) | 基线类：robot.glory.tas.frame.model.task.msg.gbt.api.query.dto.result.TaskQueryResult | 结果对象 |
| [`OpenSdkTaskQueryResult.ResultData`](06-baseline/result.md#opensdktaskqueryresult-resultdata) | 字段10个: robotTaskCode, taskType, targetRoute, initPriority, deadline, taskStatus, waring, singleRobotCode … | 结果对象 |
| [`OpenSdkTaskQueryResult.Waring`](06-baseline/result.md#opensdktaskqueryresult-waring) | 字段6个: taskWarnCode, startTime, singleRobotCode, errorCode, errorMsg, extra | 结果对象 |
| [`OpenSdkWcsNotifyResult`](06-baseline/result.md#opensdkwcsnotifyresult) | 基线类：robot.glory.tas.frame.model.eqpt.msg.wcs.spi.result.WcsNotifyResult | 结果对象 |
| [`OpenSdkBasePageVO`](06-baseline/vo.md#opensdkbasepagevo) | 基线类：robot.glory.framework.core.common.BasePageVO | 值对象 |

## 7. 原生对象（`07-native/`）

| 条目 | 说明 | 所属分类 |
| --- | --- | --- |
| [`OpenSdkAmrBusinessStatusDTO`](07-native/dto.md#opensdkamrbusinessstatusdto) | 字段总数 13，继承来源 AmrBusinessStatus | 数据传输对象 |
| [`OpenSdkBinDTO`](07-native/dto.md#opensdkbindto) | 字段总数 35，继承来源 Bin | 数据传输对象 |
| [`OpenSdkBinInfoDTO`](07-native/dto.md#opensdkbininfodto) | 字段总数 3，自身字段 3 个 | 数据传输对象 |
| [`OpenSdkBinStatusDTO`](07-native/dto.md#opensdkbinstatusdto) | 字段总数 23，继承来源 SlotStatus , BinStatus | 数据传输对象 |
| [`OpenSdkCarrierDTO`](07-native/dto.md#opensdkcarrierdto) | 字段总数 13，继承来源 Carrier | 数据传输对象 |
| [`OpenSdkCarrierInfoDTO`](07-native/dto.md#opensdkcarrierinfodto) | 字段总数 3，自身字段 3 个 | 数据传输对象 |
| [`OpenSdkCarrierStatusDTO`](07-native/dto.md#opensdkcarrierstatusdto) | 字段总数 24，继承来源 CarrierStatus | 数据传输对象 |
| [`OpenSdkCarrierTaskDTO`](07-native/dto.md#opensdkcarriertaskdto) | 字段总数 15，继承来源 CarrierTask | 数据传输对象 |
| [`OpenSdkCrossMapTaskDTO`](07-native/dto.md#opensdkcrossmaptaskdto) | 字段总数 18，继承来源 CrossMapTask | 数据传输对象 |
| [`OpenSdkEqptInfoDTO`](07-native/dto.md#opensdkeqptinfodto) | 字段总数 18，自身字段 1 个，继承来源 EqpInfo | 数据传输对象 |
| [`OpenSdkEqptInfoDTO.ExtendParam`](07-native/dto.md#opensdkeqptinfodto-extendparam) | 字段28个: pre, tail, startX, startY, endX, endY, layer, column … | 数据传输对象 |
| [`OpenSdkEqptInfoDTO.Conveyor`](07-native/dto.md#opensdkeqptinfodto-conveyor) | 字段2个: inLine, outLine | 数据传输对象 |
| [`OpenSdkLiftFloorDTO`](07-native/dto.md#opensdkliftfloordto) | 字段总数 20，自身字段 1 个，继承来源 LiftFloor | 数据传输对象 |
| [`OpenSdkLiftFloorInfoDTO`](07-native/dto.md#opensdkliftfloorinfodto) | 字段总数 4，自身字段 4 个 | 数据传输对象 |
| [`OpenSdkLiftFloorStatusDTO`](07-native/dto.md#opensdkliftfloorstatusdto) | 字段总数 11，继承来源 LiftFloorStatus | 数据传输对象 |
| [`OpenSdkMsgRcvDTO`](07-native/dto.md#opensdkmsgrcvdto) | 字段总数 25，继承来源 MsgRcv | 数据传输对象 |
| [`OpenSdkMsgRcvThirdDTO`](07-native/dto.md#opensdkmsgrcvthirddto) | 字段总数 16，继承来源 MsgRcvThird | 数据传输对象 |
| [`OpenSdkMsgSendDTO`](07-native/dto.md#opensdkmsgsenddto) | 字段总数 18，继承来源 MsgSend | 数据传输对象 |
| [`OpenSdkMsgSendThirdDTO`](07-native/dto.md#opensdkmsgsendthirddto) | 字段总数 23，继承来源 MsgSendThird | 数据传输对象 |
| [`OpenSdkResourceApplyDTO`](07-native/dto.md#opensdkresourceapplydto) | 字段总数 18，继承来源 ResourceApply | 数据传输对象 |
| [`OpenSdkSiteDTO`](07-native/dto.md#opensdksitedto) | 字段总数 30，继承来源 Site | 数据传输对象 |
| [`OpenSdkSiteStatusDTO`](07-native/dto.md#opensdksitestatusdto) | 字段总数 21，继承来源 SlotStatus , SiteStatus | 数据传输对象 |
| [`OpenSdkSlotDTO`](07-native/dto.md#opensdkslotdto) | 字段总数 3，自身字段 3 个 | 数据传输对象 |
| [`OpenSdkSlotLayerDTO`](07-native/dto.md#opensdkslotlayerdto) | 字段总数 24，继承来源 SlotLayer | 数据传输对象 |
| [`OpenSdkStackDetailDTO`](07-native/dto.md#opensdkstackdetaildto) | 字段总数 10，继承来源 StackDetail | 数据传输对象 |
| [`OpenSdkStackDTO`](07-native/dto.md#opensdkstackdto) | 字段总数 15，继承来源 Stack | 数据传输对象 |
| [`OpenSdkStackInfoDTO`](07-native/dto.md#opensdkstackinfodto) | 字段总数 3，自身字段 3 个 | 数据传输对象 |
| [`OpenSdkStackLineInfoDTO`](07-native/dto.md#opensdkstacklineinfodto) | 字段总数 4，自身字段 4 个 | 数据传输对象 |
| [`OpenSdkStackLineStatusDTO`](07-native/dto.md#opensdkstacklinestatusdto) | 字段总数 7，继承来源 StackLineStatus | 数据传输对象 |
| [`OpenSdkStackStatusDTO`](07-native/dto.md#opensdkstackstatusdto) | 字段总数 10，继承来源 StackStatus | 数据传输对象 |
| [`OpenSdkSubTaskDTO`](07-native/dto.md#opensdksubtaskdto) | 字段总数 83，继承来源 SubTask | 数据传输对象 |
| [`OpenSdkTaskChainDTO`](07-native/dto.md#opensdktaskchaindto) | 字段总数 40，继承来源 TaskChain | 数据传输对象 |
| [`OpenSdkAmrMeddleModelParam`](07-native/param.md#opensdkamrmeddlemodelparam) | 字段总数 5，自身字段 5 个 | param |
| [`OpenSdkBinModelParam`](07-native/param.md#opensdkbinmodelparam) | 字段总数 4，自身字段 4 个 | param |
| [`OpenSdkCarrierModelParam`](07-native/param.md#opensdkcarriermodelparam) | 字段总数 4，自身字段 4 个 | param |
| [`OpenSdkCarrierTaskModelParam`](07-native/param.md#opensdkcarriertaskmodelparam) | 字段总数 3，自身字段 3 个 | param |
| [`OpenSdkCrossMapTaskModelParam`](07-native/param.md#opensdkcrossmaptaskmodelparam) | 字段总数 3，自身字段 3 个 | param |
| [`OpenSdkEqptInfoModelParam`](07-native/param.md#opensdkeqptinfomodelparam) | 字段总数 3，自身字段 3 个 | param |
| [`OpenSdkLiftFloorModelParam`](07-native/param.md#opensdkliftfloormodelparam) | 字段总数 3，自身字段 3 个 | param |
| [`OpenSdkMsgRcvModelParam`](07-native/param.md#opensdkmsgrcvmodelparam) | 字段总数 3，自身字段 3 个 | param |
| [`OpenSdkMsgRcvThirdModelParam`](07-native/param.md#opensdkmsgrcvthirdmodelparam) | 字段总数 3，自身字段 3 个 | param |
| [`OpenSdkMsgSendModelParam`](07-native/param.md#opensdkmsgsendmodelparam) | 字段总数 3，自身字段 3 个 | param |
| [`OpenSdkMsgSendThirdModelParam`](07-native/param.md#opensdkmsgsendthirdmodelparam) | 字段总数 3，自身字段 3 个 | param |
| [`OpenSdkResourceApplyModelParam`](07-native/param.md#opensdkresourceapplymodelparam) | 字段总数 3，自身字段 3 个 | param |
| [`OpenSdkSlotLayerModelParam`](07-native/param.md#opensdkslotlayermodelparam) | 字段总数 3，自身字段 3 个 | param |
| [`OpenSdkSlotModelParam`](07-native/param.md#opensdkslotmodelparam) | 字段总数 4，自身字段 4 个 | param |
| [`OpenSdkStackLineModelParam`](07-native/param.md#opensdkstacklinemodelparam) | 字段总数 3，自身字段 3 个 | param |
| [`OpenSdkStackModelParam`](07-native/param.md#opensdkstackmodelparam) | 字段总数 3，自身字段 3 个 | param |
| [`OpenSdkSubTaskModelParam`](07-native/param.md#opensdksubtaskmodelparam) | 字段总数 3，自身字段 3 个 | param |
| [`OpenSdkTaskChainModelParam`](07-native/param.md#opensdktaskchainmodelparam) | 字段总数 3，自身字段 3 个 | param |
