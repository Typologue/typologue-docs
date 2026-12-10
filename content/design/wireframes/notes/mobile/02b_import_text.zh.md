# 导入课文（粘贴）（竖屏）

根据粘贴的原文文本和明确选定的学习语言创建预览。

[SVG](../../mobile/02b_import_text.svg) · [横屏布局说明](../widescreen/02b_import_text_wide.md) · [预览画廊](../../preview.html#import-text)

## 进入与返回

- 从 [发现与导入](02_discover_articles.md) 通过`导入文本`进入。
- 从 [导入课文（文件）](02c_import_file.md) 通过`粘贴文本`进入。
- 从 [导入课文（网址）](02d_import_url.md) 通过`粘贴文本`进入。

当下列操作路由至调用方时，使用来源视图作为返回或取消目标，并保留其选中状态与滚动位置。

| 控件或事件 | 目标与行为 |
| --- | --- |
| 本地文件 | [导入课文（文件）](02c_import_file.md) |
| 文章网址 | [导入课文（网址）](02d_import_url.md) |
| 学习语言 | [选择学习语言](04e_learning_language.md) |
| 导入课文 | [摘要准备中](06b_article_overview_pending.md) |
| 取消 / 返回 | [发现与导入](02_discover_articles.md) |

## 布局与已采纳约束

采用多行文本输入框，为软键盘和独立的操作按钮行预留空间。

将已输入的文本保存在本地，并在当前位置就地显示错误提示。切换学习语言选择器时保留已输入内容。本示例采用仓库内置的原始节选文本。

使用等宽模式选择器以及取消和导入操作行。键盘进入时聚焦至返回按钮。返回发现页时恢复原导入入口、搜索词、来源筛选及滚动位置。

[发现与导入](../../../product/vision-and-prd.md#32-discover--import-articles-view-02_discover_articlessvg--02_discover_articles_widesvg) · [文章检索与资源操作](../../../architecture/engine-protocol.md#2-article-lookup-and-resource-operations)
