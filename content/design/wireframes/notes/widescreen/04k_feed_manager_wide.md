# Feed Sources (Widescreen)

Manage public feed preferences and open the local source editor.

[SVG](../../widescreen/04k_feed_manager_wide.svg) · [Other layout notes](../mobile/04k_feed_manager.md) · [Gallery](../../preview.html#feed-manager)

## Entry and return

- From [筛选资讯来源](02e_source_filter_wide.md) via `管理资讯来源`.
- From [设置（日语）](04_settings_wide.md) via `资讯来源`.
- From [设置（英语）](04c_settings_english_wide.md) via `资讯来源`.
- From [设置（韩语）](04r_settings_korean_wide.md) via `资讯来源`.
- From [编辑资讯来源](04l_feed_editor_wide.md) via `保存 / 取消`.

Use the originating view for Back or Cancel when an action below routes to the caller. Preserve its selection and scroll position.

| Control or event | Destination and behavior |
| --- | --- |
| 添加来源 / 编辑来源 | [编辑资讯来源](04l_feed_editor_wide.md) |
| 返回 | [Originating screen](../../README.md#shared-navigation-and-overlays). Return to the discovery source filter or Settings. |

## Layout and accepted constraints

Show a readable feed list inside the settings rail.

Keep source identity stable and read feeds within the permitted offline-first network boundary. Keep the existing discovery search filter when returning from source management.

[Preferences and configuration](../../../product/vision-and-prd.md#34-preferences--configuration-04_settingssvg--04_settings_widesvg) · [Preference and backup contracts](../../../architecture/storage-and-backup.md#5-preferences-transfer-and-evolution)
