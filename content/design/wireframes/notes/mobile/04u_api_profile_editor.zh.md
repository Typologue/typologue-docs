# 编辑 API 配置（竖屏）

创建或编辑第三方大语言模型 API 配置，切换 API 密钥与订阅登录方式，配置思考深度抑制，并探测结构化输出连通性。

[SVG](../../mobile/04u_api_profile_editor.svg) · [另一布局说明](../widescreen/04u_api_profile_editor_wide.md) · [画廊预览](../../preview.html#api-profile-editor)

## 进入与返回

- 从[远端 API 配置](04t_api_profiles.md)点击 `添加配置` 或点击已有配置行进入。

| 控件或事件 | 目标页面与行为 |
| --- | --- |
| 认证方式（`API 密钥` / `订阅登录`） | 留在当前页面。在只写 API 密钥输入与 OAuth / 订阅登录（`登录订阅` / `退出登录`）之间切换凭证区域。 |
| 获取模型 | 留在当前页面。调用 `fetchRemoteProviderModels` 并填充可选模型建议列表。 |
| 思考深度 | 留在当前页面。选择 `关闭`、`极简`、`低`、`中` 或 `高`（默认为 `关闭`）。 |
| 测试连接 | 留在当前页面。使用受语法约束的 JSON Schema 探测调用 `testRemoteProviderProfile`，并显示延迟或失败状态。 |
| 保存 / 取消 / 删除配置 | [远端 API 配置](04t_api_profiles.md)。删除配置会将依赖该配置的任务路由重置为本地默认值。 |
| 返回 | [远端 API 配置](04t_api_profiles.md)。 |

## 布局与已采纳约束

对于已保存的 API 密钥仅显示脱敏提示；编辑时若密钥字段留空，则保留已存储的密钥。对非回环 `http://` 网址给出明确的校验拒绝提示。

[远端大语言模型与结构化输出](../../../subsystems/remote-llm-and-routing.md) · [存储结构](../../../architecture/storage-and-backup.md#8-remote-llm-profiles-credentials-and-task-model-routing)
