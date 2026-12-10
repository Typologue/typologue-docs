# 模型路由（竖屏）

为每个大语言模型辅助场景独立分配本地提供方或已配置的远端 API 配置、目标模型及思考深度设置。

[SVG](../../mobile/04v_model_routing.svg) · [另一布局说明](../widescreen/04v_model_routing_wide.md) · [画廊预览](../../preview.html#model-routing)

## 进入与返回

- 从[课文解读设置](04j_analysis_settings.md)点击 `模型路由` 进入。
- 从[远端 API 配置](04t_api_profiles.md)点击 `按场景分配模型` 进入。

| 控件或事件 | 目标页面与行为 |
| --- | --- |
| 句子翻译 / 文章摘要 / 语境词汇与语法 / 结构化分句分词 / 陌生词拼写与读音 | 留在当前页面或打开内联选择浮层。选择本地路由或任意已启用的远端配置、目标模型及可选的思考深度覆盖值。 |
| 远端不可用时回退本地 | 留在当前页面。切换离线或远端调用失败时是否自动回退至本地执行。 |
| 管理远端 API 配置 | [远端 API 配置](04t_api_profiles.md)。 |
| 返回 | 来源页面。 |

## 布局与已采纳约束

在单个卡片内列出全部五个场景，并在每个场景标签下方清晰显示当前路由。路由变更会立即通过 `saveTaskModelRoutes` 持久化保存。

[远端大语言模型与结构化输出](../../../subsystems/remote-llm-and-routing.md#4-per-task-model-routing-taskmodelroutingconfig) · [引擎协议](../../../architecture/engine-protocol.md#7-remote-llm-profiles-subscription-auth-and-per-task-routing-operations)
