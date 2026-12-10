# 专注查词（宽屏）

在保持专注模式的同时，通过临时卡片查看当前激活单词的释义。

[SVG](../../widescreen/01c_focus_word_lookup_wide.svg) · [其他布局说明](../mobile/01c_focus_word_lookup.md) · [画廊预览](../../preview.html#focus-lookup)

## 进入与返回

- 从 [专注模式](01b_typing_practice_focus_wide.md) 通过 `查词 / 点击当前单词` 进入。

当下方操作需要返回调用方时，应返回来源界面，并保留其当前选中状态与滚动位置。

| 控件或事件 | 目标页面与行为 |
| --- | --- |
| 关闭查词 / Esc | [专注模式](01b_typing_practice_focus_wide.md) |
| 退出专注模式 | [常规精读](01_typing_practice_wide.md) |
| 朗读当前单词 | 留在本页。在本地朗读该单词。 |

## 布局与已确认约束

关闭控件的无障碍名称使用 `关闭查词`。

将查词卡片保留在单页阅读视图内，不恢复侧边分析栏。

保持原有的输入光标、振假名对齐与部分输入状态不变。朗读按钮紧邻词头显示。按 Esc 先关闭可见的朗读提示气泡并将焦点保留在朗读按钮上；再次按 Esc 关闭查词卡片；查词关闭后在专注模式中按 Esc 则退出专注模式。通过键盘激活查词时，焦点移至关闭控件；通过键盘关闭时，焦点恢复至打开该卡片的单词或查词控件。释义更新期间保持焦点稳定。

[练习与响应式布局](../../../product/vision-and-prd.md#3-views-and-responsive-layout-specifications) · [每日学习与选段预览](../../../subsystems/segmented-study-and-pace.md#2-daily-amount-and-portion-boundaries)

朗读图标反映所选单词的音频可用状态。当语言包内缺少该单词的录音片段时，Linux 草案可使用已安装的系统语音并结合当前锁定的读音进行朗读。
