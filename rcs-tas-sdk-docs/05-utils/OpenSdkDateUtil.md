---
title: "OpenSdkDateUtil(时间转换工具)"
section: "工具类"
type: category
source: "https://192.168.6.21/web/rcs/docs/sdk/#opensdkdateutil-时间转换工具"
items: ["内部枚举", "OpenSdkDateUtil.F_DATA_FORMAT", "OpenSdkDateUtil.DATE_FORMAT", "formatISODateString", "formatISODate", "formatDateStringToUTC", "formatDateStringToTimeZone", "utcToDate", "offsetDateTime2String", "currentDate2String", "date2String", "toDate"]
tags: ["Date", "Util", "时间转换工具"]
---

<a id="opensdkdateutil-时间转换工具"></a>
# OpenSdkDateUtil(时间转换工具)

> 分区: 工具类 · 条目: 12 · 原页锚点: `opensdkdateutil-时间转换工具`

## 目录

| 条目 | 说明 |
| --- | --- |
| [`内部枚举`](#内部枚举) | 两种时间格式枚举，用于调用该时间转化工具 |
| [↳ `OpenSdkDateUtil.F_DATA_FORMAT`](#opensdkdateutil-f-data-format) | 表: # / 枚举 / 格式 |
| [↳ `OpenSdkDateUtil.DATE_FORMAT`](#opensdkdateutil-date-format) | 表: # / 枚举 / 格式 |
| [`formatISODateString`](#formatisodatestring) | 格式化为ISO日期字符串。 |
| [`formatISODate`](#formatisodate) | 解析ISO日期字符串。 |
| [`formatDateStringToUTC`](#formatdatestringtoutc) | 日期字符串转UTC。 |
| [`formatDateStringToTimeZone`](#formatdatestringtotimezone) | 日期字符串转指定时区。 |
| [`utcToDate`](#utctodate) | UTC字符串转Date。 |
| [`offsetDateTime2String`](#offsetdatetime2string) | OffsetDateTime转字符串。 |
| [`currentDate2String`](#currentdate2string) | 当前时间转字符串。 |
| [`date2String`](#date2string) | Date转字符串。 |
| [`toDate`](#todate) | 字符串转Date。 |

<a id="内部枚举"></a>
## 内部枚举

两种时间格式枚举，用于调用该时间转化工具

<a id="opensdkdateutil-f-data-format"></a>
### OpenSdkDateUtil.F_DATA_FORMAT

<a id="utils-opensdkdateutil-fdataformat"></a>

| # | 枚举 | 格式 |
| --- | --- | --- |
| 1 | `F_DATA_PATTON_MM` | yyyy-MM-DD'T'hh:mm±hh:mm |
| 2 | `F_DATA_PATTON_SS` | yyyy-MM-dd'T'HH:mm:ss±hh:mm |
| 3 | `F_DATA_PATTON_SSS` | yyyy-MM-dd'T'HH:mm:ss.s±hh:mm |
| 4 | `F_DATA_PATTON_MMZ` | yyyy-MM-dd'T'HH:mmZ |
| 5 | `F_DATA_PATTON_SSZ` | yyyy-MM-dd'T'HH:mm:ssZ |
| 6 | `F_DATA_PATTON_SS_Z` | yyyy-MM-dd'T'HH:mm:ss'Z' |
| 7 | `F_DATA_PATTON_SSSZ` | yyyy-MM-dd'T'HH:mm:ss.sz |
| 8 | `F_DATA_PATTON_COMMON` | yyyy-MM-dd'T'HH:mm:ssXXX |
| 9 | `F_DATA_PATTON_SSS_COMMON` | yyyy-MM-dd'T'HH:mm:ss.SSSXXX |

<a id="opensdkdateutil-date-format"></a>
### OpenSdkDateUtil.DATE_FORMAT

<a id="utils-opensdkdateutil-dataformat"></a>

| # | 枚举 | 格式 |
| --- | --- | --- |
| 1 | `TIME_PATTON_DEFAULT` | yyyy-MM-dd HH:mm:ss |
| 2 | `TIME_PATTON_DETAIL` | yyyy-MM-dd HH:mm:ss.SSS |
| 3 | `DATE_PATTON_YYYYMMHHMM` | yyyy-MM-dd HH:mm |
| 4 | `DATE_PATTON_YYYYMMHH` | yyyy-MM-dd HH |
| 5 | `DATE_PATTON_DEFAULT` | yyyy-MM-dd |
| 6 | `DATE_PATTON_YYYYMM` | yyyy-MM |
| 7 | `DATE_PATTON_YYYY` | yyyy |
| 8 | `DATA_PATTON_YYYYMMDDHHMMSSSSS` | yyyyMMddHHmmssSSS |
| 9 | `DATA_PATTON_YYYYMMDDHHMMSS` | yyyyMMddHHmmss |
| 10 | `DATE_PATTON_YYMMDDHHMMSS` | yyMMddHHmmss |
| 11 | `DATE_PATTON_YYYYMMDD` | yyyyMMdd |
| 12 | `TIME_PATTON_FULL` | HH:mm:ss.SSS |
| 13 | `TIME_PATTON_HHMMSS` | HH:mm:ss |
| 14 | `TIME_PATTON_HHMM` | HH:mm |

<a id="formatisodatestring"></a>
## formatISODateString

格式化为ISO日期字符串。

**sdk调用：** `OpenSdkDateUtil.formatISODateString(date, pattern)`

**输入字段**

| 字段名 | 字段类型 | 解释 |
| --- | --- | --- |
| `date` | LocalDateTime | 日期时间 |
| `pattern` | [F_DATA_FORMAT](#utils-opensdkdateutil-fdataformat) | 格式 |

**输出字段**

| 字段类型 | 解释 |
| --- | --- |
| String | 日期字符串 |

<a id="formatisodate"></a>
## formatISODate

解析ISO日期字符串。

**sdk调用：** `OpenSdkDateUtil.formatISODate(dateString, pattern)`

**输入字段**

| 字段名 | 字段类型 | 解释 |
| --- | --- | --- |
| `dateString` | 字符串 | 日期字符串 |
| `pattern` | [F_DATA_FORMAT](#utils-opensdkdateutil-fdataformat) | 格式 |

**输出字段**

| 字段类型 | 解释 |
| --- | --- |
| LocalDateTime | 日期时间 |

<a id="formatdatestringtoutc"></a>
## formatDateStringToUTC

日期字符串转UTC。

**sdk调用：** `OpenSdkDateUtil.formatDateStringToUTC(dateString, zoneCode, pattern)`

**输入字段**

| 字段名 | 字段类型 | 解释 |
| --- | --- | --- |
| `dateString` | 字符串 | 日期字符串 |
| `zoneCode` | 字符串 | 时区 |
| `pattern` | [DATE_FORMAT](#utils-opensdkdateutil-dataformat) | 格式 |

**输出字段**

| 字段类型 | 解释 |
| --- | --- |
| String | UTC日期字符串 |

<a id="formatdatestringtotimezone"></a>
## formatDateStringToTimeZone

日期字符串转指定时区。

**sdk调用：** `OpenSdkDateUtil.formatDateStringToTimeZone(dateString, zoneCode, pattern)`

**输入字段**

| 字段名 | 字段类型 | 解释 |
| --- | --- | --- |
| `dateString` | 字符串 | 日期字符串 |
| `zoneCode` | 字符串 | 时区 |
| `pattern` | [DATE_FORMAT](#utils-opensdkdateutil-dataformat) | 格式 |

**输出字段**

| 字段类型 | 解释 |
| --- | --- |
| String | 日期字符串 |

<a id="utctodate"></a>
## utcToDate

UTC字符串转Date。

**sdk调用：** `OpenSdkDateUtil.utcToDate(utcString, pattern)`

**输入字段**

| 字段名 | 字段类型 | 解释 |
| --- | --- | --- |
| `utcString` | 字符串 | UTC字符串 |
| `pattern` | [F_DATA_FORMAT](#utils-opensdkdateutil-fdataformat) | 格式 |

**输出字段**

| 字段类型 | 解释 |
| --- | --- |
| Date | 日期对象 |

<a id="offsetdatetime2string"></a>
## offsetDateTime2String

OffsetDateTime转字符串。

**sdk调用：** `OpenSdkDateUtil.offsetDateTime2String(time, pattern)`

**输入字段**

| 字段名 | 字段类型 | 解释 |
| --- | --- | --- |
| `time` | OffsetDateTime | 时间 |
| `pattern` | [DATE_FORMAT](#utils-opensdkdateutil-dataformat) | 格式 |

**输出字段**

| 字段类型 | 解释 |
| --- | --- |
| String | 日期字符串 |

<a id="currentdate2string"></a>
## currentDate2String

当前时间转字符串。

**sdk调用：** `OpenSdkDateUtil.currentDate2String(pattern)`

**输入字段**

| 字段名 | 字段类型 | 解释 |
| --- | --- | --- |
| `pattern` | [DATE_FORMAT](#utils-opensdkdateutil-dataformat) | 格式 |

**输出字段**

| 字段类型 | 解释 |
| --- | --- |
| String | 日期字符串 |

<a id="date2string"></a>
## date2String

Date转字符串。

**sdk调用：** `OpenSdkDateUtil.date2String(date, pattern)`

**输入字段**

| 字段名 | 字段类型 | 解释 |
| --- | --- | --- |
| `date` | Date | 日期 |
| `pattern` | [DATE_FORMAT](#utils-opensdkdateutil-dataformat) | 格式 |

**输出字段**

| 字段类型 | 解释 |
| --- | --- |
| String | 日期字符串 |

<a id="todate"></a>
## toDate

字符串转Date。

**sdk调用：** `OpenSdkDateUtil.toDate(date, pattern)`

**输入字段**

| 字段名 | 字段类型 | 解释 |
| --- | --- | --- |
| `date` | 字符串 | 日期字符串 |
| `pattern` | [DATE_FORMAT](#utils-opensdkdateutil-dataformat) | 格式 |

**输出字段**

| 字段类型 | 解释 |
| --- | --- |
| Date | 日期对象 |
