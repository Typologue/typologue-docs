# Edit Feed Source (Portrait)

Add or update a source’s name, URL, learning language and enabled state.

[SVG](../../mobile/04l_feed_editor.svg) · [Other layout notes](../widescreen/04l_feed_editor_wide.md) · [Gallery](../../preview.html#feed-editor)

## Entry and return

- From [资讯来源](04k_feed_manager.md) via `添加来源 / 编辑来源`.

Use the originating view for Back or Cancel when an action below routes to the caller. Preserve its selection and scroll position.

| Control or event | Destination and behavior |
| --- | --- |
| 学习语言 | [选择学习语言](04e_learning_language.md) |
| 保存 / 取消 | [资讯来源](04k_feed_manager.md) |

## Layout and accepted constraints

Use vertical fields with a touch-friendly language picker.

Resolve the source by stable ID. Validate the public feed address and keep the edited fields after validation errors. Configured source URLs illustrate the form.

[Preferences and configuration](../../../product/vision-and-prd.md#34-preferences--configuration-04_settingssvg--04_settings_widesvg) · [Preference and backup contracts](../../../architecture/storage-and-backup.md#5-preferences-transfer-and-evolution)
