"""基础用法示例：通过环境变量提供 RCS_HOST / RCS_USERNAME / RCS_PASSWORD。"""

import json

from rcs_ops import RcsOpsClient

with RcsOpsClient() as client:
    page = client.tasks.task_chain_list(page_num=1, page_size=5)
    print("任务链总数:", page["total"])
    for row in page["data"]:
        print(row.get("taskChainCode"), row.get("taskStatusText") or row.get("taskStatus"))

    print("地图:", json.dumps(client.lookups.maps(), ensure_ascii=False))
    print("货架状态总数:", client.status.pod_status_page(page_size=1)["total"])
    print("告警总数:", client.logs.alarm_log_page(page_size=1)["total"])
