# Model Routing (Portrait)

Assign each LLM-assisted scenario independently to a local provider or a configured remote API profile, model, and thinking-depth setting.

[SVG](../../mobile/04v_model_routing.svg) · [Other layout notes](../widescreen/04v_model_routing_wide.md) · [Gallery](../../preview.html#model-routing)

## Entry and return

- From [课文解读设置](04j_analysis_settings.md) via `模型路由`.
- From [远端 API 配置](04t_api_profiles.md) via `按场景分配模型`.

| Control or event | Destination and behavior |
| --- | --- |
| 句子翻译 / 文章摘要 / 语境词汇与语法 / 结构化分句分词 / 陌生词拼写与读音 | Same screen or inline picker sheet. Selects local route or any enabled remote profile, target model, and optional thinking-depth override. |
| 远端不可用时回退本地 | Same screen. Toggles automatic local fallback when offline or when a remote call fails. |
| 管理远端 API 配置 | [远端 API 配置](04t_api_profiles.md). |
| 返回 | Originating screen. |

## Layout and accepted constraints

List all five scenarios in one card with the current route clearly visible beneath each scenario label. Persist route changes immediately through `saveTaskModelRoutes`.

[Remote LLM providers and structured outputs](../../../subsystems/remote-llm-and-routing.md#4-per-task-model-routing-taskmodelroutingconfig) · [Engine protocol](../../../architecture/engine-protocol.md#7-remote-llm-profiles-subscription-auth-and-per-task-routing-operations)
