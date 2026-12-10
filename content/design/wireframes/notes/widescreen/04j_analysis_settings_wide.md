# Passage Analysis Settings (Widescreen)

Manage summary, grammar and vocabulary visibility and open supporting resources.

[SVG](../../widescreen/04j_analysis_settings_wide.svg) · [Other layout notes](../mobile/04j_analysis_settings.md) · [Gallery](../../preview.html#analysis-settings)

## Entry and return

- From [设置（日语）](04_settings_wide.md) via `课文解读`.
- From [设置（英语）](04c_settings_english_wide.md) via `课文解读`.
- From [设置（韩语）](04r_settings_korean_wide.md) via `课文解读`.

Use the originating view for Back or Cancel when an action below routes to the caller. Preserve its selection and scroll position.

| Control or event | Destination and behavior |
| --- | --- |
| 参考语言 | [参考语言](04d_reference_languages_wide.md) |
| 语言包与模型 | [离线资源](03_resource_manager_wide.md) |
| 模型路由 | [模型路由](04v_model_routing_wide.md) |
| 远端 API 配置 | [远端 API 配置](04t_api_profiles_wide.md) |
| 返回 | [Originating screen](../../README.md#shared-navigation-and-overlays). Return to the active settings profile. |
| 摘要 / 语法 / 单词 | Same screen. Change the view preferences in place. |
| 跨篇复习 | Same screen. Enable or pause the shared cross-article index and its associated lists. |

## Layout and accepted constraints

Use the content labels `语法` and `单词` for their switches.

The same controls can be reached from the analysis area of Settings.

Keep analysis local and asynchronous. Reuse active reference preferences instead of introducing a separate translation-language order. Settings changes preserve accepted session state.

[Preferences and configuration](../../../product/vision-and-prd.md#34-preferences--configuration-04_settingssvg--04_settings_widesvg) · [Preference and backup contracts](../../../architecture/storage-and-backup.md#5-preferences-transfer-and-evolution)
