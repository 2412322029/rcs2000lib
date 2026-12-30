---
title: "OpenSdkJsonUtil(Json工具)"
section: "工具类"
type: category
source: "https://192.168.6.21/web/rcs/docs/sdk/#opensdkjsonutil-json工具"
items: ["jsonToList", "toJson", "fromJson", "toCollection", "toPojo(TypeRef)", "toPojo(内外类)", "json2map", "xmlToJson"]
tags: ["Json", "Util", "Json工具"]
---

<a id="opensdkjsonutil-json工具"></a>
# OpenSdkJsonUtil(Json工具)

> 分区: 工具类 · 条目: 8 · 原页锚点: `opensdkjsonutil-json工具`

## 目录

| 条目 | 说明 |
| --- | --- |
| [`jsonToList`](#jsontolist) | JSON转List。 |
| [`toJson`](#tojson) | 对象转JSON。 |
| [`fromJson`](#fromjson) | JSON转对象。 |
| [`toCollection`](#tocollection) | JSON串转换为Java泛型对象，可以是各种类型，此方法最为强大。用法看测试用例。 |
| [`toPojo(TypeRef)`](#topojo-typeref) | JSON串转换为Java泛型对象，可以是各种类型，且泛型可嵌套 |
| [`toPojo(内外类)`](#topojo-内外类) | JSON串转换为Java泛型对象，可以是各种类型，且泛型可嵌套 |
| [`json2map`](#json2map) | JSON转Map。 |
| [`xmlToJson`](#xmltojson) | XML转JSON。 |

<a id="jsontolist"></a>
## jsonToList

JSON转List。

**sdk调用：** `OpenSdkJsonUtil.jsonToList(jsonString, clazz)`

**输入字段**

| 字段名 | 字段类型 | 解释 |
| --- | --- | --- |
| `jsonString` | 字符串 | JSON字符串 |
| `clazz` | `Class<T>` | 元素类型 |

**输出字段**

| 字段类型 | 解释 |
| --- | --- |
| `List<T>` | 列表 |

<a id="tojson"></a>
## toJson

对象转JSON。

**sdk调用：** `OpenSdkJsonUtil.toJson(pojo)`

**输入字段**

| 字段名 | 字段类型 | 解释 |
| --- | --- | --- |
| `pojo` | T | 对象 |

**输出字段**

| 字段类型 | 解释 |
| --- | --- |
| String | JSON字符串 |

<a id="fromjson"></a>
## fromJson

JSON转对象。

**sdk调用：** `OpenSdkJsonUtil.fromJson(json, type)`

**输入字段**

| 字段名 | 字段类型 | 解释 |
| --- | --- | --- |
| `json` | 字符串 | JSON字符串 |
| `type` | `Class<T>` | 目标类型 |

**输出字段**

| 字段类型 | 解释 |
| --- | --- |
| T | 对象 |

<a id="tocollection"></a>
## toCollection

JSON串转换为Java泛型对象，可以是各种类型，此方法最为强大。用法看测试用例。

**sdk调用：** `OpenSdkJsonUtil.toCollection(jsonStr, typeReference)`

**输入字段**

| 字段名 | 字段类型 | 解释 |
| --- | --- | --- |
| `jsonStr` | 字符串 | JSON字符串 |
| `typeReference` | `TypeReference<T>` | 类型引用 |

**输出字段**

| 字段类型 | 解释 |
| --- | --- |
| T | 集合 |

<a id="topojo-typeref"></a>
## toPojo(TypeRef)

JSON串转换为Java泛型对象，可以是各种类型，且泛型可嵌套

**sdk调用：** `OpenSdkJsonUtil.toPojo(jsonStr, typeReference)`

**输入字段**

| 字段名 | 字段类型 | 解释 |
| --- | --- | --- |
| `jsonStr` | 字符串 | JSON字符串 |
| `typeReference` | `TypeReference<T>` | 类型引用 |

**输出字段**

| 字段类型 | 解释 |
| --- | --- |
| T | POJO |

<a id="topojo-内外类"></a>
## toPojo(内外类)

JSON串转换为Java泛型对象，可以是各种类型，且泛型可嵌套

**sdk调用：** `OpenSdkJsonUtil.toPojo(jsonStr, outer, inner)`

**输入字段**

| 字段名 | 字段类型 | 解释 |
| --- | --- | --- |
| `jsonStr` | 字符串 | JSON字符串 |
| `outer` | Class | 外部类 |
| `inner` | Class | 内部类 |

**输出字段**

| 字段类型 | 解释 |
| --- | --- |
| T | POJO |

<a id="json2map"></a>
## json2map

JSON转Map。

**sdk调用：** `OpenSdkJsonUtil.json2map(jsonStr)`

**输入字段**

| 字段名 | 字段类型 | 解释 |
| --- | --- | --- |
| `jsonStr` | 字符串 | JSON字符串 |

**输出字段**

| 字段类型 | 解释 |
| --- | --- |
| Map&lt;String, Object&gt; | Map |

<a id="xmltojson"></a>
## xmlToJson

XML转JSON。

**sdk调用：** `OpenSdkJsonUtil.xmlToJson(xml)`

**输入字段**

| 字段名 | 字段类型 | 解释 |
| --- | --- | --- |
| `xml` | 字符串 | XML字符串 |

**输出字段**

| 字段类型 | 解释 |
| --- | --- |
| String | JSON字符串 |
