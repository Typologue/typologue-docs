# 远端 API 配置（宽屏）

在一个统一页面中管理可选的第三方 LLM API 密钥与订阅登录配置。

[SVG](../../widescreen/04t_api_profiles_wide.svg) · [其他布局说明](../mobile/04t_api_profiles.md) · [图库](../../preview.html#api-profiles)

## 进入与返回

- 从 [课文解读设置](04j_analysis_settings_wide.md) 通过 `远端 API 配置` 进入。
- 从 [模型路由](04v_model_routing_wide.md) 通过 `管理远端 API 配置` 进入。
- 从 [编辑 API 配置](04u_api_profile_editor_wide.md) 通过 `保存 / 取消 / 删除配置` 返回。

返回“课文解读设置”或“模型路由”时回到来源视图，并保留滚动位置与焦点。

| 控件或事件 | 目标页面与行为 |
| --- | --- |
| 配置列表行 | 打开 [编辑 API 配置](04u_api_profile_editor_wide.md) 并加载所选配置。 |
| 添加配置 | 以新建模式打开 [编辑 API 配置](04u_api_profile_editor_wide.md)。 |
| 按场景分配模型 | [模型路由](04v_model_routing_wide.md)。 |
| 返回 | 来源页面。 |

## 布局与已确认约束

在单行清晰易扫的列表项中展示每条配置的名称、接口协议、默认模型、思考深度设置以及非机密凭证状态。切勿显示原始 API 密钥或 OAuth 令牌。

[远端 LLM 提供商与结构化输出](../../../subsystems/remote-llm-and-routing.md) · [引擎协议](../../../architecture/engine-protocol.md#7-remote-llm-profiles-subscription-auth-and-per-task-routing-operations)
