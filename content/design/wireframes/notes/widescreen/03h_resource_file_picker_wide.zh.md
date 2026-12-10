# 选择资源文件（宽屏）

通过系统文件选择器选择手动获取的资源文件。

[SVG](../../widescreen/03h_resource_file_picker_wide.svg) · [其他布局说明](../mobile/03h_resource_file_picker.md) · [图库](../../preview.html#resource-file-picker)

## 进入与返回

- 从 [离线资源](03_resource_manager_wide.md) 通过 `导入资源` 或 `导入` 打开。
- 从 [语言资料包](03b_language_pack_wide.md)、[语言模型](03c_language_model_wide.md)、[翻译模型](03d_translation_model_wide.md) 或 [朗读语音包](03e_voice_pack_wide.md) 通过 `导入更新` 进入。

| 控件或事件 | 目标与行为 |
| --- | --- |
| 选择文件 | [导入资源预览](03i_resource_import_review_wide.md) |
| 取消 | [来源界面](../../README.md#shared-navigation-and-overlays) |

## 布局与已确认约束

此线框图展示了向宿主选择器移交控制权及从 Downloads 文件夹中选中文件的示意状态。实际应使用宿主系统的原生选择器。学习者需自行获取资源文件，例如从公开的 GitHub 发行版下载。

打开文件后会生成导入预览。若为更新操作，需携带预期的资源包标识。取消时保留资源列表、选中状态与滚动位置；通过键盘进入时，将焦点返回至打开选择器的操作按钮。

若校验失败，从导入界面点击“选择资源文件”会以相同的更新约束重新打开此选择器。取消则返回至原资源界面。

[导入存储契约](../../../architecture/storage-and-backup.md#31-published-pack-and-local-installation-formats) · [资源导入设计](../../../product/vision-and-prd.md#332-importing-local-resource-files)
