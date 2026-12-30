---
title: "OpenSdkDictHelper(数据字典工具)"
section: "工具类"
type: category
source: "https://192.168.6.21/web/rcs/docs/sdk/#opensdkdicthelper-数据字典工具"
items: ["相关对象", "OpenSdkDictEntryNotifyDTO", "OpenSdkDictNodeNotifyDTO", "listByNode", "get", "listChildNodes", "listByParentNode(单参数)", "listByParentNode(双参数)"]
tags: ["Dict", "Helper", "数据字典工具"]
---

<a id="opensdkdicthelper-数据字典工具"></a>
# OpenSdkDictHelper(数据字典工具)

> 分区: 工具类 · 条目: 8 · 原页锚点: `opensdkdicthelper-数据字典工具`

## 目录

| 条目 | 说明 |
| --- | --- |
| [`相关对象`](#相关对象) |  |
| [↳ `OpenSdkDictEntryNotifyDTO`](#opensdkdictentrynotifydto) | 基线类：robot.glory.framework.sdk.unify.model.DictEntryNotifyDTO |
| [↳ `OpenSdkDictNodeNotifyDTO`](#opensdkdictnodenotifydto) | 基线类：robot.glory.framework.sdk.unify.model.DictNodeNotifyDTO |
| [`listByNode`](#listbynode) | 根据节点编号查询字典条目。 |
| [`get`](#get-44) | 根据字典编号查询字典条目。 |
| [`listChildNodes`](#listchildnodes) | 查询子节点列表。 |
| [`listByParentNode(单参数)`](#listbyparentnode-单参数) | 根据父节点编号查询。 |
| [`listByParentNode(双参数)`](#listbyparentnode-双参数) | 根据父节点编号和语言查询。 |

<a id="相关对象"></a>
## 相关对象

<a id="opensdkdictentrynotifydto"></a>
### OpenSdkDictEntryNotifyDTO

基线类：`robot.glory.framework.sdk.unify.model.DictEntryNotifyDTO`

| 字段名 | 字段类型 | 解释 |
| --- | --- | --- |
| dictCode | String | 字典词条编号 |
| dictValue | String | 字典词条值 |
| dictText | String | 字典词条文本 |
| dictNodeCode | String | 所属字典节点 |
| langType | String | 语言类型 |
| sysCode | String | 所属业务系统 |
| defaultType | Integer | 是否默认 |
| weight | Integer | 权重 |

<a id="opensdkdictnodenotifydto"></a>
### OpenSdkDictNodeNotifyDTO

基线类：`robot.glory.framework.sdk.unify.model.DictNodeNotifyDTO`

| 字段名 | 字段类型 | 解释 |
| --- | --- | --- |
| nodeCode | String | 节点ID |
| nodeValue | String | 节点值 |
| nodeName | String | 节点名称 |
| sysCode | String | 所属业务系统 |
| parentId | String | 父节点ID |
| weight | Integer | 权重 |
| defaultType | Integer | 是否默认,0非默认,1默认 |
| children | List&lt;OpenSdkDictNodeNotifyDTO&gt; | 子节点 |

<a id="listbynode"></a>
## listByNode

根据节点编号查询字典条目。

**sdk调用：** `OpenSdkDictHelper.listByNode(nodeCode, langType)`

**输入字段**

| 字段名 | 字段类型 | 解释 |
| --- | --- | --- |
| `nodeCode` | 字符串 | 节点编号 |
| `langType` | [OpenSdkLangTypeEnum](../06-baseline/enums.md#enum-opensdklangtypeenum) | 语言类型 |

**输出字段**

| 字段类型 | 解释 |
| --- | --- |
| List&lt;OpenSdkDictEntryNotifyDTO&gt; | 字典条目集合 |

<a id="get-44"></a>
## get

根据字典编号查询字典条目。

**sdk调用：** `OpenSdkDictHelper.get(dictCode, langType)`

**输入字段**

| 字段名 | 字段类型 | 解释 |
| --- | --- | --- |
| `dictCode` | 字符串 | 字典编号 |
| `langType` | [OpenSdkLangTypeEnum](../06-baseline/enums.md#enum-opensdklangtypeenum) | 语言类型 |

**输出字段**

| 字段类型 | 解释 |
| --- | --- |
| OpenSdkDictEntryNotifyDTO | 字典条目 |

<a id="listchildnodes"></a>
## listChildNodes

查询子节点列表。

**sdk调用：** `OpenSdkDictHelper.listChildNodes(nodeCode, langType)`

**输入字段**

| 字段名 | 字段类型 | 解释 |
| --- | --- | --- |
| `nodeCode` | 字符串 | 节点编号 |
| `langType` | [OpenSdkLangTypeEnum](../06-baseline/enums.md#enum-opensdklangtypeenum) | 语言类型 |

**输出字段**

| 字段类型 | 解释 |
| --- | --- |
| List&lt;OpenSdkDictNodeNotifyDTO&gt; | 子节点集合 |

<a id="listbyparentnode-单参数"></a>
## listByParentNode(单参数)

根据父节点编号查询。

**sdk调用：** `OpenSdkDictHelper.listByParentNode(parentNodeCode)`

**输入字段**

| 字段名 | 字段类型 | 解释 |
| --- | --- | --- |
| `parentNodeCode` | 字符串 | 父节点编号 |

**输出字段**

| 字段类型 | 解释 |
| --- | --- |
| List&lt;OpenSdkDictEntryNotifyDTO&gt; | 字典条目集合 |

<a id="listbyparentnode-双参数"></a>
## listByParentNode(双参数)

根据父节点编号和语言查询。

**sdk调用：** `OpenSdkDictHelper.listByParentNode(parentNodeCode, langType)`

**输入字段**

| 字段名 | 字段类型 | 解释 |
| --- | --- | --- |
| `parentNodeCode` | 字符串 | 父节点编号 |
| `langType` | [OpenSdkLangTypeEnum](../06-baseline/enums.md#enum-opensdklangtypeenum) | 语言类型 |

**输出字段**

| 字段类型 | 解释 |
| --- | --- |
| List&lt;OpenSdkDictEntryNotifyDTO&gt; | 字典条目集合 |
