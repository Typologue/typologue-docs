# 专注查词（竖屏）

在保持专注模式的同时，通过临时浮层面板查看当前单词的释义。

[SVG](../../mobile/01c_focus_word_lookup.svg) · [横屏布局说明](../widescreen/01c_focus_word_lookup_wide.md) · [预览画廊](../../preview.html#focus-lookup)

## 进入与返回

- 从 [专注模式](01b_typing_practice_focus.md) 通过`查词 / 点击当前单词`进入。

当下列操作路由至调用方时，使用来源视图作为返回或取消目标，并保留其选中状态与滚动位置。

| 控件或事件 | 目标与行为 |
| --- | --- |
| 关闭查词 / Esc | [专注模式](01b_typing_practice_focus.md) |
| 退出专注模式 | [常规精读](01_typing_practice.md) |
| 朗读当前单词 | 当前界面。本地朗读当前单词。 |

## 布局与已采纳约束

使用`关闭查词`作为关闭控件的无障碍名称。

在正文下方放置紧凑的查词面板，并配备便于触控的关闭图标。

保持相同的光标位置、假名注音对齐与输入状态，并将朗读按钮置于词条旁。按 `Esc` 键会先关闭可见的朗读提示气泡并保持焦点在朗读按钮上；再次按 `Esc` 关闭查词面板；在查词面板已关闭的专注模式下按 `Esc` 则退出专注模式。通过键盘激活查词时聚焦至关闭控件，通过键盘关闭时将焦点恢复至打开该面板的单词或查词控件；释义内容更新期间保持焦点稳定。

[精读练习与响应式布局](../../../product/vision-and-prd.md#3-views-and-responsive-layout-specifications) · [每日学习量与分段边界](../../../subsystems/segmented-study-and-pace.md#2-daily-amount-and-portion-boundaries)

朗读按钮反映所选单词的语音可用状态。当语言包内没有该词的录音片段时，Linux 草案可使用系统已安装的语音并按当前绑定的读音进行朗读。
