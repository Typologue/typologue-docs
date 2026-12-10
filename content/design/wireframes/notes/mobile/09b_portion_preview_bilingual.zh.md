# 双语选段（竖屏）

使用原文与一种参考译文对照查看同一选段。

[SVG](../../mobile/09b_portion_preview_bilingual.svg) · [另一布局说明](../widescreen/09b_portion_preview_bilingual_wide.md) · [线稿图库](../../preview.html#portion-preview-bilingual)

## 进入与返回

- 从[长文选段](09_portion_preview.md)通过 `双语` 进入。
- 从[选择译文语言](09c_preview_language.md)通过 `选择中文 / 英语, 取消 / Esc` 进入。

当下方操作返回调用方时，按原来源视图执行返回或取消，并保留其当前选中项与滚动位置。

| 控件或事件 | 目标页面与行为 |
| --- | --- |
| 单语 | [长文选段](09_portion_preview.md) |
| 选择译文语言 | [选择译文语言](09c_preview_language.md) |
| 查看翻译资源 | [资源](03_resource_manager.md)。当当前窗口中有句子暂无可用译文时提供此入口；返回或启用资源重载后恢复当前草稿与原文位置，并重试缺失译文。 |
| 开始学习 | [常规精读](01_typing_practice.md) |
| 恢复建议 | 同页恢复推荐范围。 |
| 返回 | [来源页面](../../README.md#shared-navigation-and-overlays)。返回进入时的概览或片段完成页面。 |

## 布局与已采纳约束

将每句译文直接堆叠在对应原句下方。

按原句 ID 对齐。仅提供当前激活的参考语言选项，且每条原句只显示一种译文。在切换语言或跨越重叠滚动窗口时保留选区与锚点。仅在本地按需请求当前可见且尚未缓存的译文。

当完整打字完成量与已遍历总量不一致时，在页脚同时显示两项数据。将跳过、自动推进或未定状态标记置于对应原句下方。

当整部作品已全部遍历时，以空选段草稿打开并定位到首个仍标记为跳过的句子。该行的选择操作可创建可编辑的单句草稿并保留阅读位置。确认已完成的范围时，将为该范围开启一轮新的练习。

将每条到达的译文结果绑定到对应的原句行与所选参考语言。切换至其他视口或参考语言时，中止上一视图的等待请求。

若确认前已保存进度发生变化，沿用[单语选段预览的确认行为](09_portion_preview.md)，并保留当前激活的译文与原文窗口。

[练习与响应式布局](../../../product/vision-and-prd.md#3-views-and-responsive-layout-specifications) · [每日学习量与选段边界](../../../subsystems/segmented-study-and-pace.md#2-daily-amount-and-portion-boundaries)
