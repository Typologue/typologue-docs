# Bilingual Portion Preview (Widescreen)

Inspect the same selection using source text and one translation.

[SVG](../../widescreen/09b_portion_preview_bilingual_wide.svg) · [Other layout notes](../mobile/09b_portion_preview_bilingual.md) · [Gallery](../../preview.html#portion-preview-bilingual)

## Entry and return

- From [长文选段](09_portion_preview_wide.md) via `双语`.
- From [选择译文语言](09c_preview_language_wide.md) via `选择中文 / 英语, 取消 / Esc`.

Use the originating view for Back or Cancel when an action below routes to the caller. Preserve its selection and scroll position.

| Control or event | Destination and behavior |
| --- | --- |
| 单语 | [长文选段](09_portion_preview_wide.md) |
| 选择译文语言 | [选择译文语言](09c_preview_language_wide.md) |
| 查看翻译资源 | [资源](03_resource_manager_wide.md). Offer this when a sentence in the current window has an unavailable translation. Back or a resource activation reload restores this draft and source position and retries missing translations. |
| 开始学习 | [常规精读](01_typing_practice_wide.md) |
| 恢复建议 | Same screen. Restore the recommended range. |
| 返回 | [Originating screen](../../README.md#shared-navigation-and-overlays). Return to the originating overview or completed portion. |

## Layout and accepted constraints

Align source and selected translation in two columns.

Center the back arrow vertically against the visible glyphs of `选择学习片段`. Center its 48 by 48 logical pixel target on the same axis. Verify the rendered header in both language modes so the arrow and title stay aligned when the learner switches views.

Align by source sentence ID. Offer only the active reference pair and display one translation per source sentence. Preserve the selection and anchor across language changes and overlapping scroll windows. Request only visible uncached translations locally.

Show the fully typed and traversed totals in the footer when they differ. Place any skipped, automatic, or undetermined status beneath its original source sentence.

When the work is fully traversed, open with an empty draft at the first remaining skipped sentence. The row's select action creates an editable one-sentence draft and retains the reading position. Confirming an already completed range opens a fresh run of that range.

Bind each arriving result to its source row and selected reference language. Switching to another viewport or reference language ends the previous view's wait.

When saved progress changes before confirmation, use the [single-language preview's confirmation behavior](09_portion_preview_wide.md) and keep the active translation and source window.

[Practice and responsive layouts](../../../product/vision-and-prd.md#3-views-and-responsive-layout-specifications) · [Daily study and portion preview](../../../subsystems/segmented-study-and-pace.md#2-daily-amount-and-portion-boundaries)
