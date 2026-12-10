# 导入结果（竖屏）

显示实际安装大小以及原始文件的最终状态。

[SVG](../../mobile/03j_resource_import_result.svg) · [其他布局说明](../widescreen/03j_resource_import_result_wide.md) · [图库预览](../../preview.html#resource-import-result)

## 进入与返回

- 提交安装后，从[正在导入](03f_resource_transfer.md)进入。

| 控件或事件 | 目标与行为 |
| --- | --- |
| 完成 / 返回 | [来源页面](../../README.md#shared-navigation-and-overlays)。返回资源目录或详情页，并显示刷新后的已安装大小。 |

## 布局与已采纳约束

在原始文件标签旁显示最终状态。“完成”和“返回”会恢复调用方的滚动位置，并将键盘导航焦点还原至发起导入的控件。

将估算值替换为实测已安装字节数。18.4 MB 示例展示了学习者在确认前选择删除源文件、且宿主将其移动至系统废纸篓或回收站时的结果。在 Android 上，确认永久删除后显示`已删除`。
若未开启删除或未能完成删除，则对原始文件显示`已保留`。在结果中说明被拒绝的删除操作，并保持已安装版本可用。根据已提交的大小刷新存储清单。

[导入存储契约](../../../architecture/storage-and-backup.md#31-published-pack-and-local-installation-formats) · [资源导入设计](../../../product/vision-and-prd.md#332-importing-local-resource-files)
