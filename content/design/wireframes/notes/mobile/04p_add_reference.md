# Add Reference Language (Portrait)

Add a language to the global reference library.

[SVG](../../mobile/04p_add_reference.svg) · [Other layout notes](../widescreen/04p_add_reference_wide.md) · [Gallery](../../preview.html#add-reference)

## Entry and return

- From [参考语言](04d_reference_languages.md) via `添加语言`.

Use the originating view for Back or Cancel when an action below routes to the caller. Preserve its selection and scroll position.

| Control or event | Destination and behavior |
| --- | --- |
| 添加 / 取消 | [参考语言](04d_reference_languages.md) |
| 搜索 / 选中候选 | Same screen. Filter and select within the chooser. |

## Layout and accepted constraints

Keep search, selection and confirmation within one overlay.

Support languages the app exposes for reference. Add to the current global draft without raising the two-reference cap for active study. Prevent duplicate entries and preserve current explicit profile overrides.

[Preferences and configuration](../../../product/vision-and-prd.md#34-preferences--configuration-04_settingssvg--04_settings_widesvg) · [Preference and backup contracts](../../../architecture/storage-and-backup.md#5-preferences-transfer-and-evolution)
