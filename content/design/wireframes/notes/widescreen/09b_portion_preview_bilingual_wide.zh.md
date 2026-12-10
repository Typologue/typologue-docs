# 双语选段（宽屏）

以原文搭配一种译文对照查看同一选段。

[SVG](../../widescreen/09b_portion_preview_bilingual_wide.svg) · [另一布局说明](../mobile/09b_portion_preview_bilingual.md) · [界面图库](../../preview.html#portion-preview-bilingual)

## 进入与返回

- 从[长文选段](09_portion_preview_wide.md)通过 `双语` 进入。
- 从[选择译文语言](09c_preview_language_wide.md)通过 `选择中文 / 英语、取消 / Esc` 进入。

当下方操作返回调用方时，回到来源页面并保留其选中状态与滚动位置。

| 控件或事件 | 去向与行为 |
| --- | --- |
| 单语 | [长文选段](09_portion_preview_wide.md) |
| 选择译文语言 | [选择译文语言](09c_preview_language_wide.md) |
| 查看翻译资源 | 当当前窗口中的某个句子暂无可用译文时提供该入口，跳转至[资源](03_resource_manager_wide.md)。返回或资源激活重载后恢复当前草稿与原文位置，并重试缺失的译文。 |
| 开始学习 | [常规精读](01_typing_practice_wide.md) |
| 恢复建议 | 同页。恢复系统推荐的学习范围。 |
| 返回 | [来源页面](../../README.md#shared-navigation-and-overlays)。返回来源课文概览或长文片段完成页面。 |

## 布局与已采纳约束

将原文与所选译文分两栏对照对齐。

将返回箭头与 `选择学习片段` 的可见字形垂直居中对齐，并将其 48 × 48 逻辑像素点击区域对齐在同一轴线上。分别验证两种语言模式下的渲染页头，确保学习者在切换视图时箭头与标题始终对齐。

按原句 ID 对齐内容。仅提供当前已激活的参考语言选项，并为每句原文显示一条译文。在切换语言以及跨重叠滚动窗口滚动时保留选区与锚点。仅在本地请求当前可见且尚未缓存的译文。

当完整输入句数与已遍历句数不同时，在页脚同时显示两项总计。将任何已跳过、自动处理或未定状态标示在对应原句下方。

当整部作品已全部遍历时，在首个剩余的已跳过句子处以空草稿打开。该行的选择操作会创建一个可编辑的单句草稿并保留当前阅读位置。确认一个已完成的范围会开启该范围的全新一轮学习。

将每条到达的译文结果绑定到对应的原句行与所选参考语言。切换到其他视口或参考语言时，终止上一个视图的等待任务。

若在确认前已保存进度发生变化，采用与[单语选段预览的确认行为](09_portion_preview_wide.md)一致的处理方式，并保留当前激活的译文与原文窗口。

[练习与响应式布局](../../../product/vision-and-prd.md#3-views-and-responsive-layout-specifications) · [每日学习与选段预览](../../../subsystems/segmented-study-and-pace.md#2-daily-amount-and-portion-boundaries)
