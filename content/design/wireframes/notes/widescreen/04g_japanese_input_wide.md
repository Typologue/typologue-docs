# Japanese Input Mode (Widescreen)

Set the input mode for future Japanese practice plans.

[SVG](../../widescreen/04g_japanese_input_wide.svg) · [Other layout notes](../mobile/04g_japanese_input.md) · [Gallery](../../preview.html#japanese-input)

## Entry and return

- From [设置（日语）](04_settings_wide.md) via `输入方式`.

Use the originating view for Back or Cancel when an action below routes to the caller. Preserve its selection and scroll position.

| Control or event | Destination and behavior |
| --- | --- |
| 选择模式 / 取消 | [设置（日语）](04_settings_wide.md) |

## Layout and accepted constraints

Expose both options in a keyboard-operable overlay.

Direct romaji uses nn for ん and the Japanese IME consumes committed input. Preserve the active session’s pinned plan and its partial input.

[Preferences and configuration](../../../product/vision-and-prd.md#34-preferences--configuration-04_settingssvg--04_settings_widesvg) · [Preference and backup contracts](../../../architecture/storage-and-backup.md#5-preferences-transfer-and-evolution)
