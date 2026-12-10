# 模型路由（宽屏）

为每个 LLM 辅助场景独立分配本地提供方或已配置的远端 API 配置、模型与思考深度设置。

[SVG](../../widescreen/04v_model_routing_wide.svg) · [其他布局说明](../mobile/04v_model_routing.md) · [图库](../../preview.html#model-routing)

## 进入与返回

- 从 [课文解读设置](04j_analysis_settings_wide.md) 通过 `模型路由` 进入。
- 从 [远端 API 配置](04t_api_profiles_wide.md) 通过 `按场景分配模型` 进入。

| 控件或事件 | 目标页面与行为 |
| --- | --- |
| 场景来源选择器 | 同一页面。在本地默认提供方与任意已启用的远端 API 配置之间切换某场景的来源。 |
| 模型输入 / 选择器 | 同一页面（当路由至远端配置时显示）。为该场景选择或输入准确的模型 ID。 |
| `思考深度` 选择器 | 同一页面（当路由至远端配置时显示）。继承配置默认值或为该场景覆盖思考深度。 |
| 远端不可用时回退本地 | 同一页面。切换自动回退本地的开关状态。 |
| 管理远端 API 配置 | [远端 API 配置](04t_api_profiles_wide.md)。 |
| 返回 | 来源页面。 |

## 布局与已确认约束

在宽屏视图中将每个场景的提供方选择器、模型字段和思考深度控件保持在同一水平行内。当场景使用本地提供方（例如 `本地分词器`）时，隐藏仅用于远端的模型和思考深度选择器。

[远端 LLM 提供商与结构化输出](../../../subsystems/remote-llm-and-routing.md#4-per-task-model-routing-taskmodelroutingconfig) · [引擎协议](../../../architecture/engine-protocol.md#7-remote-llm-profiles-subscription-auth-and-per-task-routing-operations)
