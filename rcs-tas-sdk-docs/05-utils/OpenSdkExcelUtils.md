---
title: "OpenSdkExcelUtils(Excel工具)"
section: "工具类"
type: category
source: "https://192.168.6.21/web/rcs/docs/sdk/#opensdkexcelutils-excel工具"
items: ["相关对象", "OpenSdkColumnName", "OpenSdkExcelHead", "exportExcel", "getHeadList", "write"]
tags: ["Excel", "Utils", "Excel工具"]
---

<a id="opensdkexcelutils-excel工具"></a>
# OpenSdkExcelUtils(Excel工具)

> 分区: 工具类 · 条目: 6 · 原页锚点: `opensdkexcelutils-excel工具`

## 目录

| 条目 | 说明 |
| --- | --- |
| [`相关对象`](#相关对象-1) |  |
| [↳ `OpenSdkColumnName`](#opensdkcolumnname) | 基线类：robot.glory.framework.core.excel.ColumnName |
| [↳ `OpenSdkExcelHead`](#opensdkexcelhead) | 基线类：robot.glory.framework.core.excel.ExcelHead |
| [`exportExcel`](#exportexcel) | 导出Excel。 |
| [`getHeadList`](#getheadlist) | 获取Excel表头列表。 |
| [`write`](#write) | 写入Excel数据。 |

<a id="相关对象-1"></a>
## 相关对象

<a id="opensdkcolumnname"></a>
### OpenSdkColumnName

基线类：`robot.glory.framework.core.excel.ColumnName`

| 字段名 | 字段类型 | 解释 |
| --- | --- | --- |
| display | String | 展示名 |
| columnName | String | 列名 |

<a id="opensdkexcelhead"></a>
### OpenSdkExcelHead

基线类：`robot.glory.framework.core.excel.ExcelHead`

| 字段名 | 字段类型 | 解释 |
| --- | --- | --- |
| colWidth | int | 列宽 |
| text | String | 文本 |
| index | int | 顺序 |
| fieldName | String | 字段名 |
| extendDefine1 | String | 扩展定义1 |

<a id="exportexcel"></a>
## exportExcel

导出Excel。

**sdk调用：** `OpenSdkExcelUtils.exportExcel(bytes)`

**输入字段**

| 字段名 | 字段类型 | 解释 |
| --- | --- | --- |
| `bytes` | byte[] | Excel字节数组 |

**输出字段**

| 字段类型 | 解释 |
| --- | --- |
| ResponseEntity&lt;byte[]&gt; | 响应实体 |

<a id="getheadlist"></a>
## getHeadList

获取Excel表头列表。

**sdk调用：** `OpenSdkExcelUtils.getHeadList(columnNames)`

**输入字段**

| 字段名 | 字段类型 | 解释 |
| --- | --- | --- |
| `columnNames` | List&lt;OpenSdkColumnName&gt; | 列名列表 |

**输出字段**

| 字段类型 | 解释 |
| --- | --- |
| List&lt;OpenSdkExcelHead&gt; | 表头列表 |

<a id="write"></a>
## write

写入Excel数据。

**sdk调用：** `OpenSdkExcelUtils.write(headList, list, sheetName, excelWriter, num)`

**输入字段**

| 字段名 | 字段类型 | 解释 |
| --- | --- | --- |
| `headList` | List&lt;OpenSdkExcelHead&gt; | 表头列表 |
| `list` | `List<T>` | 数据列表 |
| `sheetName` | 字符串 | 工作表名 |
| `excelWriter` | com.alibaba.excel.ExcelWriter | 写入器 |
| `num` | int | 工作表索引号，从0开始 |

无返回值
