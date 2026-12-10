# Daily Study Target (Widescreen)

Set the target in characters or words for a selected learning language.

[SVG](../../widescreen/04b_daily_study_wide.svg) · [Other layout notes](../mobile/04b_daily_study.md) · [Gallery](../../preview.html#daily-study)

## Entry and return

- From [设置（日语）](04_settings_wide.md) via `每日学习量`.
- From [设置（英语）](04c_settings_english_wide.md) via `每日学习量`.
- From [设置（韩语）](04r_settings_korean_wide.md) via `每日学习量`.

After Save, Cancel or Back, return to the originating Settings profile and restore its scroll position and keyboard focus. Language selection inside the editor keeps a draft for each language. Save applies the language shown in the editor.

| Control or event | Destination and behavior |
| --- | --- |
| 学习语言 | [选择学习语言](04e_learning_language_wide.md) |
| 保存 / 取消 | [Originating screen](../../README.md#shared-navigation-and-overlays). Return to the selected Settings profile. |
| 滑块 / 字数 / 词数 / 略多 | Same screen. Update the value, direction and time estimate in place. |

## Layout and accepted constraints

Show the same numeric entry, units, toggle and estimate in one workspace.

The slider and numeric field share a value. A valid target is a whole number from 1 to 10,000. Keep invalid input visible with the range message until it is corrected or changed using the slider. Display an estimate for the current language, amount and unit, and mark the estimate when it uses the learner’s saved pace. The Boolean setting selects slightly above or below with slightly below as default. The target applies to whole-sentence suggestions.

[Preferences and configuration](../../../product/vision-and-prd.md#34-preferences--configuration-04_settingssvg--04_settings_widesvg) · [Preference and backup contracts](../../../architecture/storage-and-backup.md#5-preferences-transfer-and-evolution)
