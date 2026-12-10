# Resource Import Preview (Portrait)

Confirm the selected resource and check storage use before starting import.

[SVG](../../mobile/03i_resource_import_review.svg) · [Other layout notes](../widescreen/03i_resource_import_review_wide.md) · [Gallery](../../preview.html#resource-import-review)

## Entry and return

- From [选择资源文件](03h_resource_file_picker.md) after the resource manifest is validated.

| Control or event | Destination and behavior |
| --- | --- |
| 导入 | [正在导入](03f_resource_transfer.md) |
| 取消 / 返回 | [Originating screen](../../README.md#shared-navigation-and-overlays). Return to the resource catalog or detail that opened the picker. |

## Layout and accepted constraints

Show the selected filename below the release name. For keyboard entry, focus Back after validation and restore focus to the originating import action on return.

Show the measured selected file size and the estimated final installation separately. The example shows a 28.0 MB exchange archive with a 16 to 20 MB estimate for its compiled installation. Temporary conversion space is accounted for separately.
Keep the 44 logical pixel source-deletion target usable and show the switch off initially. Apply cleanup only after publishing the verified installation and rechecking the chosen file. On Linux, macOS, Windows, iOS and iPadOS, move an eligible file to the system Trash or Recycle Bin. For Android documents with authorized permanent deletion, label the same switch `导入后永久删除原文件`. If the host cannot remove the file, retain it and leave local import available.
Compile the language records to a compact local database isolated from learner data. Other resources use their runtime-native format.
Show the executable runner notice when the selected language model archive contains a runner. Mobile GGUF archives show the language model name and measured archive size.

[Import storage contract](../../../architecture/storage-and-backup.md#31-published-pack-and-local-installation-formats) · [Resource import design](../../../product/vision-and-prd.md#332-importing-local-resource-files)
