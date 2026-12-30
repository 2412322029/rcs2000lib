"""日志管理：操作日志、接口日志、历史地图、SLAM 地图版本、告警数据。"""

from __future__ import annotations

from typing import Any

from ..constants import RCMS_WEB
from ._base import ServiceBase, merge_extra, time_pair


class LogService(ServiceBase):
    # ------------------------------------------------------------------
    # 操作日志（/log/operate）
    # ------------------------------------------------------------------
    def operate_log_page(
        self,
        page_num: int = 1,
        page_size: int = 50,
        sort: str = "",
        *,
        oper_user: str = "",
        ip: str = "",
        oper_act: str = "",
        oper_result: str = "",
        oper_content: str = "",
        oper_module: str = "",
        oper_date: Any = None,
        oper_begin_date: Any = "",
        oper_end_date: Any = "",
        result_flag: str = "",
        **extra,
    ) -> dict:
        pair = time_pair(oper_date)
        if pair and not oper_begin_date and not oper_end_date:
            oper_begin_date, oper_end_date = pair
        payload = {
            "operUser": oper_user,
            "ip": ip,
            "operAct": oper_act,
            "operResult": oper_result,
            "operContent": oper_content,
            "operModule": oper_module,
            "operDate": list(oper_date) if oper_date is not None else [],
            "pageNum": page_num,
            "operBeginDate": oper_begin_date,
            "operEndDate": oper_end_date,
            "resultFlag": result_flag,
            "pageSize": page_size,
            "sort": sort,
        }
        return self._post(RCMS_WEB, "/log/operate/page", merge_extra(payload, extra))

    def operate_act_options(self) -> dict:
        return self._post(RCMS_WEB, "/log/operate/getOperAct", {})

    def operate_module_options(self) -> Any:
        return self._post(RCMS_WEB, "/log/operate/getOperModule", {})

    def operate_year_age_options(self) -> dict:
        return self._post(RCMS_WEB, "/log/operate/getYearAge", {})

    def operate_interval_time(self) -> dict:
        return self._post(RCMS_WEB, "/log/operate/getIntervalTime", {})

    # ------------------------------------------------------------------
    # 接口日志（/log/interface）
    # ------------------------------------------------------------------
    def interface_log_page(
        self,
        page_num: int = 1,
        page_size: int = 50,
        sort: str = "",
        *,
        terminal_id: str = "",
        consumer: str = "",
        result_flag: str = "",
        inter_method: str = "",
        input_params: str = "",
        provider: str = "",
        exec_date: Any = None,
        oper_begin_date: Any = "",
        oper_end_date: Any = "",
        **extra,
    ) -> dict:
        pair = time_pair(exec_date)
        if pair and not oper_begin_date and not oper_end_date:
            oper_begin_date, oper_end_date = pair
        payload = {
            "terminalId": terminal_id,
            "consumer": consumer,
            "resultFlag": result_flag,
            "interMethod": inter_method,
            "inputParams": input_params,
            "provider": provider,
            "execDate": list(exec_date) if exec_date is not None else [],
            "operBeginDate": oper_begin_date,
            "operEndDate": oper_end_date,
            "pageNum": page_num,
            "pageSize": page_size,
            "sort": sort,
        }
        return self._post(RCMS_WEB, "/log/interface/page", merge_extra(payload, extra))

    def interface_client_type_options(self) -> dict:
        return self._post(RCMS_WEB, "/log/getClientTypeOptions", {})

    # ------------------------------------------------------------------
    # 历史地图（/log/hisElcMap）
    # ------------------------------------------------------------------
    def his_elc_map_page(
        self,
        page_num: int = 1,
        page_size: int = 50,
        sort: str = "",
        *,
        map_code: str = "",
        **extra,
    ) -> dict:
        payload = {"pageNum": page_num, "pageSize": page_size, "sort": sort, "mapCode": map_code}
        return self._post(RCMS_WEB, "/elcMap/hisElcMapList", merge_extra(payload, extra))

    def his_elc_map_analyse(self, map_code: str) -> Any:
        """分析历史地图内容（/elcMap/analyseElcMap）。"""
        return self._post(RCMS_WEB, "/elcMap/analyseElcMap", {"mapCode": map_code}, timeout=120.0)

    def his_elc_map_download(self, history_id: Any) -> bytes:
        """下载历史地图内容（GET /elcMap/exportHisContent?id=）。"""
        return self._download_get(RCMS_WEB, "/elcMap/exportHisContent", params={"id": history_id})

    # ------------------------------------------------------------------
    # SLAM 地图版本（/log/slamMapVersion）
    # ------------------------------------------------------------------
    def slam_map_version_page(
        self,
        page_num: int = 1,
        page_size: int = 50,
        sort: str = "",
        *,
        elc_map_code: str = "",
        **extra,
    ) -> dict:
        payload = {"elcMapCode": elc_map_code, "pageNum": page_num, "pageSize": page_size, "sort": sort}
        return self._post(RCMS_WEB, "/slamMap/pageVersion", merge_extra(payload, extra))

    def slam_map_list_version(
        self,
        slam_map_code: str = "",
        nav_type: str = "",
        slam_map_version_code: str = "",
        **extra,
    ) -> Any:
        payload = {
            "slamMapCode": slam_map_code,
            "navType": nav_type,
            "slamMapVersionCode": slam_map_version_code,
        }
        return self._post(RCMS_WEB, "/slamMap/listVersion", merge_extra(payload, extra))

    def slam_map_list_nav_type(self) -> dict:
        return self._post(RCMS_WEB, "/slamMap/listNavType", {})

    # ------------------------------------------------------------------
    # 告警数据（/log/alarmLog）
    # ------------------------------------------------------------------
    def alarm_log_page(
        self,
        page_num: int = 1,
        page_size: int = 50,
        *,
        alarm_module: int = 1,
        alarm_classification_str: str = "0,2",
        alarm_type: str = "",
        alarm_status: str = "",
        is_trouble: Any = "",
        map_code: str = "",
        source_code: str = "",
        sort: str = "",
        begin_date: Any = None,
        begin_start_date: Any = "",
        begin_end_date: Any = "",
        **extra,
    ) -> dict:
        pair = time_pair(begin_date)
        if pair and not begin_start_date and not begin_end_date:
            begin_start_date, begin_end_date = pair
        payload = {
            "alarmModule": alarm_module,
            "alarmClassificationStr": alarm_classification_str,
            "alarmType": alarm_type,
            "alarmStatus": alarm_status,
            "isTrouble": is_trouble,
            "mapCode": map_code,
            "sourceCode": source_code,
            "sort": sort,
            "beginDate": list(begin_date) if begin_date is not None else [],
            "beginStartDate": begin_start_date,
            "beginEndDate": begin_end_date,
            "pageNum": page_num,
            "pageSize": page_size,
        }
        return self._post(RCMS_WEB, "/alarmLog/page", merge_extra(payload, extra))

    def alarm_type_tree(self, alarm_module: int = 1) -> list:
        """告警类型树（GET /alarmLog/alarmTypeTree?alarmModule=）。"""
        return self._get(RCMS_WEB, "/alarmLog/alarmTypeTree", params={"alarmModule": alarm_module})

    def alarm_log_check_count(self, payload: dict | None = None, **extra) -> Any:
        return self._post(RCMS_WEB, "/alarmLog/checkAlarmLogCount", merge_extra(dict(payload or {}), extra))

    def alarm_log_download(self, payload: dict | None = None, **extra) -> bytes:
        return self._download(RCMS_WEB, "/alarmLog/download", merge_extra(dict(payload or {}), extra))

    def maps(self) -> dict:
        return self._post(RCMS_WEB, "/elcMap/findAllList4Ddl", {})
