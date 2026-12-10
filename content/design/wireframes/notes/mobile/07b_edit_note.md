# Edit Note (Portrait)

Create or edit a personal note anchored to a known element or occurrence.

[SVG](../../mobile/07b_edit_note.svg) · [Other layout notes](../widescreen/07b_edit_note_wide.md) · [Gallery](../../preview.html#note)

## Entry and return

- From [单词详情](05d_word_detail.md) via `编辑笔记`.
- From [收藏与跨篇复习](07_saved_items.md) via `编辑笔记`.

Use the originating view for Back or Cancel when an action below routes to the caller. Preserve its selection and scroll position.

| Control or event | Destination and behavior |
| --- | --- |
| 打开原句 | [课文原句](05e_passage_occurrence.md) |
| 保存笔记 / 取消 / 返回 | [Originating screen](../../README.md#shared-navigation-and-overlays). Return to the originating card or Favorites. |
| 朗读 / 取消收藏 | Same screen. Apply the action to the current saved element and keep the active note draft. |

## Layout and accepted constraints

Stack the word, example and editable note above an equal-width Cancel and Save Note row. Keep both actions fully reachable above the bottom navigation by scrolling on a short viewport. When editing an existing note, place Delete Note on its own row above those actions.

Save the note and its durable snapshot together. Keep notes after cache cleanup and preserve draft text and the attachment choice while opening an original sentence. Show the source link when its saved anchor resolves. Existing notes retain their attachment when the original becomes unavailable.

Keyboard entry focuses Back. Cancel, Back and Save restore the calling card, its scroll position and the opening action when it is still present. Deleting the final note for an item removed from Notes selects a remaining item or focuses the empty Notes tab.

[Review and personal records](../../../product/vision-and-prd.md#35-passage-completion-and-article-review-05_completion_summarysvg--05_completion_summary_widesvg) · [Knowledge review and notes](../../../subsystems/knowledge-graph-and-notes.md)
