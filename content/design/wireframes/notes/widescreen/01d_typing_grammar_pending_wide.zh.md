# 语法准备中（宽屏）

在等待同一句子的更多语法点分析结果返回时，先行展示已就绪的有效语法卡片。

[SVG](../../widescreen/01d_typing_grammar_pending_wide.svg) · [其他布局说明](../mobile/01d_typing_grammar_pending.md) · [画廊预览](../../preview.html#grammar-pending)

## 进入与返回

- 从 [常规精读](01_typing_practice_wide.md) 通过 `语法` 进入。

当下方操作需要返回调用方时，应返回来源界面，并保留其当前选中状态与滚动位置。

| 控件或事件 | 目标页面与行为 |
| --- | --- |
| 准备完成 | [常规精读](01_typing_practice_wide.md) |
| 返回 | [我的练习](01e_practice_library_wide.md) |
| 专注模式 | [专注模式](01b_typing_practice_focus_wide.md) |
| 查看摘要 | [课文概览](06_article_overview_wide.md) |
| 句子 | [当前句子](01f_study_sentence_wide.md) |
| 单词 | [当前单词](01g_study_word_wide.md) |
| 定位原句 | [课文原句](05e_passage_occurrence_wide.md) |

## 布局与已确认约束

将可选的实时输入速度、准确率与拒绝输入次数置于进度条右侧、专注模式按钮下方。复用共享的打字统计开关及已保存的 CPM 或 WPM 单位选择；速度或准确率不可用时显示短横线，可见错误计数从零开始；开关关闭时隐藏该组统计，同时保持会话计时、阅读时间估算与完成回顾可用。[打字统计设置](04s_typing_statistics_wide.md)

在右侧语法面板中补充分析结果，且不移动正在输入的光标位置。

保持正文区域、当前激活按键与已就绪卡片立即可用。采用与常规精读一致的注音对齐、n/e/ko 样式及 nn 按键规则，并在语法区域保留“准备中”提示标签。

当当前句子与参考语言的语法分析结果到达时，刷新可见讲解内容，同时保留阅读栏与当前部分输入状态。

在精读、回顾与课文原句视图中，对同一经校验的表达别名使用相同的语法结构标识与精确原文跨度。

[练习与响应式布局](../../../product/vision-and-prd.md#3-views-and-responsive-layout-specifications) · [每日学习与选段预览](../../../subsystems/segmented-study-and-pace.md#2-daily-amount-and-portion-boundaries)
