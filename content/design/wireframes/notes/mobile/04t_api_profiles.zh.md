# 远端 API 配置（竖屏）

集中管理可选的第三方大语言模型 API 密钥与订阅登录配置。

[SVG](../../mobile/04t_api_profiles.svg) · [另一布局说明](../widescreen/04t_api_profiles_wide.md) · [画廊预览](../../preview.html#api-profiles)

## 进入与返回

- 从[课文解读设置](04j_analysis_settings.md)点击 `远端 API 配置` 进入。
- 从[模型路由](04v_model_routing.md)点击 `管理远端 API 配置` 进入。
- 从[编辑 API 配置](04u_api_profile_editor.md)点击 `保存 / 取消 / 删除配置` 返回。

点击“返回”回到课文解读设置或模型路由来源页面，并保留滚动位置与焦点。

| 控件或事件 | 目标页面与行为 |
| --- | --- |
| 配置列表行 | [编辑 API 配置](04u_api_profile_editor.md)，并载入所选配置。 |
| 添加配置 | [编辑 API 配置](04u_api_profile_editor.md)，以新建模式打开。 |
| 按场景分配模型 | [模型路由](04v_model_routing.md)。 |
| 返回 | 来源页面。 |

## 布局与已采纳约束

展示每项配置的用户名称、默认模型以及非机密凭证状态（`已登录`、`已配置密钥`、`登录已过期` 或 `未配置凭证`）。切勿在列表中显示原始 API 密钥或 OAuth 令牌。

将操作按钮组（`添加配置` 和 `按场景分配模型`）紧贴置于配置列表卡片下方。

[远端大语言模型与结构化输出](../../../subsystems/remote-llm-and-routing.md) · [引擎协议](../../../architecture/engine-protocol.md#7-remote-llm-profiles-subscription-auth-and-per-task-routing-operations)
