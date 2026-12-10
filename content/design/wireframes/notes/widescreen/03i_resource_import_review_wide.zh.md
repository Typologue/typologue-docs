# 导入资源预览（宽屏）

在开始导入前确认所选资源并核对存储占用情况。

[SVG](../../widescreen/03i_resource_import_review_wide.svg) · [其他布局说明](../mobile/03i_resource_import_review.md) · [图库](../../preview.html#resource-import-review)

## 进入与返回

- 资源清单校验通过后，从 [选择资源文件](03h_resource_file_picker_wide.md) 进入。

| 控件或事件 | 目标与行为 |
| --- | --- |
| 导入 | [正在导入](03f_resource_transfer_wide.md) |
| 取消 / 返回 | [来源界面](../../README.md#shared-navigation-and-overlays)。返回至打开文件选择器的资源目录或详情页。 |

## 布局与已确认约束

在发行版名称下方显示所选文件名。通过键盘进入时，校验完成后默认聚焦“返回”，返回后将焦点恢复至来源导入操作。

分别显示所选文件的实测大小与预估最终安装体积。示例展示了一个 28.0 MB 的交换归档包，其编译后的安装体积预估为 16 至 20 MB。临时转换空间另行单独计算。

保持 44 逻辑像素的原文件删除开关热区可用，且初始状态为关闭。仅在发布经过校验的安装并重新核查所选文件后，才执行清理。在 Linux、macOS、Windows、iOS 和 iPadOS 上，将符合条件的文件移至系统废纸篓或回收站。对于已获永久删除授权的 Android 文档，将同一开关标注为 `导入后永久删除原文件`。若宿主无法移除该文件，则予以保留并保持本地导入功能可用。

将语言记录编译为与学习者数据隔离的紧凑本地数据库；其他资源则使用各自运行时的原生格式。

当所选语言模型归档包含运行器时，显示可执行运行器提示。模型预览还会显示模型名称与实测归档大小。

[导入存储契约](../../../architecture/storage-and-backup.md#31-published-pack-and-local-installation-formats) · [资源导入设计](../../../product/vision-and-prd.md#332-importing-local-resource-files)
