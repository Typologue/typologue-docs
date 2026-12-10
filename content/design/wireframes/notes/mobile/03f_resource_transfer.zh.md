# 正在导入（竖屏）

跟踪所选资源的校验与本地安装进度。

[SVG](../../mobile/03f_resource_transfer.svg) · [另一布局说明](../widescreen/03f_resource_transfer_wide.md) · [图库](../../preview.html#resource-transfer)

## 进入与返回

- 从[导入资源预览](03i_resource_import_review.md)通过 `导入` 进入。

| 控件或事件 | 目标页面与行为 |
| --- | --- |
| 导入完成 | [导入结果](03j_resource_import_result.md) |
| 取消导入 / 返回 | [来源页面](../../README.md#shared-navigation-and-overlays) |
| 导入失败 | [导入资源预览](03i_resource_import_review.md)。显示错误信息并保留原文件。 |

## 布局与已确认约束

始终将所选文件名与导入进度同时保持可见。在暂存阶段根据实测归档读取字节数计算进度百分比；在校验与发布阶段显示不确定进度指示器。

当单次进度查询失败时，保持显示最近一次已上报的阶段状态；在安装仍处于活动状态期间持续读取进度，并应用下一次上报的阶段及可取消状态。

在暂存与校验阶段启用“取消”和“返回”操作，进入发布阶段后禁用两者。取消导入时丢弃私有暂存数据，并保留现有的活动安装版本与源文件。仅在已校验的新安装版本发布完成后执行经用户授权的原文件清理；涉及永久删除时标注为 `正在删除原文件`。

[导入存储契约](../../../architecture/storage-and-backup.md#31-published-pack-and-local-installation-formats) · [本地资源导入设计](../../../product/vision-and-prd.md#332-importing-local-resource-files)
