# Reference Languages (Widescreen)

Maintain the ordered global library and per-learning-language override.

[SVG](../../widescreen/04d_reference_languages_wide.svg) · [Other layout notes](../mobile/04d_reference_languages.md) · [Gallery](../../preview.html#reference-languages)

## Entry and return

- From [设置（日语）](04_settings_wide.md) via `参考语言`.
- From [设置（英语）](04c_settings_english_wide.md) via `参考语言`.
- From [设置（韩语）](04r_settings_korean_wide.md) via `参考语言`.
- From [选择参考语言](04f_reference_picker_wide.md) via `选择语言 / 不使用 / 取消`.
- From [添加参考语言](04p_add_reference_wide.md) via `添加 / 取消`.
- From [课文解读设置](04j_analysis_settings_wide.md) via `参考语言`.

Use the originating view for Back or Cancel when an action below routes to the caller. Preserve its selection and scroll position.

| Control or event | Destination and behavior |
| --- | --- |
| 添加语言 | [添加参考语言](04p_add_reference_wide.md) |
| 学习语言 | [选择学习语言](04e_learning_language_wide.md) |
| 首选参考语言 / 第二参考语言 | [选择参考语言](04f_reference_picker_wide.md) |
| 保存 / 取消 | [Originating screen](../../README.md#shared-navigation-and-overlays). Return to Settings or the source analysis panel. |
| 拖动 / 移除 / 使用全局顺序 | Same screen. Edit the staged list and affected inherited choices. |

## Layout and accepted constraints

Place global priority and the selected learning profile side by side.

The global list can contain many languages. Resolve at most two distinct references per learning language and exclude that learning language. Preserve explicit custom order and restore inheritance from the switch. Keep locale independent.

[Preferences and configuration](../../../product/vision-and-prd.md#34-preferences--configuration-04_settingssvg--04_settings_widesvg) · [Preference and backup contracts](../../../architecture/storage-and-backup.md#5-preferences-transfer-and-evolution)
