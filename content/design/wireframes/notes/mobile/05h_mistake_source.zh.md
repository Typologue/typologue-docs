# 错词原句（竖屏）

查看当前练习中错词对应的精确原文出现位置。

[SVG](../../mobile/05h_mistake_source.svg) · [另一布局说明](../widescreen/05h_mistake_source_wide.md) · [图库](../../preview.html#mistake-source)

## 进入与返回

- 来自[错词练习](05g_mistake_words.md)，通过`出现课文`行进入。全语言范围与单篇课文范围的错词练习共用此弹窗。

| 控件或事件 | 去向与行为 |
| --- | --- |
| 返回 / Esc | 关闭弹窗，将焦点恢复至来源行，并保留当前作答、输入提示、反馈与练习进度。 |

## 布局与已采纳约束

将来源标题置于弹窗页眉、返回按钮置于页脚。键盘进入时聚焦返回按钮，并在来源加载完成时保持焦点。高亮显示锚定句子，并按原文顺序展示同一修订版本中的邻近句子，包括已选定学习片段之外的可用邻近句。滚动来源正文使高亮句进入可视范围。当无法解析该出现位置时，在保留的摘录旁显示`原句不可用。`。

示例中的高亮句为`吾輩は猫である。`，下一行为同一开篇段落中的`名前はまだ無い。`。

[错词练习协议](../../../architecture/engine-protocol.md#22-draft-mistake-drill-binding) · 已发布示例来源（`resources/language-packs/definitions/ja/corpus/README.md`）
