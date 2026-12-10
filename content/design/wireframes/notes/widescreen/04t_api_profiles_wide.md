# Remote API Profiles (Widescreen)

Manage optional third-party LLM API keys and subscription sign-in profiles in one unified place.

[SVG](../../widescreen/04t_api_profiles_wide.svg) · [Other layout notes](../mobile/04t_api_profiles.md) · [Gallery](../../preview.html#api-profiles)

## Entry and return

- From [课文解读设置](04j_analysis_settings_wide.md) via `远端 API 配置`.
- From [模型路由](04v_model_routing_wide.md) via `管理远端 API 配置`.
- From [编辑 API 配置](04u_api_profile_editor_wide.md) via `保存 / 取消 / 删除配置`.

Use the originating view for Back when returning to Article Analysis settings or Model Routing. Preserve scroll position and focus.

| Control or event | Destination and behavior |
| --- | --- |
| Profile row | [编辑 API 配置](04u_api_profile_editor_wide.md) loaded with the selected profile. |
| 添加配置 | [编辑 API 配置](04u_api_profile_editor_wide.md) in create mode. |
| 按场景分配模型 | [模型路由](04v_model_routing_wide.md). |
| 返回 | Originating screen. |

## Layout and accepted constraints

Display each profile's name, protocol, default model, thinking-depth setting, and non-secret credential state in a single scannable row. Never display raw API keys or OAuth tokens.

[Remote LLM providers and structured outputs](../../../subsystems/remote-llm-and-routing.md) · [Engine protocol](../../../architecture/engine-protocol.md#7-remote-llm-profiles-subscription-auth-and-per-task-routing-operations)
