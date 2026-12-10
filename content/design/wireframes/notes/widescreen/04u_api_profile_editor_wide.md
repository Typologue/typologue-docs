# Edit API Profile (Widescreen)

Create or edit a third-party LLM API profile, switch between API key and subscription sign-in, configure thinking suppression, and probe structured-output connectivity.

[SVG](../../widescreen/04u_api_profile_editor_wide.svg) · [Other layout notes](../mobile/04u_api_profile_editor.md) · [Gallery](../../preview.html#api-profile-editor)

## Entry and return

- From [远端 API 配置](04t_api_profiles_wide.md) via `添加配置` or an existing profile row.

| Control or event | Destination and behavior |
| --- | --- |
| 认证方式 (`API 密钥` / `订阅登录`) | Same screen. Switches the credential section between write-only API key entry and OAuth/subscription sign-in (`登录订阅` / `退出登录`). |
| 获取模型 | Same screen. Calls `fetchRemoteProviderModels` and populates selectable model suggestions. |
| 思考深度 / 超时时间 / 启用此配置 | Same screen. Updates profile defaults in place. |
| 测试连接 | Same screen. Sends a minimal grammar-constrained probe and displays verification latency or error. |
| 保存 / 取消 / 删除配置 | [远端 API 配置](04t_api_profiles_wide.md). Deleting clears routes bound to the removed profile. |
| 返回 | [远端 API 配置](04t_api_profiles_wide.md). |

## Layout and accepted constraints

Pair `配置名称` with `接口协议` on row 1, place `思考深度`, `超时时间（秒）`, and `启用此配置` on one aligned control row, and keep `测试连接` / `删除配置` separated from `取消` / `保存`. Never echo raw secrets after save.

[Remote LLM providers and structured outputs](../../../subsystems/remote-llm-and-routing.md) · [Storage schema](../../../architecture/storage-and-backup.md#8-remote-llm-profiles-credentials-and-task-model-routing)
