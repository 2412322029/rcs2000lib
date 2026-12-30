/*
 * 任务模板脚本节点：间隔等待（放在串行循环体内、空车移动之后）
 *
 * 每去完一个站点休眠指定时间再去下一站；不设输出变量。
 * 模板参数（submitParam.extra.values）：
 *   intervalMs   间隔毫秒（默认 60000）
 *   intervalSec  间隔秒（intervalMs 未填时生效）
 */
import robot.glory.tas.open.sdk.param.*
import robot.glory.tas.open.sdk.dto.*

Map values = (submitParam?.extra?.values ?: [:]) as Map
long intervalMs = 60000L
if (values.intervalMs != null) {
    intervalMs = (values.intervalMs as Number).longValue()
} else if (values.intervalSec != null) {
    intervalMs = (values.intervalSec as Number).longValue() * 1000L
}

if (intervalMs > 0) {
    Thread.sleep(intervalMs)
}
