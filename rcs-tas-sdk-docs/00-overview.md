---
title: "OPEN-SDK说明"
section: "OPEN-SDK说明"
type: overview
source: "https://192.168.6.21/web/rcs/docs/sdk/"
---

# OPEN-SDK说明

> 来源: https://192.168.6.21/web/rcs/docs/sdk/ · 抓取日期: 2026-12-30 · 完整条目索引见 [catalog.md](catalog.md)

<a id="文档编写目的"></a>
## 文档编写目的

本文描述机器人调度产品的对外开放的sdk文档，基于groovy脚本，描述了SDK的功能、输入、输出。读者阅读后，能够在TAS业务编排界面，进行二次开发，实现定制功能。

<a id="预期读者"></a>
## 预期读者

使用调度系统进行编排的人员。

<a id="使用前言"></a>
## 使用前言

脚本内调用open-sdk时，需要import以下内容

```java
import robot.glory.tas.open.sdk.param.*;
import robot.glory.tas.open.sdk.dto.*;
import robot.glory.tas.open.sdk.basic.domain.*;
import robot.glory.tas.open.sdk.basic.dto.*;
import robot.glory.tas.open.sdk.basic.info.*;
import robot.glory.tas.open.sdk.basic.param.v3.*;
import robot.glory.tas.open.sdk.basic.param.*;
import robot.glory.tas.open.sdk.basic.result.v3.*;
import robot.glory.tas.open.sdk.basic.result.*;
import robot.glory.tas.open.sdk.basic.vo.*;
import robot.glory.tas.open.sdk.constant.cms.*;
import robot.glory.tas.open.sdk.constant.tas.*;
import robot.glory.tas.open.sdk.enums.cms.*;
import robot.glory.tas.open.sdk.enums.glory.*;
import robot.glory.tas.open.sdk.enums.tas.*;
import robot.glory.tas.open.sdk.enums.*;
import robot.glory.tas.open.sdk.errorCode.*;
import robot.glory.tas.open.sdk.utils.glory.collection.*;
import robot.glory.tas.open.sdk.utils.glory.context.*;
import robot.glory.tas.open.sdk.utils.glory.date.*;
import robot.glory.tas.open.sdk.utils.glory.dict.*;
import robot.glory.tas.open.sdk.utils.glory.excel.*;
import robot.glory.tas.open.sdk.utils.glory.json.*;
import robot.glory.tas.open.sdk.utils.glory.redis.*;
import robot.glory.tas.open.sdk.utils.glory.String.*;
import robot.glory.tas.open.sdk.utils.glory.sysParam.*;
import robot.glory.tas.open.sdk.utils.glory.unify.*;
import robot.glory.tas.open.sdk.utils.glory.unifyApplication.*;
import robot.glory.tas.open.sdk.utils.glory.uuid.*;
import robot.glory.tas.open.sdk.utils.tas.http.*;
import robot.glory.tas.open.sdk.utils.tas.*;
```
