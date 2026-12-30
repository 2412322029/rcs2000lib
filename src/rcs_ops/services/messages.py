"""异常处理：发送/接收消息处理（RCS/其他）与风淋门消息。"""

from __future__ import annotations

from typing import Any

from ..constants import RTAS_WEB
from ._base import ServiceBase, merge_extra, time_pair


class MessageService(ServiceBase):
    def _list_payload(
        self,
        page_num: int,
        page_size: int,
        sort: str,
        fields: dict,
        create_time: Any,
        start_time: Any,
        end_time: Any,
        need_history: bool | None,
        extra: dict,
    ) -> dict:
        pair = time_pair(create_time)
        if pair and not start_time and not end_time:
            start_time, end_time = pair
        payload = {
            **fields,
            "createTime": list(create_time) if create_time is not None else [],
            "startTime": start_time,
            "endTime": end_time,
            "pageNum": page_num,
            "pageSize": page_size,
            "sort": sort,
        }
        if need_history is not None:
            payload["needHistory"] = need_history
        return merge_extra(payload, extra)

    # ------------------------------------------------------------------
    # 发送消息处理(RCS) /msg/msgSend
    # ------------------------------------------------------------------
    def msg_send_page(
        self,
        page_num: int = 1,
        page_size: int = 50,
        sort: str = "",
        *,
        req_code: str = "",
        rcpt_status: str = "",
        sub_task_code: str = "",
        send_status: str = "",
        req_type: str = "",
        msg_from: str = "",
        create_time: Any = None,
        start_time: Any = "",
        end_time: Any = "",
        ret_msg: str = "",
        send_msg: str = "",
        need_history: bool | None = None,
        **extra,
    ) -> dict:
        fields = {
            "reqCode": req_code,
            "rcptStatus": rcpt_status,
            "subTaskCode": sub_task_code,
            "sendStatus": send_status,
            "reqType": req_type,
            "msgFrom": msg_from,
            "retMsg": ret_msg,
            "sendMsg": send_msg,
        }
        payload = self._list_payload(page_num, page_size, sort, fields, create_time, start_time, end_time, need_history, extra)
        return self._post(RTAS_WEB, "/msgSend/page", payload)

    def msg_send_req_types(self) -> dict:
        return self._post(RTAS_WEB, "/msgSend/getSendReqTypeMap", {})

    def msg_rcpt_statuses(self) -> dict:
        return self._post(RTAS_WEB, "/msgSend/findRcptStatus", {})

    def msg_send_statuses(self) -> dict:
        return self._post(RTAS_WEB, "/msgSend/findSendStatus", {})

    # ------------------------------------------------------------------
    # 接收消息处理(RCS) /msg/msgRcv
    # ------------------------------------------------------------------
    def msg_rcv_page(
        self,
        page_num: int = 1,
        page_size: int = 50,
        sort: str = "",
        *,
        req_code: str = "",
        rcpt_status: str = "",
        sub_task_code: str = "",
        req_type: str = "",
        msg_from: str = "",
        create_time: Any = None,
        carrier_code: str = "",
        end_slot_code: str = "",
        start_time: Any = "",
        end_time: Any = "",
        send_msg: str = "",
        req_msg: str = "",
        ret_msg: str = "",
        need_history: bool | None = None,
        **extra,
    ) -> dict:
        fields = {
            "reqCode": req_code,
            "rcptStatus": rcpt_status,
            "subTaskCode": sub_task_code,
            "reqType": req_type,
            "msgFrom": msg_from,
            "carrierCode": carrier_code,
            "endSlotCode": end_slot_code,
            "sendMsg": send_msg,
            "reqMsg": req_msg,
            "retMsg": ret_msg,
        }
        payload = self._list_payload(page_num, page_size, sort, fields, create_time, start_time, end_time, need_history, extra)
        return self._post(RTAS_WEB, "/msgRcv/page", payload)

    def msg_rcv_req_types(self) -> dict:
        return self._post(RTAS_WEB, "/msgRcv/getRcvReqTypeMap", {})

    # ------------------------------------------------------------------
    # 发送消息处理(其他) /msg/msgSendThird
    # ------------------------------------------------------------------
    def msg_send_third_page(
        self,
        page_num: int = 1,
        page_size: int = 50,
        sort: str = "",
        *,
        req_code: str = "",
        rcpt_status: str = "",
        task_code: str = "",
        send_status: str = "",
        req_type: str = "",
        msg_to: str = "",
        method_name: str = "",
        create_time: Any = None,
        start_time: Any = "",
        end_time: Any = "",
        send_msg: str = "",
        ret_msg: str = "",
        need_history: bool | None = None,
        **extra,
    ) -> dict:
        fields = {
            "reqCode": req_code,
            "rcptStatus": rcpt_status,
            "taskCode": task_code,
            "sendStatus": send_status,
            "reqType": req_type,
            "msgTo": msg_to,
            "methodName": method_name,
            "sendMsg": send_msg,
            "retMsg": ret_msg,
        }
        payload = self._list_payload(page_num, page_size, sort, fields, create_time, start_time, end_time, need_history, extra)
        return self._post(RTAS_WEB, "/msgSendThird/page", payload)

    # ------------------------------------------------------------------
    # 接收消息处理(其他) /msg/msgRcvThird
    # ------------------------------------------------------------------
    def msg_rcv_third_page(
        self,
        page_num: int = 1,
        page_size: int = 50,
        sort: str = "",
        *,
        req_code: str = "",
        rcpt_status: str = "",
        task_code: str = "",
        req_type: str = "",
        msg_from: str = "",
        create_time: Any = None,
        start_time: Any = "",
        end_time: Any = "",
        req_msg: str = "",
        ret_msg: str = "",
        need_history: bool | None = None,
        **extra,
    ) -> dict:
        fields = {
            "reqCode": req_code,
            "rcptStatus": rcpt_status,
            "taskCode": task_code,
            "reqType": req_type,
            "msgFrom": msg_from,
            "reqMsg": req_msg,
            "retMsg": ret_msg,
        }
        payload = self._list_payload(page_num, page_size, sort, fields, create_time, start_time, end_time, need_history, extra)
        return self._post(RTAS_WEB, "/msgRcvThird/page", payload)

    def msg_rcv_third_req_types(self) -> dict:
        return self._post(RTAS_WEB, "/msgRcvThird/getRcvReqTypeMap", {})

    # ------------------------------------------------------------------
    # 风淋门消息 /msg/showerMsg
    # ------------------------------------------------------------------
    def shower_msg_page(
        self,
        page_num: int = 1,
        page_size: int = 50,
        sort: str = "",
        *,
        req_code: str = "",
        group_id: str = "",
        application_id: str = "",
        stage_status: str = "",
        traffic_code: str = "",
        traffic_type: str = "",
        operation: str = "",
        in_out: str = "",
        amr_code: str = "",
        map_code: str = "",
        create_time: Any = None,
        start_time: Any = "",
        end_time: Any = "",
        need_history: bool | None = False,
        **extra,
    ) -> dict:
        fields = {
            "reqCode": req_code,
            "groupId": group_id,
            "applicationId": application_id,
            "stageStatus": stage_status,
            "trafficCode": traffic_code,
            "trafficType": traffic_type,
            "operation": operation,
            "inOut": in_out,
            "amrCode": amr_code,
            "mapCode": map_code,
        }
        payload = self._list_payload(page_num, page_size, sort, fields, create_time, start_time, end_time, need_history, extra)
        return self._post(RTAS_WEB, "/showerMsg/page", payload)

    def shower_msg_stage_statuses(self) -> dict:
        return self._post(RTAS_WEB, "/showerMsg/findStageStatus", {})
