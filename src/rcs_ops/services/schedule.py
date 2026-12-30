"""调度任务：理库配置（/scheduleTask/adjustTask）。"""

from __future__ import annotations

from typing import Any

from ..constants import RCMS_WEB, RTAS_WEB
from ._base import ServiceBase, merge_extra, time_pair


class ScheduleService(ServiceBase):
    def adjust_task_page(
        self,
        page_num: int = 1,
        page_size: int = 50,
        *,
        scheduled_job_name: str = "",
        task_type: str = "",
        enable_flag: Any = None,
        create_time: Any = None,
        start_time: Any = "",
        end_time: Any = "",
        sort: str = "",
        **extra,
    ) -> dict:
        """理库配置分页查询（/adjustTask/page）。"""
        pair = time_pair(create_time)
        if pair and not start_time and not end_time:
            start_time, end_time = pair
        payload = {
            "pageNum": page_num,
            "pageSize": page_size,
            "scheduledJobName": scheduled_job_name,
            "taskType": task_type,
            "enableFlag": enable_flag,
            "createTime": list(create_time) if create_time is not None else "",
            "startTime": start_time,
            "endTime": end_time,
            "sort": sort,
        }
        if enable_flag is None:
            payload.pop("enableFlag")
        return self._post(RTAS_WEB, "/adjustTask/page", merge_extra(payload, extra))

    def adjust_task_channels(self, map_code: str = "", **extra) -> Any:
        """巷道下拉（/channel/channelSelectList）。"""
        payload = {"mapCode": map_code}
        return self._post(RCMS_WEB, "/channel/channelSelectList", merge_extra(payload, extra))

    def adjust_task_bin_types(self) -> Any:
        """仓位类型下拉（/binType/binTypeSelectList）。"""
        return self._post(RCMS_WEB, "/binType/binTypeSelectList", {})

    def maps(self) -> dict:
        return self._post(RCMS_WEB, "/elcMap/findAllList4Ddl", {})

    def process_key_map(self) -> dict:
        return self._post(RTAS_WEB, "/processDefinition/getKeyMap", {})
