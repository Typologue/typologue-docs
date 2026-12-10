# 编辑 API 配置（宽屏）

创建或编辑第三方 LLM API 配置，在 API 密钥与订阅登录之间切换，配置思考深度抑制，并探测结构化输出连通性。

[SVG](../../widescreen/04u_api_profile_editor_wide.svg) · [其他布局说明](../mobile/04u_api_profile_editor.md) · [图库](../../preview.html#api-profile-editor)

## 进入与返回

- 从 [远端 API 配置](04t_api_profiles_wide.md) 通过 `添加配置` 或已有配置列表行进入。

| 控件或事件 | 目标页面与行为 |
| --- | --- |
| 认证方式（`API 密钥` / `订阅登录`） | 同一页面。在只写 API 密钥输入与 OAuth / 订阅登录（`登录订阅` / `退出登录`）之间切换凭证区域。 |
| 获取模型 | 同一页面。调用 `fetchRemoteProviderModels` 并填充可选模型建议列表。 |
| 思考深度 / 超时时间 / 启用此配置 | 同一页面。原地更新配置默认值。 |
| 测试连接 | 同一页面。发送最小语法约束探测请求，并显示验证延迟或错误信息。 |
| 保存 / 取消 / 删除配置 | [远端 API 配置](04t_api_profiles_wide.md)。删除配置会清除绑定到被移除配置的路由。 |
| 返回 | [远端 API 配置](04t_api_profiles_wide.md)。 |

## 布局与已确认约束

将 `配置名称` 与 `接口协议` 成对排放在第 1 行，将 `思考深度`、`超时时间（秒）` 与 `启用此配置` 放在同一对齐控件行中，并将 `测试连接` / `删除配置` 与 `取消` / `保存` 分隔开。保存后切勿回显原始机密凭证。

[远端 LLM 提供商与结构化输出](../../../subsystems/remote-llm-and-routing.md) · [存储 Schema](../../../architecture/storage-and-backup.md#8-remote-llm-profiles-credentials-and-task-model-routing)
