# 当前句子（宽屏）

在常规精读中打开当前激活目标对应的句子面板。

[SVG](../../widescreen/01f_study_sentence_wide.svg) · [其他布局说明](../mobile/01f_study_sentence.md) · [画廊预览](../../preview.html#study-sentence)

## 进入与返回

- 从 [常规精读](01_typing_practice_wide.md) 通过 `句子 / 当前句子` 进入。
- 从 [语法准备中](01d_typing_grammar_pending_wide.md) 通过 `句子` 进入。
- 从 [当前单词](01g_study_word_wide.md) 通过 `句子` 进入。

当下方操作需要返回调用方时，应返回来源界面，并保留其当前选中状态与滚动位置。

| 控件或事件 | 目标页面与行为 |
| --- | --- |
| 定位原句 | [课文原句](05e_passage_occurrence_wide.md) |
| 语法 | [常规精读](01_typing_practice_wide.md) |
| 单词 | [当前单词](01g_study_word_wide.md) |
| 查看摘要 | [课文概览](06_article_overview_wide.md) |
| 专注模式 | [专注模式](01b_typing_practice_focus_wide.md) |
| 返回 | [我的练习](01e_practice_library_wide.md) |
| 朗读当前句 | 留在本页。朗读当前选中的句子。 |
| 参考语言 | [选择参考语言](04f_reference_picker_wide.md)。为当前句子选择有效参考语言。 |
| 重试译文 | 留在本页。重新准备当前句子及所选参考语言的失败译文。 |

## 布局与已确认约束

当文本来源提供说话人名称时，在当前句子上方、现有朗读控件旁显示说话人名称。

将可选的实时输入速度、准确率与拒绝输入次数置于进度条右侧、专注模式按钮下方。复用共享的打字统计开关及已保存的 CPM 或 WPM 单位选择；开关关闭时隐藏该组统计，同时保持会话计时、阅读时间估算与完成回顾可用。[打字统计设置](04s_typing_statistics_wide.md)

在右侧检查栏中显示句子面板，同时保持左侧正文原地不动。

保持打字输入可用，并根据当前原文锚点同步更新句子面板。将所有可见振假名与罗马音对齐至已锁定的单词，采用与正文一致的显示设置与换行规则。将光标与输入提示保留在正文中，并在带标注的原文下方显示所选参考语言译文。

切换译文显示开关或参考语言选择器后，保持键盘焦点留在该控件上，同时保留部分输入状态。

在现有译文区域显示失败的译文及重试操作。保持键盘焦点先留在准备中状态，结果返回后再移至就绪译文或重试操作。切换参考语言或当前激活句子时，新的请求优先并取代先前的返回结果。

[练习与响应式布局](../../../product/vision-and-prd.md#3-views-and-responsive-layout-specifications) · [每日学习与选段预览](../../../subsystems/segmented-study-and-pace.md#2-daily-amount-and-portion-boundaries)
