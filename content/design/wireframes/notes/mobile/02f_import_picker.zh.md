# 选择课文文件（竖屏）

展示本地课文导入时移交至系统文件选择器的状态。

[SVG](../../mobile/02f_import_picker.svg) · [另一布局说明](../widescreen/02f_import_picker_wide.md) · [图库](../../preview.html#import-picker)

## 进入与返回

- 从[导入课文（文件）](02c_import_file.md)通过 `选择文件` 进入。

当下方操作需要返回调用方时，返回来源页面，并保留其当前选中项与滚动位置。

| 控件或事件 | 目标页面与行为 |
| --- | --- |
| 选择课文文件 / 取消 | [导入课文（文件）](02c_import_file.md) |

## 布局与已确认约束

使用触控式系统文件选择器。

该线框图用于标明所需的系统移交状态。实际实现应调用宿主系统的原生文件选择器，并仅允许支持导入的课文文件类型。取消操作会保留当前选中项、滚动位置以及已选择的章节，并将键盘焦点返回至“选择文件”。

[发现与导入](../../../product/vision-and-prd.md#32-discover--import-articles-view-02_discover_articlessvg--02_discover_articles_widesvg) · [课文操作](../../../architecture/engine-protocol.md#2-article-lookup-and-resource-operations)
