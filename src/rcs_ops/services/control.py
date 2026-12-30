"""控制调度页面中的查询接口：控制干预、任务调度、异常处理、配置查询、资源关系。"""

from __future__ import annotations

from typing import Any

from ..constants import RCMS_WEB, RTAS_WEB
from ._base import ServiceBase, merge_extra


class ControlService(ServiceBase):
    # ------------------------------------------------------------------
    # 控制干预（/control/amrControl）
    # ------------------------------------------------------------------
    def amr_control_query_amr_info(self, payload: dict | None = None, **extra) -> Any:
        """查询 AMR 信息（/amrMeddle/queryAmrInfo）。"""
        return self._post(RTAS_WEB, "/amrMeddle/queryAmrInfo", merge_extra(dict(payload or {}), extra))

    # ------------------------------------------------------------------
    # 任务调度 / 异常处理 公共选项
    # ------------------------------------------------------------------
    def find_device_type(self) -> dict:
        return self._post(RTAS_WEB, "/schedule/findDeviceType", {})

    def get_wcs_server_list(self) -> dict:
        return self._post(RTAS_WEB, "/schedule/getWcsServerList", {})

    def process_key_map(self) -> dict:
        return self._post(RTAS_WEB, "/processDefinition/getKeyMap", {})

    # ------------------------------------------------------------------
    # 配置查询（/control/configSearch）
    # ------------------------------------------------------------------
    def config_share(self) -> dict:
        """共享配置查询（/configSearch/share）。"""
        return self._post(RTAS_WEB, "/configSearch/share", {})

    def config_query_eqpt_msg(self, eqpt_code: str = "", task_count: int = 10, **extra) -> Any:
        """设备报文查询（/configSearch/queryEqptMsg）。"""
        payload = {"eqptCode": eqpt_code, "taskCount": task_count}
        return self._post(RTAS_WEB, "/configSearch/queryEqptMsg", merge_extra(payload, extra))

    def config_query_eqpt_info(self, eqpt_code: str = "", task_count: int = 10, **extra) -> Any:
        """设备信息查询（/configSearch/queryEqptInfo）。"""
        payload = {"eqptCode": eqpt_code, "taskCount": task_count}
        return self._post(RTAS_WEB, "/configSearch/queryEqptInfo", merge_extra(payload, extra))

    def config_export(self, payload: dict | None = None, **extra) -> bytes:
        """导出配置压缩包（/exportData/downloadForRoboMirror，返回 zip 字节）。"""
        return self._download(RCMS_WEB, "/exportData/downloadForRoboMirror", merge_extra(dict(payload or {}), extra))

    def rwcs_status(self) -> Any:
        """RWCS 状态（GET /externalDevice/getRwcsStatus）。"""
        return self._get(RCMS_WEB, "/externalDevice/getRwcsStatus")

    # ------------------------------------------------------------------
    # 资源关系（/control/resourceRelation）
    # ------------------------------------------------------------------
    def resource_relation_page(
        self,
        page_num: int = 1,
        page_size: int = 50,
        sort: str = "",
        *,
        relation_type: str = "",
        map_code: str = "",
        from_resource_type: str = "",
        from_resource_code: str = "",
        to_resource_type: str = "",
        to_resource_code: str = "",
        **extra,
    ) -> dict:
        payload = {
            "relationType": relation_type,
            "mapCode": map_code,
            "fromResourceType": from_resource_type,
            "fromResourceCode": from_resource_code,
            "toResourceType": to_resource_type,
            "toResourceCode": to_resource_code,
            "pageNum": page_num,
            "pageSize": page_size,
            "sort": sort,
        }
        return self._post(RCMS_WEB, "/relation/page", merge_extra(payload, extra))

    def maps(self) -> dict:
        return self._post(RCMS_WEB, "/elcMap/findAllList4Ddl", {})
