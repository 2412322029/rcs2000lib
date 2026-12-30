"""运营管理页面共用的下拉选项 / 元数据查询。"""

from __future__ import annotations

from ..constants import RCMS_WEB, RTAS_WEB
from ._base import ServiceBase, merge_extra


class LookupService(ServiceBase):
    def maps(self) -> dict:
        """地图字典：mapCode -> mapName（/elcMap/findAllList4Ddl）。"""
        return self._post(RCMS_WEB, "/elcMap/findAllList4Ddl", {})

    def model_status_maps(self) -> dict:
        """模型状态页面使用的地图列表（/modelStatus/getMapCodeList）。"""
        return self._post(RTAS_WEB, "/modelStatus/getMapCodeList", {})

    def process_key_map(self) -> dict:
        """流程定义 key -> 中文名（/processDefinition/getKeyMap）。"""
        return self._post(RTAS_WEB, "/processDefinition/getKeyMap", {})

    def device_types(self) -> dict:
        """通用设备类型（/schedule/findDeviceType）。"""
        return self._post(RTAS_WEB, "/schedule/findDeviceType", {})

    def wcs_server_list(self) -> dict:
        """通用 WCS 服务列表（/schedule/getWcsServerList）。"""
        return self._post(RTAS_WEB, "/schedule/getWcsServerList", {})

    def available_amr_types(self) -> dict:
        """可用 AMR 类型（GET /amrType/findAvailableAmrType）。"""
        return self._get(RCMS_WEB, "/amrType/findAvailableAmrType")

    def amr_categories(self) -> dict:
        """AMR 类别（/amrType/findAMRCategory）。"""
        return self._post(RCMS_WEB, "/amrType/findAMRCategory", {})

    def all_amr(self) -> list:
        """全部 AMR（/amr/findAllAmr）。"""
        return self._post(RCMS_WEB, "/amr/findAllAmr")

    def lift_amr_types(self) -> dict:
        """电梯页 AMR 类型选项（/lift/getAmrTypeList）。"""
        return self._post(RCMS_WEB, "/lift/getAmrTypeList", {})

    def lift_carrier_types(self) -> dict:
        """电梯页载具类型选项（/lift/getCarrierTypeList）。"""
        return self._post(RCMS_WEB, "/lift/getCarrierTypeList", {})

    def pod_types(self, carrier_category: str = "", **extra) -> dict:
        """载荷类型（/carrierType/findAllPodType）。"""
        payload = {"carrierCategory": carrier_category}
        return self._post(RCMS_WEB, "/carrierType/findAllPodType", merge_extra(payload, extra))

    def box_types(self, **extra) -> dict:
        """料箱类型（/carrierType/findAllBoxType）。"""
        return self._post(RCMS_WEB, "/carrierType/findAllBoxType", merge_extra({}, extra))

    def show_areas_by_map(self, map_code: str = "") -> dict:
        """地图下展示区域（/area/findShowAreaByMapCode）。"""
        return self._post(RCMS_WEB, "/area/findShowAreaByMapCode", {"mapCode": map_code})
