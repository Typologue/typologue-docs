# 选择资源文件（竖屏）

通过系统文件选择器挑选手动获取的资源文件。

[SVG](../../mobile/03h_resource_file_picker.svg) · [另一布局说明](../widescreen/03h_resource_file_picker_wide.md) · [图库](../../preview.html#resource-file-picker)

## 进入与返回

- 从[离线资源](03_resource_manager.md)通过 `导入资源` 或 `导入` 进入。
- 从[语言资料包](03b_language_pack.md)、[语言模型](03c_language_model.md)、[翻译模型](03d_translation_model.md)或[朗读语音包](03e_voice_pack.md)通过 `导入更新` 进入。

| 控件或事件 | 目标页面与行为 |
| --- | --- |
| 选择文件 | [导入资源预览](03i_resource_import_review.md) |
| 取消 | [来源页面](../../README.md#shared-navigation-and-overlays) |

## 布局与已确认约束

本线框图用于示意移交至宿主文件选择器的边界及从“下载”文件夹选中文件的状态；实际实现应调用宿主系统的原生选择器。资源文件由学习者自行获取（例如从公开的 GitHub 发布页下载）。

打开文件后将生成导入预览；若为更新操作，需携带预期的资源包标识。取消选择时保留原有的资源列表、选中项与滚动位置；对于键盘操作，将焦点返回至打开该选择器的操作按钮。

若校验失败，点击“选择资源文件”会从导入预览页以相同的更新约束条件重新打开此选择器；取消则返回原资源页面。

[导入存储契约](../../../architecture/storage-and-backup.md#31-published-pack-and-local-installation-formats) · [本地资源导入设计](../../../product/vision-and-prd.md#332-importing-local-resource-files)
