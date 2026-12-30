/*
 * 任务模板脚本节点：获取区域站点列表（按坐标排序，供串行循环逐站遍历）
 *
 * 用法：放在「任务编排 → 任务模板 → 脚本节点（Groovy）」，输出变量名填 sitelist。
 * 模板参数（submitParam）：
 *   targetRoute[0].code        区域编号（沿用「区域遍历」模板的约定，参数 1 填区域）
 *   extra.values.areaCode      可选，区域编号（优先于 targetRoute[0].code）
 *   extra.values.sort          可选，YX（先 Y 后 X，默认）或 XY（先 X 后 Y）
 *   extra.values.xLen          可选，站点编号中 X 段长度，默认 7
 *   extra.values.yLen          可选，站点编号中 Y 段长度，默认 7
 *
 * 模板衔接：
 *   脚本节点输出 sitelist → 串行子流程（多实例集合 ${sitelist}，元素变量 siteone）
 *   → 申请站点（站点 siteone）→ 空车移动 → 脚本节点「间隔等待」
 */
import robot.glory.tas.open.sdk.param.*
import robot.glory.tas.open.sdk.dto.*

Map values = (submitParam?.extra?.values ?: [:]) as Map
String areaCode = (values.areaCode ?: submitParam?.targetRoute?.getAt(0)?.code) as String
if (!areaCode) {
    throw new RuntimeException("区域编号为空：请把区域编号填在任务起点 targetRoute[0].code 或 extra.values.areaCode")
}

List<String> sitelist = siteOpenSdk.getSiteCodesByArea(areaCode)
if (!sitelist) {
    throw new RuntimeException("区域 " + areaCode + " 下没有站点")
}

int xLen = (values.xLen ?: 7) as int
int yLen = (values.yLen ?: 7) as int
String sort = ((values.sort ?: "YX") as String).toUpperCase()

def xOf = { String c -> c.substring(0, xLen) }
def yOf = { String c -> c.substring(c.length() - yLen) }

if (sort == "XY") {
    sitelist = sitelist.sort(false) { a, b -> (xOf(a) <=> xOf(b)) ?: (yOf(a) <=> yOf(b)) }
} else {
    sitelist = sitelist.sort(false) { a, b -> (yOf(a) <=> yOf(b)) ?: (xOf(a) <=> xOf(b)) }
}

sitelist
