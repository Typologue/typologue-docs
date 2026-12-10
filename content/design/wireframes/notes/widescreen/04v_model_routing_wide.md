# Model Routing (Widescreen)

Assign each LLM-assisted scenario independently to a local provider or a configured remote API profile, model, and thinking-depth setting.

[SVG](../../widescreen/04v_model_routing_wide.svg) · [Other layout notes](../mobile/04v_model_routing.md) · [Gallery](../../preview.html#model-routing)

## Entry and return

- From [课文解读设置](04j_analysis_settings_wide.md) via `模型路由`.
- From [远端 API 配置](04t_api_profiles_wide.md) via `按场景分配模型`.

| Control or event | Destination and behavior |
| --- | --- |
| Scenario source selector | Same screen. Switches a scenario between its local default and any enabled remote API profile. |
| Model input / selector | Same screen (shown when routed to a remote profile). Picks or enters the exact model ID for that scenario. |
| 思考深度 selector | Same screen (shown when routed to a remote profile). Inherits the profile default or overrides thinking depth for that scenario. |
| 远端不可用时回退本地 | Same screen. Toggles automatic local fallback. |
| 管理远端 API 配置 | [远端 API 配置](04t_api_profiles_wide.md). |
| 返回 | Originating screen. |

## Layout and accepted constraints

Keep each scenario's provider selector, model field, and thinking-depth control on one horizontal row in widescreen. Hide remote-only model and thinking selectors when a scenario uses a local provider (such as `本地分词器`).

[Remote LLM providers and structured outputs](../../../subsystems/remote-llm-and-routing.md#4-per-task-model-routing-taskmodelroutingconfig) · [Engine protocol](../../../architecture/engine-protocol.md#7-remote-llm-profiles-subscription-auth-and-per-task-routing-operations)
