"""RCS 4.x 运营管理查询接口客户端。"""

from .client import RcsOpsClient, RcsOpsError
from .constants import RCMS_WEB, RTAS_WEB, UNIFY_PREFIX

__all__ = [
    "RCMS_WEB",
    "RTAS_WEB",
    "UNIFY_PREFIX",
    "RcsOpsClient",
    "RcsOpsError",
]
