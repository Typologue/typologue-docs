# 导入结果（宽屏）

显示实际安装大小以及原始文件的最终状态。

[SVG](../../widescreen/03j_resource_import_result_wide.svg) · [其他布局说明](../mobile/03j_resource_import_result.md) · [总览图库](../../preview.html#resource-import-result)

## 进入与返回

- 来自[正在导入](03f_resource_transfer_wide.md)，在安装提交完成后进入。

| 控件或事件 | 目标页面与行为 |
| --- | --- |
| 完成 / 返回 | [来源页面](../../README.md#shared-navigation-and-overlays)。携带刷新后的已安装大小返回资源目录或详情页。 |

## 布局与已确认约束

在原始文件标签旁显示其最终状态。“完成”和“返回”会恢复来源页面的滚动位置，并将键盘导航焦点还原至发起导入的操作控件。

用实测的已安装字节数替换预估值。18.4 MB 的示例展示了学习者在确认前勾选了删除源文件，且宿主系统将原始文件移至系统废纸篓或回收站后的结果。在 Android 上，确认永久删除后显示 `已删除`。如果未开启删除或删除未能完成，则对原始文件显示 `已保留`。若删除被拒绝，应在结果中说明原因，并保持已安装版本可用。根据提交后的大小刷新存储清单。

[导入存储契约](../../../architecture/storage-and-backup.md#31-published-pack-and-local-installation-formats) · [资源导入产品设计](../../../product/vision-and-prd.md#332-importing-local-resource-files)
