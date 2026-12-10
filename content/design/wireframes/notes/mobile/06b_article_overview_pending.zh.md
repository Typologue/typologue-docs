# 摘要准备中（竖屏）

在课文概览尚未就绪时打开课文。

[SVG](../../mobile/06b_article_overview_pending.svg) · [另一布局说明](../widescreen/06b_article_overview_pending_wide.md) · [图库](../../preview.html#pending)

## 进入与返回

- 来自[发现与导入](02_discover_articles.md)，通过`打开未生成摘要的课文`进入。
- 来自[导入课文（粘贴）](02b_import_text.md)，通过`导入课文`进入。
- 来自[导入课文（文件）](02c_import_file.md)，通过`导入课文`进入。
- 来自[导入课文（网址）](02d_import_url.md)，通过`获取课文`进入。

当下方操作路由回调用方时，使用来源界面执行返回或取消，并保留其选中状态与滚动位置。

| 控件或事件 | 去向与行为 |
| --- | --- |
| 摘要已就绪 | [课文概览](06_article_overview.md) |
| 开始练习 | [常规精读](01_typing_practice.md) |
| 开始练习（长文新片段） | [长文选段](09_portion_preview.md) |
| 返回 | [来源界面](../../README.md#shared-navigation-and-overlays)。返回来源列表或会话。 |

## 布局与已采纳约束

当存在语言资料包自带摘要时，在本地生成期间于其来源标签下先行展示；待本地生成的摘要就绪后予以替换，并逐一追加完成的译文。全程保持`开始练习`按钮可用。

在课文下方预留紧凑的准备中提示区域。

摘要准备期间，仍按学习者的假名与罗马字设置保持已固定的日语读音层可见。示例显示假名标注层。

在原文与摘要滚动时，将通栏的开始练习按钮保持在底部导航栏上方。结果可在原位动态扩展，且最后一行阅读文本可滚动到开始练习按钮上方。将长篇作品的分析限制在已选定片段内。

摘要就绪后，按[课文概览](06_article_overview.md)的参考语言顺序在对应位置显示每条待生成译文，同时保持已就绪的译文可见。

[练习与响应式布局](../../../product/vision-and-prd.md#3-views-and-responsive-layout-specifications) · [每日学习量与片段预览](../../../subsystems/segmented-study-and-pace.md#2-daily-amount-and-portion-boundaries)
