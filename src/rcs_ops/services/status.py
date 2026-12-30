"""模型状态：资源排队、货架/料箱/站点/仓位/巷道/堆叠/电梯/充电桩/AMR 业务状态。"""

from __future__ import annotations

from typing import Any

from ..constants import RCMS_WEB, RTAS_WEB
from ._base import ServiceBase, merge_extra, time_pair


class StatusService(ServiceBase):
    # ------------------------------------------------------------------
    # 模型状态公共查询
    # ------------------------------------------------------------------
    def map_codes(self) -> dict:
        return self._post(RTAS_WEB, "/modelStatus/getMapCodeList", {})

    def execute_statuses(self) -> dict:
        return self._post(RTAS_WEB, "/modelStatus/getExecuteStatus", {})

    def lift_statuses(self) -> dict:
        return self._post(RTAS_WEB, "/modelStatus/getLiftStatus", {})

    def ef_statuses(self) -> dict:
        return self._post(RTAS_WEB, "/modelStatus/getEfStatus", {})

    def lock_statuses(self) -> dict:
        return self._post(RTAS_WEB, "/modelStatus/getLockStatus", {})

    def stack_lock_types(self) -> dict:
        return self._post(RTAS_WEB, "/modelStatus/getStackLockType", {})

    def amr_business_execute_statuses(self) -> dict:
        return self._post(RTAS_WEB, "/modelStatus/getAmrBusinessExecuteStatus", {})

    def pod_types(self, carrier_category: str = "", **extra) -> dict:
        payload = {"carrierCategory": carrier_category}
        return self._post(RCMS_WEB, "/carrierType/findAllPodType", merge_extra(payload, extra))

    def box_types(self, **extra) -> dict:
        return self._post(RCMS_WEB, "/carrierType/findAllBoxType", merge_extra({}, extra))

    def show_areas_by_map(self, map_code: str = "") -> dict:
        return self._post(RCMS_WEB, "/area/findShowAreaByMapCode", {"mapCode": map_code})

    # ------------------------------------------------------------------
    # 资源排队（/status/resourceApply）
    # ------------------------------------------------------------------
    def resource_apply_page(
        self,
        page_num: int = 1,
        page_size: int = 50,
        sort: str = "",
        *,
        param_serial: str = "",
        resource_apply_code: str = "",
        task_chain_code: str = "",
        sub_task_code: str = "",
        apply_type: str = "",
        apply_status: str = "",
        trigger_message: str = "",
        create_time: Any = None,
        start_time: Any = "",
        end_time: Any = "",
        **extra,
    ) -> dict:
        payload = {
            "paramSerial": param_serial,
            "resourceApplyCode": resource_apply_code,
            "taskChainCode": task_chain_code,
            "subTaskCode": sub_task_code,
            "applyType": apply_type,
            "applyStatus": apply_status,
            "triggerMessage": trigger_message,
            "createTime": list(create_time) if create_time is not None else [],
            "startTime": start_time,
            "endTime": end_time,
            "pageNum": page_num,
            "pageSize": page_size,
            "sort": sort,
        }
        return self._post(RTAS_WEB, "/resourceApply/page", merge_extra(payload, extra))

    def resource_apply_type_map(self) -> dict:
        return self._post(RTAS_WEB, "/resourceApply/getApplyTypeMap", {})

    def resource_apply_status_map(self) -> dict:
        return self._post(RTAS_WEB, "/resourceApply/getApplyStatusMap", {})

    # ------------------------------------------------------------------
    # 货架状态（/status/podStatus）
    # ------------------------------------------------------------------
    def pod_status_page(
        self,
        page_num: int = 1,
        page_size: int = 50,
        sort: str = "",
        *,
        carrier_code: str = "",
        carrier_name: str = "",
        carrier_type: str = "",
        carrier_category: str = "",
        execute_status: str = "",
        lock_source: str = "",
        slot_code: str = "",
        map_code: str = "",
        lift_status: str = "",
        ef_status: str = "",
        data_label: str = "",
        **extra,
    ) -> dict:
        payload = {
            "carrierCode": carrier_code,
            "carrierName": carrier_name,
            "carrierType": carrier_type,
            "carrierCategory": carrier_category,
            "executeStatus": execute_status,
            "lockSource": lock_source,
            "slotCode": slot_code,
            "mapCode": map_code,
            "liftStatus": lift_status,
            "efStatus": ef_status,
            "dataLabel": data_label,
            "pageNum": page_num,
            "pageSize": page_size,
            "sort": sort,
        }
        return self._post(RTAS_WEB, "/modelStatus/queryPodStatusInfo", merge_extra(payload, extra))

    # ------------------------------------------------------------------
    # 料箱状态（/status/boxStatus）
    # ------------------------------------------------------------------
    def box_status_page(
        self,
        page_num: int = 1,
        page_size: int = 50,
        sort: str = "",
        *,
        carrier_code: str = "",
        carrier_name: str = "",
        carrier_type: str = "",
        execute_status: str = "",
        lock_source: str = "",
        slot_code: str = "",
        map_code: str = "",
        lift_status: str = "",
        ef_status: str = "",
        data_label: str = "",
        **extra,
    ) -> dict:
        payload = {
            "carrierCode": carrier_code,
            "carrierName": carrier_name,
            "carrierType": carrier_type,
            "executeStatus": execute_status,
            "lockSource": lock_source,
            "slotCode": slot_code,
            "mapCode": map_code,
            "liftStatus": lift_status,
            "efStatus": ef_status,
            "dataLabel": data_label,
            "pageNum": page_num,
            "pageSize": page_size,
            "sort": sort,
        }
        return self._post(RTAS_WEB, "/modelStatus/queryBoxStatusInfo", merge_extra(payload, extra))

    # ------------------------------------------------------------------
    # 站点状态（/status/siteStatus）
    # ------------------------------------------------------------------
    def site_status_page(
        self,
        page_num: int = 1,
        page_size: int = 50,
        sort: str = "",
        *,
        ind_lock: str = "",
        map_code: str = "",
        lock_source: str = "",
        carrier_code: str = "",
        carrier_type: str = "",
        carrier_category: str = "",
        site_code: str = "",
        site_name: str = "",
        area_code: str = "",
        **extra,
    ) -> dict:
        payload = {
            "indLock": ind_lock,
            "mapCode": map_code,
            "lockSource": lock_source,
            "carrierCode": carrier_code,
            "carrierType": carrier_type,
            "carrierCategory": carrier_category,
            "pageNum": page_num,
            "pageSize": page_size,
            "siteCode": site_code,
            "siteName": site_name,
            "areaCode": area_code,
            "sort": sort,
        }
        return self._post(RTAS_WEB, "/modelStatus/querySiteStatusInfo", merge_extra(payload, extra))

    # ------------------------------------------------------------------
    # 仓位状态（/status/binStatus）
    # ------------------------------------------------------------------
    def bin_status_page(
        self,
        page_num: int = 1,
        page_size: int = 50,
        *,
        bin_code: str = "",
        bin_name: str = "",
        map_code: str = "",
        area_code: str = "",
        carrier_code: str = "",
        carrier_type: str = "",
        carrier_category: str = "",
        lock_source: str = "",
        sort_order: str = "",
        ind_lock: str = "",
        empty_full_status: str = "",
        storage_code: str = "",
        sort: str = "binCode asc",
        **extra,
    ) -> dict:
        payload = {
            "binCode": bin_code,
            "binName": bin_name,
            "mapCode": map_code,
            "areaCode": area_code,
            "carrierCode": carrier_code,
            "carrierType": carrier_type,
            "carrierCategory": carrier_category,
            "lockSource": lock_source,
            "pageNum": page_num,
            "pageSize": page_size,
            "sortOrder": sort_order,
            "indLock": ind_lock,
            "emptyFullStatus": empty_full_status,
            "storageCode": storage_code,
            "sort": sort,
        }
        return self._post(RTAS_WEB, "/modelStatus/queryBinStatusInfo", merge_extra(payload, extra))

    # ------------------------------------------------------------------
    # 巷道状态（/status/stackStatus）
    # ------------------------------------------------------------------
    def stack_status_page(
        self,
        page_num: int = 1,
        page_size: int = 50,
        sort: str = "",
        *,
        stack_code: str = "",
        stack_name: str = "",
        map_code: str = "",
        in_out_lock: str = "",
        site_code: str = "",
        label_value: str = "",
        lock_source: str = "",
        **extra,
    ) -> dict:
        payload = {
            "stackCode": stack_code,
            "stackName": stack_name,
            "mapCode": map_code,
            "inOutLock": in_out_lock,
            "siteCode": site_code,
            "labelValue": label_value,
            "lockSource": lock_source,
            "pageNum": page_num,
            "pageSize": page_size,
            "sort": sort,
        }
        return self._post(RTAS_WEB, "/modelStatus/queryStackStatusInfo", merge_extra(payload, extra))

    # ------------------------------------------------------------------
    # 堆叠状态（/status/slotLayer）
    # ------------------------------------------------------------------
    def slot_layer_page(
        self,
        page_num: int = 1,
        page_size: int = 50,
        sort: str = "",
        *,
        slot_layer_code: str = "",
        map_code: str = "",
        carrier_code: str = "",
        carrier_type: str = "",
        carrier_category: str = "",
        lock_source: str = "",
        slot_code: str = "",
        sub_lock_source: str = "",
        in_out_lock: str = "",
        execute_status: str = "",
        sort_order: str = "",
        ind_lock: str = "",
        **extra,
    ) -> dict:
        payload = {
            "slotLayerCode": slot_layer_code,
            "mapCode": map_code,
            "carrierCode": carrier_code,
            "carrierType": carrier_type,
            "carrierCategory": carrier_category,
            "lockSource": lock_source,
            "slotCode": slot_code,
            "subLockSource": sub_lock_source,
            "inOutLock": in_out_lock,
            "executeStatus": execute_status,
            "pageNum": page_num,
            "pageSize": page_size,
            "sortOrder": sort_order,
            "indLock": ind_lock,
            "sort": sort,
        }
        return self._post(RTAS_WEB, "/modelStatus/querySlotLayerInfo", merge_extra(payload, extra))

    # ------------------------------------------------------------------
    # 电梯状态（/status/liftStatus）
    # ------------------------------------------------------------------
    def lift_status_page(
        self,
        page_num: int = 1,
        page_size: int = 50,
        sort: str = "",
        *,
        lift_code: str = "",
        lift_name: str = "",
        sort_order: str = "",
        **extra,
    ) -> dict:
        payload = {
            "liftCode": lift_code,
            "liftName": lift_name,
            "pageNum": page_num,
            "pageSize": page_size,
            "sortOrder": sort_order,
            "sort": sort,
        }
        return self._post(RTAS_WEB, "/modelStatus/queryLiftFloorStatusInfo", merge_extra(payload, extra))

    # ------------------------------------------------------------------
    # 充电桩状态（/status/chargePileStatus）
    # ------------------------------------------------------------------
    def charge_pile_status_page(
        self,
        page_num: int = 1,
        page_size: int = 50,
        sort: str = "",
        *,
        charge_pile_code: str = "",
        amr_code: str = "",
        cross_floor_task_code: str = "",
        map_code: str = "",
        amr_map_code: str = "",
        task_create_time: Any = None,
        start_task_create_time: Any = "",
        end_task_create_time: Any = "",
        **extra,
    ) -> dict:
        pair = time_pair(task_create_time)
        if pair and not start_task_create_time and not end_task_create_time:
            start_task_create_time, end_task_create_time = pair
        payload = {
            "chargePileCode": charge_pile_code,
            "amrCode": amr_code,
            "crossFloorTaskCode": cross_floor_task_code,
            "mapCode": map_code,
            "amrMapCode": amr_map_code,
            "taskCreateTime": list(task_create_time) if task_create_time is not None else [],
            "startTaskCreateTime": start_task_create_time,
            "endTaskCreateTime": end_task_create_time,
            "pageNum": page_num,
            "pageSize": page_size,
            "sort": sort,
        }
        return self._post(RTAS_WEB, "/chargePileStatus/page", merge_extra(payload, extra))

    # ------------------------------------------------------------------
    # AMR 业务状态（/status/amrBusinessStatus）
    # ------------------------------------------------------------------
    def amr_business_status_page(
        self,
        page_num: int = 1,
        page_size: int = 50,
        sort: str = "",
        *,
        amr_code: str = "",
        current_map_code: str = "",
        execute_status: str = "",
        lock_source: str = "",
        sub_lock_source: str = "",
        slot_code: str = "",
        data_label: str = "",
        sort_order: str = "",
        **extra,
    ) -> dict:
        payload = {
            "amrCode": amr_code,
            "currentMapCode": current_map_code,
            "executeStatus": execute_status,
            "lockSource": lock_source,
            "subLockSource": sub_lock_source,
            "slotCode": slot_code,
            "dataLabel": data_label,
            "pageNum": page_num,
            "pageSize": page_size,
            "sortOrder": sort_order,
            "sort": sort,
        }
        return self._post(RTAS_WEB, "/modelStatus/queryAmrBusinessStatusInfo", merge_extra(payload, extra))
