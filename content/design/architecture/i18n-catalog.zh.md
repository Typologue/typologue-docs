# 应用界面文案

这两份 UTF-8 JSON 文案目录采用相同的扁平点分键名，涵盖竖屏与宽屏线框图中的固定应用文案，包括标题、按钮、状态提示及无障碍名称。请将这两份目录作为应用中英文界面的基线。

- 简体中文（`app/shared/i18n/zh-CN.json`） · 英文（`app/shared/i18n/en.json`）
- [源线框图画廊](../wireframes/preview.html) · [公开术语规范](../product/vision-and-prd.md#301-user-facing-content-names)

## 键名与文案值

当不同界面与布局中的语义和用途一致时，应复用同一个键名；当中文显示文本碰巧相同但用途不同时，应保留各自独立的键名。例如，`nav.favorites` 表示“收藏”导航目标，而 `favorites.save` 表示“收藏”操作。请使用稳定的键名而非翻译文本作为标识符。

文案值采用 ICU MessageFormat 命名参数。对于 `number` 和 `plural` 类型参数（如 `count`、`current`、`total` 与 `minutes`），应直接传入数值；对于 `size` 和 `percent` 参数，则传入按区域设置格式化后的大小与百分比字符串。标题、作者名、文件名、语言标签、快捷键标签及其参数均来自对应的数据记录或区域格式化器。请根据当前选定的界面语言环境构建本地化的语言列表。

| 键名 | 中文 | 英文 |
| --- | --- | --- |
| `practice.word_tab` | 单词 | Words |
| `practice.metrics.accuracy` | 正确率 {percent} | Accuracy {percent} |
| `resource_import.source_size` | 资料包文件大小 | Pack file size |
| `resource_import.estimated_size_range` | 约 {min, number} 至 {max, number} {unit} | About {min, number} to {max, number} {unit} |

## 提取范围

本次梳理覆盖了 SVG 文本与无障碍标签。文案目录收录固定界面文案以及复合文本中可本地化的部分。示例分数、时间、计数与大小应基于运行时数据进行格式化。文章标题与正文、译文、词典词条、订阅源名称、URL、文件名及个人笔记应保留在各自的内容记录中。画廊控件及其 Markdown 配套说明链接属于设计工具范畴。

当线框图修改了应用文案时，请同步更新两份语言目录文件，并核查键名一致性、参数一致性以及公开术语规范。当多个控件共用相同的可见标签时，请结合对应界面的 Markdown 配套说明核实应使用的键名。
