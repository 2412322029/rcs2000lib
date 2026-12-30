---
title: "MessageReportOpenSdk(消息上报SDK)"
section: "SDK"
type: category
source: "https://192.168.6.21/web/rcs/docs/sdk/#messagereportopensdk-消息上报sdk"
items: ["report"]
tags: ["Message", "Report", "Open", "Sdk", "消息上报SDK"]
---

<a id="messagereportopensdk-消息上报sdk"></a>
# MessageReportOpenSdk(消息上报SDK)

> 分区: SDK · 条目: 1 · 原页锚点: `messagereportopensdk-消息上报sdk`

## 目录

| 条目 | 说明 |
| --- | --- |
| [`report`](#report) | 上报消息给第三方。 |

<a id="report"></a>
## report

上报消息给第三方。

**sdk调用：** `messageReportOpenSdk.report(appCode, path, method, subTaskCode, reportStartSlot)`

**输入字段**

| 字段名 | 字段类型 | 解释 |
| --- | --- | --- |
| `appCode` | 字符串 | 第三方应用注册编号 |
| `path` | 字符串 | 通知第三方相对路径 |
| `method` | 字符串 | 上报方法名 |
| `subTaskCode` | 字符串 | 上报的子任务编号 |
| `reportStartSlot` | 布尔值 | true上报起点 false上报终点 |

无返回值
