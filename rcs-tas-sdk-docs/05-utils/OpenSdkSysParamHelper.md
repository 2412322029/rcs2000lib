---
title: "OpenSdkSysParamHelper(系统参数工具)"
section: "工具类"
type: category
source: "https://192.168.6.21/web/rcs/docs/sdk/#opensdksysparamhelper-系统参数工具"
items: ["相关对象", "OpenSdkSysParamNotifyDTO", "OpenSdkSysParamAddDTO", "getValue(带系统)", "getValue(不带系统)", "getIntValue(带系统)", "getIntValue(不带系统)", "getBooleanValue(带系统)", "getBooleanValue(不带系统)", "getParam(带系统)", "getParam(不带系统)", "modifyParam(带系统)", "modifyParam(不带系统)", "addParam"]
tags: ["Sys", "Param", "Helper", "系统参数工具"]
---

<a id="opensdksysparamhelper-系统参数工具"></a>
# OpenSdkSysParamHelper(系统参数工具)

> 分区: 工具类 · 条目: 14 · 原页锚点: `opensdksysparamhelper-系统参数工具`

## 目录

| 条目 | 说明 |
| --- | --- |
| [`相关对象`](#相关对象-2) |  |
| [↳ `OpenSdkSysParamNotifyDTO`](#opensdksysparamnotifydto) | 基线类：robot.glory.framework.sdk.unify.model.SysParamNotifyDTO |
| [↳ `OpenSdkSysParamAddDTO`](#opensdksysparamadddto) | 基线类：robot.glory.framework.sdk.unify.model.SysParamAddDTO |
| [`getValue(带系统)`](#getvalue-带系统) | 获取系统参数值。 |
| [`getValue(不带系统)`](#getvalue-不带系统) | 获取系统参数值。 |
| [`getIntValue(带系统)`](#getintvalue-带系统) | 获取整数参数值。 |
| [`getIntValue(不带系统)`](#getintvalue-不带系统) | 获取整数参数值。 |
| [`getBooleanValue(带系统)`](#getbooleanvalue-带系统) | 获取布尔参数值。 |
| [`getBooleanValue(不带系统)`](#getbooleanvalue-不带系统) | 获取布尔参数值。 |
| [`getParam(带系统)`](#getparam-带系统) | 获取系统参数。 |
| [`getParam(不带系统)`](#getparam-不带系统) | 获取系统参数。 |
| [`modifyParam(带系统)`](#modifyparam-带系统) | 修改系统参数。 |
| [`modifyParam(不带系统)`](#modifyparam-不带系统) | 修改系统参数。 |
| [`addParam`](#addparam) | 添加系统参数。 |

<a id="相关对象-2"></a>
## 相关对象

<a id="opensdksysparamnotifydto"></a>
### OpenSdkSysParamNotifyDTO

基线类：`robot.glory.framework.sdk.unify.model.SysParamNotifyDTO`

| 字段名 | 字段类型 | 解释 |
| --- | --- | --- |
| paramCode | String | 参数编号 |
| paramValue | String | 参数值 |
| sysCode | String | 所属业务系统 |

<a id="opensdksysparamadddto"></a>
### OpenSdkSysParamAddDTO

基线类：`robot.glory.framework.sdk.unify.model.SysParamAddDTO`

| 字段名 | 字段类型 | 解释 | 约束条件 |
| --- | --- | --- | --- |
| paramId | String | 参数ID | @NotBlank（非空） |
| sysCode | String | 所属业务系统 | 无约束 |
| paramValue | String | 参数值 | @NotBlank（非空） |
| pattern | String | 模式/格式 | @NotBlank（非空） |
| display | Integer | 显示状态 | @NotNull（非空）<br>@Min(0) @Max(1)（0-1之间） |

<a id="getvalue-带系统"></a>
## getValue(带系统)

获取系统参数值。

**sdk调用：** `OpenSdkSysParamHelper.getValue(sysCode, key, defaultValue)`

**输入字段**

| 字段名 | 字段类型 | 解释 |
| --- | --- | --- |
| `sysCode` | 字符串 | 系统编号 |
| `key` | 字符串 | 参数key |
| `defaultValue` | 字符串 | 默认值 |

**输出字段**

| 字段类型 | 解释 |
| --- | --- |
| String | 参数值 |

<a id="getvalue-不带系统"></a>
## getValue(不带系统)

获取系统参数值。

**sdk调用：** `OpenSdkSysParamHelper.getValue(key, defaultValue)`

**输入字段**

| 字段名 | 字段类型 | 解释 |
| --- | --- | --- |
| `key` | 字符串 | 参数key |
| `defaultValue` | 字符串 | 默认值 |

**输出字段**

| 字段类型 | 解释 |
| --- | --- |
| String | 参数值 |

<a id="getintvalue-带系统"></a>
## getIntValue(带系统)

获取整数参数值。

**sdk调用：** `OpenSdkSysParamHelper.getIntValue(sysCode, key, defaultValue)`

**输入字段**

| 字段名 | 字段类型 | 解释 |
| --- | --- | --- |
| `sysCode` | 字符串 | 系统编号 |
| `key` | 字符串 | 参数key |
| `defaultValue` | int | 默认值 |

**输出字段**

| 字段类型 | 解释 |
| --- | --- |
| int | 参数值 |

<a id="getintvalue-不带系统"></a>
## getIntValue(不带系统)

获取整数参数值。

**sdk调用：** `OpenSdkSysParamHelper.getIntValue(key, defaultValue)`

**输入字段**

| 字段名 | 字段类型 | 解释 |
| --- | --- | --- |
| `key` | 字符串 | 参数key |
| `defaultValue` | int | 默认值 |

**输出字段**

| 字段类型 | 解释 |
| --- | --- |
| int | 参数值 |

<a id="getbooleanvalue-带系统"></a>
## getBooleanValue(带系统)

获取布尔参数值。

**sdk调用：** `OpenSdkSysParamHelper.getBooleanValue(sysCode, key, defaultValue)`

**输入字段**

| 字段名 | 字段类型 | 解释 |
| --- | --- | --- |
| `sysCode` | 字符串 | 系统编号 |
| `key` | 字符串 | 参数key |
| `defaultValue` | boolean | 默认值 |

**输出字段**

| 字段类型 | 解释 |
| --- | --- |
| boolean | 参数值 |

<a id="getbooleanvalue-不带系统"></a>
## getBooleanValue(不带系统)

获取布尔参数值。

**sdk调用：** `OpenSdkSysParamHelper.getBooleanValue(key, defaultValue)`

**输入字段**

| 字段名 | 字段类型 | 解释 |
| --- | --- | --- |
| `key` | 字符串 | 参数key |
| `defaultValue` | boolean | 默认值 |

**输出字段**

| 字段类型 | 解释 |
| --- | --- |
| boolean | 参数值 |

<a id="getparam-带系统"></a>
## getParam(带系统)

获取系统参数。

**sdk调用：** `OpenSdkSysParamHelper.getParam(sysCode, key)`

**输入字段**

| 字段名 | 字段类型 | 解释 |
| --- | --- | --- |
| `sysCode` | 字符串 | 系统编号 |
| `key` | 字符串 | 参数key |

**输出字段**

| 字段类型 | 解释 |
| --- | --- |
| OpenSdkSysParamNotifyDTO | 系统参数 |

<a id="getparam-不带系统"></a>
## getParam(不带系统)

获取系统参数。

**sdk调用：** `OpenSdkSysParamHelper.getParam(key)`

**输入字段**

| 字段名 | 字段类型 | 解释 |
| --- | --- | --- |
| `key` | 字符串 | 参数key |

**输出字段**

| 字段类型 | 解释 |
| --- | --- |
| OpenSdkSysParamNotifyDTO | 系统参数 |

<a id="modifyparam-带系统"></a>
## modifyParam(带系统)

修改系统参数。

**sdk调用：** `OpenSdkSysParamHelper.modifyParam(sysCode, key, value)`

**输入字段**

| 字段名 | 字段类型 | 解释 |
| --- | --- | --- |
| `sysCode` | 字符串 | 系统编号 |
| `key` | 字符串 | 参数key |
| `value` | 字符串 | 值 |

**输出字段**

| 字段类型 | 解释 |
| --- | --- |
| boolean | 是否成功 |

<a id="modifyparam-不带系统"></a>
## modifyParam(不带系统)

修改系统参数。

**sdk调用：** `OpenSdkSysParamHelper.modifyParam(key, value)`

**输入字段**

| 字段名 | 字段类型 | 解释 |
| --- | --- | --- |
| `key` | 字符串 | 参数key |
| `value` | 字符串 | 值 |

**输出字段**

| 字段类型 | 解释 |
| --- | --- |
| boolean | 是否成功 |

<a id="addparam"></a>
## addParam

添加系统参数。

**sdk调用：** `OpenSdkSysParamHelper.addParam(sysParamAddDTO)`

**输入字段**

| 字段名 | 字段类型 | 解释 |
| --- | --- | --- |
| `sysParamAddDTO` | OpenSdkSysParamAddDTO | 参数 |

**输出字段**

| 字段类型 | 解释 |
| --- | --- |
| boolean | 是否成功 |
