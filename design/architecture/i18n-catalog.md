# App Interface Messages

The two UTF-8 JSON catalogs use the same flat, dotted keys. They cover fixed app copy across the portrait and widescreen wireframes, including titles, buttons, status messages, and accessible names. Use these catalogs as the baseline for the app's Chinese and English UI.

- Simplified Chinese (`app/shared/i18n/zh-CN.json`) · English (`app/shared/i18n/en.json`)
- [Source wireframe gallery](../wireframes/preview.html) · [Public terminology](../product/vision-and-prd.md#301-user-facing-content-names)

## Keys and Values

Reuse a key when the meaning and role match across screens and layouts. Keep distinct keys for different roles when the Chinese labels happen to match. For example, `nav.favorites` means the Favorites destination, while `favorites.save` is the Favorite action. Use stable keys instead of translated text as identifiers.

Values use ICU MessageFormat named arguments. Pass numbers as numbers to `number` and `plural` arguments, such as `count`, `current`, `total`, and `minutes`. Pass locale-formatted sizes and percentages as strings to `size` and `percent`. Titles, author names, filenames, language labels, shortcut labels and their parameters come from the corresponding records or locale formatter. Build localized language lists using the selected interface locale.

| Key | Chinese | English |
| --- | --- | --- |
| `practice.word_tab` | 单词 | Words |
| `practice.metrics.accuracy` | 正确率 {percent} | Accuracy {percent} |
| `resource_import.source_size` | 资料包文件大小 | Pack file size |
| `resource_import.estimated_size_range` | 约 {min, number} 至 {max, number} {unit} | About {min, number} to {max, number} {unit} |

## Extraction Scope

The audit covered SVG text and accessibility labels. The catalogs capture fixed UI language and the localizable portions of composite text. Format sample scores, times, counts and sizes from runtime data. Keep article titles and prose, translations, dictionary entries, feed names, URLs, filenames and personal notes with their content records. The gallery controls and its Markdown companion links belong to the design tooling.

When a wireframe changes app copy, update both locale files together. Check key parity, argument parity, and public terminology. Use the screen's Markdown companion to verify which key applies when a visible label is shared by several controls.
