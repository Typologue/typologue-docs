# 导入课文（网址）（竖屏）

在提取正文前核对文章网址与学习语言。

[SVG](../../mobile/02d_import_url.svg) · [横屏布局说明](../widescreen/02d_import_url_wide.md) · [预览画廊](../../preview.html#import-url)

## 进入与返回

- 从 [发现与导入](02_discover_articles.md) 通过`输入文章网址`进入。
- 从 [导入课文（粘贴）](02b_import_text.md) 通过`文章网址`进入。
- 从 [导入课文（文件）](02c_import_file.md) 通过`文章网址`进入。

当下列操作路由至调用方时，使用来源视图作为返回或取消目标，并保留其选中状态与滚动位置。

| 控件或事件 | 目标与行为 |
| --- | --- |
| 粘贴文本 | [导入课文（粘贴）](02b_import_text.md) |
| 本地文件 | [导入课文（文件）](02c_import_file.md) |
| 学习语言 | [选择学习语言](04e_learning_language.md) |
| 获取课文 | [摘要准备中](06b_article_overview_pending.md) |
| 取消 / 返回 | [发现与导入](02_discover_articles.md) |

## 布局与已采纳约束

将网址输入框置于语言选择与提交控件上方。

通过既定的抓取路径接受受支持的公开文章网址。提取失败时保留表单内容，并将验证通过的原文片段作为学习来源。

当发布方拒绝请求或要求读者在其网站上确认使用条款时，显示访问提示与原站链接；传输故障则显示常规重试提示。

提取失败后将焦点移至“获取课文”以便重试。点击返回或取消时，若源自手动提交的网址则恢复发现页的搜索框，若源自资讯流条目则恢复该文章原本的操作入口。

[发现与导入](../../../product/vision-and-prd.md#32-discover--import-articles-view-02_discover_articlessvg--02_discover_articles_widesvg) · [文章检索与资源操作](../../../architecture/engine-protocol.md#2-article-lookup-and-resource-operations)
