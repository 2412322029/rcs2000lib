"""任务管理：任务链管理、子任务单管理、WCS 任务状态及任务详情查询。"""

from __future__ import annotations

from typing import Any

from ..constants import RCMS_WEB, RTAS_WEB
from ._base import ServiceBase, merge_extra, time_pair


class TaskService(ServiceBase):
    # ------------------------------------------------------------------
    # 任务链管理（/job/taskChain）
    # ------------------------------------------------------------------
    def task_chain_status_map(self) -> dict:
        """任务链状态下拉映射（/taskChain/getTaskChainStatusMap）。"""
        return self._post(RTAS_WEB, "/taskChain/getTaskChainStatusMap", {})

    def task_chain_cancel_type_map(self) -> dict:
        return self._post(RTAS_WEB, "/taskChain/getCancelTypeMap", {})

    def task_chain_return_type_map(self) -> dict:
        return self._post(RTAS_WEB, "/taskChain/getReturnTypeMap", {})

    def task_chain_cancel_reason_map(self) -> dict:
        return self._post(RTAS_WEB, "/taskChain/getCancelReasonMap", {})

    def task_chain_list(
        self,
        page_num: int = 1,
        page_size: int = 50,
        sort: str = "",
        *,
        task_chain_code: str = "",
        task_status: str = "",
        amr_code: str = "",
        carrier_code: str = "",
        task_group_code: str = "",
        task_chain_type: str = "",
        map_code: str = "",
        cross_map_resources: str = "",
        need_history: bool | None = None,
        create_time: Any = None,
        end_time: Any = None,
        task_start_time: Any = None,
        **extra,
    ) -> dict:
        """任务链分页查询（POST /rcs/rtas/web/taskChain/list）。"""
        payload = {
            "pageNum": page_num,
            "pageSize": page_size,
            "sort": sort,
            "taskChainCode": task_chain_code,
            "taskStatus": task_status,
            "amrCode": amr_code,
            "carrierCode": carrier_code,
            "taskGroupCode": task_group_code,
            "taskChainType": task_chain_type,
            "mapCode": map_code,
            "crossMapResources": cross_map_resources,
            "createTime": list(create_time) if create_time is not None else [],
            "endTime": list(end_time) if end_time is not None else [],
            "taskStartTime": list(task_start_time) if task_start_time is not None else [],
        }
        if need_history is not None:
            payload["needHistory"] = need_history
        return self._post(RTAS_WEB, "/taskChain/list", merge_extra(payload, extra))

    def task_chain_query_by_business_key(self, payload: dict | None = None, **extra) -> Any:
        return self._post(RTAS_WEB, "/taskChain/queryByBusinessKey", merge_extra(dict(payload or {}), extra))

    def task_chain_query_third_msg(
        self,
        node_id: str = "",
        task_chain_code: str = "",
        display_rcs: int = 0,
        display_wcs: int = 0,
        **extra,
    ) -> Any:
        """任务链交互报文（/taskChain/queryThirdMsg）。"""
        payload = {
            "nodeId": node_id,
            "taskChainCode": task_chain_code,
            "displayRcs": display_rcs,
            "displayWcs": display_wcs,
        }
        return self._post(RTAS_WEB, "/taskChain/queryThirdMsg", merge_extra(payload, extra))

    def task_chain_query_exception_msg(self, business_key: str = "", **extra) -> Any:
        """任务链异常反馈（/taskChain/queryExceptionMsg）。"""
        payload = {"businessKey": business_key}
        return self._post(RTAS_WEB, "/taskChain/queryExceptionMsg", merge_extra(payload, extra))

    def task_chain_query_derive_relation_task(self, task_chain_codes: list[str]) -> Any:
        """查询取消任务时一并影响的关联任务（/taskChain/queryDeriveRelationTask）。"""
        return self._post(RTAS_WEB, "/taskChain/queryDeriveRelationTask", [str(c) for c in task_chain_codes])

    def task_chain_query_device_type(self, task_chain_codes: list[str]) -> dict:
        """查询任务链是否涉及 CMR 车辆（/taskChain/queryDeviceType）。"""
        return self._post(RTAS_WEB, "/taskChain/queryDeviceType", [str(c) for c in task_chain_codes])

    def task_chain_task_progress(self, payload: dict | None = None, **extra) -> Any:
        """任务链/任务进度（/taskChain/taskProgress）。"""
        return self._post(RTAS_WEB, "/taskChain/taskProgress", merge_extra(dict(payload or {}), extra))

    # ------------------------------------------------------------------
    # 任务链详情：流程实例 / 任务分析（/job/taskChain 详情弹窗）
    # ------------------------------------------------------------------
    def process_key_map(self) -> dict:
        return self._post(RTAS_WEB, "/processDefinition/getKeyMap", {})

    def process_definition_get_xml(self, process_definition_id: str) -> dict:
        return self._post(RTAS_WEB, "/processDefinition/getXml", {"id": process_definition_id})

    def process_instance_get(self, process_instance_id: str) -> dict:
        return self._post(RTAS_WEB, "/processInstance/get", {"id": process_instance_id})

    def process_instance_get_activity_instance(self, process_instance_id: str) -> dict:
        return self._post(RTAS_WEB, "/processInstance/getActivityInstance", {"id": process_instance_id})

    def process_instance_get_instance_node_exec_log(self, process_instance_id: str) -> list:
        return self._post(RTAS_WEB, "/processInstance/getInstanceNodeExecLog", {"id": process_instance_id})

    def process_instance_get_jump_to_rwcs_nodes(self) -> dict:
        return self._get(RTAS_WEB, "/processInstance/getJumpToRwcsNodes")

    def process_instance_get_jump_to_rwcs_eqp_code(self, process_instance_id: str, node_code: str) -> dict:
        return self._post(
            RTAS_WEB,
            "/processInstance/getJumpToRwcsEqpCode",
            {"id": process_instance_id, "nodeCode": node_code},
        )

    def cockpit_process_instance_find_called(self, process_instance_id: str) -> list:
        return self._post(RTAS_WEB, "/cockpitProcessInstance/findCalledProcessInstances", {"id": process_instance_id})

    def cockpit_process_instance_find_called_tree(self, process_instance_id: str) -> list:
        return self._post(
            RTAS_WEB,
            "/cockpitProcessInstance/findCalledProcessInstancesTree",
            {"id": process_instance_id},
        )

    def variable_instance_page(
        self,
        process_instance_ids: list[str],
        page_num: int = 1,
        page_size: int = 50,
        **extra,
    ) -> dict:
        payload = {
            "pageNum": page_num,
            "pageSize": page_size,
            "processInstanceIds": [str(i) for i in process_instance_ids],
        }
        return self._post(RTAS_WEB, "/variableInstance/page", merge_extra(payload, extra))

    def cockpit_incident_page(
        self,
        process_instance_ids: list[str],
        page_num: int = 1,
        page_size: int = 50,
        **extra,
    ) -> dict:
        payload = {
            "pageNum": page_num,
            "pageSize": page_size,
            "processInstanceIds": [str(i) for i in process_instance_ids],
        }
        return self._post(RTAS_WEB, "/cockpitIncident/page", merge_extra(payload, extra))

    def job_definition_page(
        self,
        process_instance_id: str,
        page_num: int = 1,
        page_size: int = 50,
        **extra,
    ) -> dict:
        payload = {"pageNum": page_num, "pageSize": page_size, "processInstanceId": process_instance_id}
        return self._post(RTAS_WEB, "/job/page", merge_extra(payload, extra))

    def job_get_stacktrace(self, config_id: str) -> str:
        return self._post(RTAS_WEB, "/job/getStacktrace", {"id": config_id})

    def exception_analyse_query_by_cache_msg(self, payload: dict | None = None, **extra) -> Any:
        return self._post(RTAS_WEB, "/exceptionAnalyse/queryByCacheMsg", merge_extra(dict(payload or {}), extra))

    def exception_analyse_query_analyse_param(self, payload: dict | None = None, **extra) -> Any:
        """按任务编码分析参数（/exceptionAnalyse/queryAnalyseParam）。"""
        return self._post(RTAS_WEB, "/exceptionAnalyse/queryAnalyseParam", merge_extra(dict(payload or {}), extra))

    def exception_analyse(self, payload: dict | None = None, **extra) -> Any:
        """异常分析（/exceptionAnalyse/analyse）。"""
        return self._post(RTAS_WEB, "/exceptionAnalyse/analyse", merge_extra(dict(payload or {}), extra))

    def exception_analyse_one_key(self, task_chain_code: str, **extra) -> Any:
        payload = {"taskChainCode": task_chain_code}
        return self._post(RTAS_WEB, "/exceptionAnalyse/oneKeyAnalyse", merge_extra(payload, extra))

    def exception_analyse_carrier_info(self, payload: dict | None = None, **extra) -> Any:
        return self._post(RTAS_WEB, "/exceptionAnalyse/getCarrierInfo", merge_extra(dict(payload or {}), extra))

    def exception_analyse_site_info(self, payload: dict | None = None, **extra) -> Any:
        return self._post(RTAS_WEB, "/exceptionAnalyse/getSiteInfo", merge_extra(dict(payload or {}), extra))

    def exception_analyse_bin_info(self, payload: dict | None = None, **extra) -> Any:
        return self._post(RTAS_WEB, "/exceptionAnalyse/getBinInfo", merge_extra(dict(payload or {}), extra))

    def exception_analyse_lift_info(self, payload: dict | None = None, **extra) -> Any:
        return self._post(RTAS_WEB, "/exceptionAnalyse/getLiftInfo", merge_extra(dict(payload or {}), extra))

    def exception_analyse_stack_info(self, payload: dict | None = None, **extra) -> Any:
        return self._post(RTAS_WEB, "/exceptionAnalyse/getStackInfo", merge_extra(dict(payload or {}), extra))

    def exception_analyse_slot_category(self, payload: dict | None = None, **extra) -> Any:
        return self._post(RTAS_WEB, "/exceptionAnalyse/getSlotCategory", merge_extra(dict(payload or {}), extra))

    # ------------------------------------------------------------------
    # 子任务单管理（/job/subTask）
    # ------------------------------------------------------------------
    def sub_task_find_task_status(self) -> dict:
        return self._post(RTAS_WEB, "/subTask/findTaskStatus", {})

    def sub_task_page(
        self,
        page_num: int = 1,
        page_size: int = 50,
        sort: str = "",
        *,
        map_code: str = "",
        task_chain_code: str = "",
        sub_task_code: str = "",
        task_status: str = "",
        item_code: str = "",
        start_slot_code: str = "",
        end_slot_code: str = "",
        amr_code: str = "",
        carrier_code: str = "",
        create_time: Any = None,
        start_time: Any = "",
        end_time: Any = "",
        task_chain_type: str = "",
        need_history: bool | None = None,
        **extra,
    ) -> dict:
        """子任务单分页查询（POST /rcs/rtas/web/subTask/page）。"""
        payload = {
            "pageNum": page_num,
            "pageSize": page_size,
            "sort": sort,
            "mapCode": map_code,
            "taskChainCode": task_chain_code,
            "subTaskCode": sub_task_code,
            "taskStatus": task_status,
            "itemCode": item_code,
            "startSlotCode": start_slot_code,
            "endSlotCode": end_slot_code,
            "amrCode": amr_code,
            "carrierCode": carrier_code,
            "createTime": list(create_time) if create_time is not None else [],
            "startTime": start_time,
            "endTime": end_time,
            "taskChainType": task_chain_type,
        }
        if need_history is not None:
            payload["needHistory"] = need_history
        return self._post(RTAS_WEB, "/subTask/page", merge_extra(payload, extra))

    def sub_task_get_by_task_chain(
        self,
        task_chain_code: str,
        page_num: int = 1,
        page_size: int = 50,
        **extra,
    ) -> dict:
        """任务链详情里的子任务列表（/subTask/getByTaskChainCode）。"""
        payload = {"taskChainCode": task_chain_code, "pageNum": page_num, "pageSize": page_size}
        return self._post(RTAS_WEB, "/subTask/getByTaskChainCode", merge_extra(payload, extra))

    def sub_task_check_replace_amr(self, sub_task_code: str) -> Any:
        """检查子任务是否允许换车（POST /subTask/checkReplaceAgv?subTaskCode=）。"""
        return self._post(RTAS_WEB, f"/subTask/checkReplaceAgv?subTaskCode={sub_task_code}")

    def sub_task_get_rcs_server(self, map_code: str) -> dict:
        """按地图查询 RCS 服务（POST /subTask/getRcsServerByMapCode?mapCode=）。"""
        return self._post(RTAS_WEB, f"/subTask/getRcsServerByMapCode?mapCode={map_code}")

    def sub_task_analyze(self, payload: dict | None = None, **extra) -> Any:
        """子任务异常分析（/subTask/analyzeTask）。"""
        return self._post(RTAS_WEB, "/subTask/analyzeTask", merge_extra(dict(payload or {}), extra))

    def sub_task_analyze_sub_tasks(self, payload: dict | None = None, **extra) -> Any:
        """子任务分析（/subTask/analyzeSubTasks）。"""
        return self._post(RTAS_WEB, "/subTask/analyzeSubTasks", merge_extra(dict(payload or {}), extra))

    def sub_task_check_count(self, payload: dict | None = None, **extra) -> Any:
        return self._post(RTAS_WEB, "/subTask/checkSubTaskCount", merge_extra(dict(payload or {}), extra))

    def sub_task_download(self, payload: dict | None = None, **extra) -> bytes:
        """导出子任务单（/subTask/download，返回 xlsx 字节）。"""
        return self._download(RTAS_WEB, "/subTask/download", merge_extra(dict(payload or {}), extra))

    def sub_task_carrier_types(self) -> dict:
        """子任务筛选的载具类型（/lift/getCarrierTypeList）。"""
        return self._post(RCMS_WEB, "/lift/getCarrierTypeList", {})

    def sub_task_amr_types(self) -> dict:
        """子任务筛选的 AMR 类型（/lift/getAmrTypeList）。"""
        return self._post(RCMS_WEB, "/lift/getAmrTypeList", {})

    # ------------------------------------------------------------------
    # WCS 任务状态（/job/taskStatus）
    # ------------------------------------------------------------------
    def wcs_task_state_page(
        self,
        page_num: int = 1,
        page_size: int = 50,
        sort: str = "",
        *,
        device_index: str = "",
        device_type: str = "",
        wcs_code: str = "",
        **extra,
    ) -> dict:
        """WCS 任务状态分页（/taskState/findTaskState）。"""
        if not wcs_code:
            servers = self.wcs_task_servers()
            if isinstance(servers, dict) and servers:
                wcs_code = str(next(iter(servers)))
        payload = {
            "pageNum": page_num,
            "pageSize": page_size,
            "sort": sort,
            "deviceIndex": device_index,
            "deviceType": device_type,
            "wcsCode": wcs_code,
        }
        return self._post(RTAS_WEB, "/taskState/findTaskState", merge_extra(payload, extra))

    def wcs_task_device_types(self) -> dict:
        return self._post(RTAS_WEB, "/taskState/findDeviceType", {})

    def wcs_task_servers(self) -> dict:
        return self._post(RTAS_WEB, "/taskState/getWcsServerList", {})

    def wcs_task_device_types_for_task(self, payload: dict | None = None, **extra) -> Any:
        return self._post(RTAS_WEB, "/taskState/findDeviceType4WcsTask", merge_extra(dict(payload or {}), extra))
