# Choose Resource File (Widescreen)

Choose a manually obtained resource file using the system file picker.

[SVG](../../widescreen/03h_resource_file_picker_wide.svg) · [Other layout notes](../mobile/03h_resource_file_picker.md) · [Gallery](../../preview.html#resource-file-picker)

## Entry and return

- Open `导入资源` or `导入` from [离线资源](03_resource_manager_wide.md).
- Use `导入更新` from [语言资料包](03b_language_pack_wide.md), [语言模型](03c_language_model_wide.md), [翻译模型](03d_translation_model_wide.md) or [朗读语音包](03e_voice_pack_wide.md).

| Control or event | Destination and behavior |
| --- | --- |
| 选择文件 | [导入资源预览](03i_resource_import_review_wide.md) |
| 取消 | [Originating screen](../../README.md#shared-navigation-and-overlays) |

## Layout and accepted constraints

This frame illustrates the host picker handoff and a file selected from the Downloads folder. Use the host’s actual picker. Learners obtain files themselves, for example from a public GitHub release.
Opening a file creates a preview. Carry any expected pack identity for an update. Keep the resource list, selection and scroll position on cancel. For keyboard entry, return focus to the action that opened the picker.

If validation fails, Choose resource file reopens this picker from the import screen with the same update constraints. Cancel returns to the original resource screen.

[Import storage contract](../../../architecture/storage-and-backup.md#31-published-pack-and-local-installation-formats) · [Resource import design](../../../product/vision-and-prd.md#332-importing-local-resource-files)
