# 导入资源预览（竖屏）

在开始导入前确认所选资源并核对存储空间占用。

[SVG](../../mobile/03i_resource_import_review.svg) · [另一布局说明](../widescreen/03i_resource_import_review_wide.md) · [图库](../../preview.html#resource-import-review)

## 进入与返回

- 在资源清单校验通过后，从[选择资源文件](03h_resource_file_picker.md)进入。

| 控件或事件 | 目标页面与行为 |
| --- | --- |
| 导入 | [正在导入](03f_resource_transfer.md) |
| 取消 / 返回 | [来源页面](../../README.md#shared-navigation-and-overlays)。返回打开选择器的资源目录或资源详情页。 |

## 布局与已确认约束

在发布名称下方显示所选文件名。对于键盘操作，校验通过后默认将焦点置于“返回”，返回时将焦点恢复至原导入触发按钮。

分别显示实测已选文件大小与预估最终安装占用大小。示例中展示了一个 28.0 MB 的交换归档包，其编译安装后的预估占用为 16 至 20 MB；临时转换所需空间另行单独计算。

保持 44 逻辑像素的“删除原文件”开关触控热区可用，且开关默认处于关闭状态。仅在已校验的新安装版本发布完成并重新核查所选文件后，才执行原文件清理。在 Linux、macOS、Windows、iOS 和 iPadOS 上，将符合条件的文件移入系统废纸篓或回收站；对于已授权永久删除的 Android 文档，同一开关标注为 `导入后永久删除原文件`。若宿主系统无法移除该文件，则保留原文件并维持本地导入功能可用。

将语言数据记录编译为与学习者数据隔离的紧凑本地数据库；其他类型资源则采用各自运行时的原生格式。

当所选语言模型归档中包含可执行运行器时，显示可执行运行器提示；移动端的 GGUF 归档则显示语言模型名称及实测归档大小。

[导入存储契约](../../../architecture/storage-and-backup.md#31-published-pack-and-local-installation-formats) · [本地资源导入设计](../../../product/vision-and-prd.md#332-importing-local-resource-files)
