# Edit API Profile (Portrait)

Create or edit a third-party LLM API profile, switch between API key and subscription sign-in, configure thinking suppression, and probe structured-output connectivity.

[SVG](../../mobile/04u_api_profile_editor.svg) · [Other layout notes](../widescreen/04u_api_profile_editor_wide.md) · [Gallery](../../preview.html#api-profile-editor)

## Entry and return

- From [远端 API 配置](04t_api_profiles.md) via `添加配置` or an existing profile row.

| Control or event | Destination and behavior |
| --- | --- |
| 认证方式 (`API 密钥` / `订阅登录`) | Same screen. Switches the credential section between write-only API key entry and OAuth/subscription sign-in (`登录订阅` / `退出登录`). |
| 获取模型 | Same screen. Calls `fetchRemoteProviderModels` and populates selectable model suggestions. |
| 思考深度 | Same screen. Selects `关闭`, `极简`, `低`, `中`, or `高` (default `关闭`). |
| 测试连接 | Same screen. Calls `testRemoteProviderProfile` with a grammar-constrained JSON-schema probe and shows latency or failure status. |
| 保存 / 取消 / 删除配置 | [远端 API 配置](04t_api_profiles.md). Deleting resets dependent task routes to local defaults. |
| 返回 | [远端 API 配置](04t_api_profiles.md). |

## Layout and accepted constraints

Show only a masked hint for already saved API keys; leaving the key field blank on edit preserves the stored secret. Reject non-loopback `http://` URLs with a clear validation message.

[Remote LLM providers and structured outputs](../../../subsystems/remote-llm-and-routing.md) · [Storage schema](../../../architecture/storage-and-backup.md#8-remote-llm-profiles-credentials-and-task-model-routing)
