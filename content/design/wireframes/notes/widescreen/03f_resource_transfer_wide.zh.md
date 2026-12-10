# 正在导入（宽屏）

追踪所选资源的校验与本地安装进度。

[SVG](../../widescreen/03f_resource_transfer_wide.svg) · [其他布局说明](../mobile/03f_resource_transfer.md) · [图库](../../preview.html#resource-transfer)

## 进入与返回

- 从 [导入资源预览](03i_resource_import_review_wide.md) 通过 `导入` 进入。

| 控件或事件 | 目标与行为 |
| --- | --- |
| 导入完成 | [导入结果](03j_resource_import_result_wide.md) |
| 取消导入 / 返回 | [来源界面](../../README.md#shared-navigation-and-overlays) |
| 导入失败 | [导入资源预览](03i_resource_import_review_wide.md)。显示错误信息并保留原文件。 |

## 布局与已确认约束

同时保持所选文件名与进度状态可见。暂存阶段依据实际读取的归档字节数计算百分比；校验与发布阶段显示不确定进度指示器。

当进度查询失败时，保持显示最近一次上报的阶段。在安装仍处于活动状态时继续轮询进度，并应用下一次上报的阶段及其可取消状态。

在暂存与校验阶段启用取消和返回按钮，进入发布阶段后禁用这两项操作。取消时丢弃私有暂存数据，并保留现有的激活安装与源文件。在发布已校验的安装后，执行经授权的原文件清理操作；永久删除时标注为 `正在删除原文件`。

[导入存储契约](../../../architecture/storage-and-backup.md#31-published-pack-and-local-installation-formats) · [资源导入设计](../../../product/vision-and-prd.md#332-importing-local-resource-files)
