# Resource Import Result (Portrait)

Show the actual installed size and the final state of the original file.

[SVG](../../mobile/03j_resource_import_result.svg) · [Other layout notes](../widescreen/03j_resource_import_result_wide.md) · [Gallery](../../preview.html#resource-import-result)

## Entry and return

- From [正在导入](03f_resource_transfer.md) after a committed install.

| Control or event | Destination and behavior |
| --- | --- |
| 完成 / 返回 | [Originating screen](../../README.md#shared-navigation-and-overlays). Return to the resource catalog or detail with the refreshed installed size. |

## Layout and accepted constraints

Show the final state beside the original-file label. Done and Back restore the caller's scroll position and the originating import action for keyboard navigation.

Replace the estimate with measured installed bytes. The 18.4 MB example shows the result when the learner selected source deletion before confirming and the host moved the original to the system Trash or Recycle Bin. On Android, show `已删除` after confirmed permanent deletion.
If deletion was off or could not complete, show `已保留` for the original. Explain a denied deletion in the result and keep the installed release usable. Refresh the storage inventory from the committed size.

[Import storage contract](../../../architecture/storage-and-backup.md#31-published-pack-and-local-installation-formats) · [Resource import design](../../../product/vision-and-prd.md#332-importing-local-resource-files)
