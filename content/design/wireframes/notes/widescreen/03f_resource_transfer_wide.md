# Importing Resource (Widescreen)

Track validation and the local installation of the selected resource.

[SVG](../../widescreen/03f_resource_transfer_wide.svg) · [Other layout notes](../mobile/03f_resource_transfer.md) · [Gallery](../../preview.html#resource-transfer)

## Entry and return

- From [导入资源预览](03i_resource_import_review_wide.md) via `导入`.

| Control or event | Destination and behavior |
| --- | --- |
| 导入完成 | [导入结果](03j_resource_import_result_wide.md) |
| 取消导入 / 返回 | [Originating screen](../../README.md#shared-navigation-and-overlays) |
| 导入失败 | [导入资源预览](03i_resource_import_review_wide.md). Show the error and retain the original file. |

## Layout and accepted constraints

Keep the selected filename and progress visible together. Base the percentage on measured archive reads during staging. Show an indeterminate indicator during verification and publication.

Keep the last reported phase visible when a progress query fails. Continue reading progress while the installation is active and apply the next reported phase and its cancellation state.

Enable cancel and Back through staging and verification. Disable both at publication. Discard the private staging data on cancellation and keep the existing active installation and source file. Perform approved original-file cleanup after publishing the verified installation. Label permanent deletion `正在删除原文件`.

[Import storage contract](../../../architecture/storage-and-backup.md#31-published-pack-and-local-installation-formats) · [Resource import design](../../../product/vision-and-prd.md#332-importing-local-resource-files)
