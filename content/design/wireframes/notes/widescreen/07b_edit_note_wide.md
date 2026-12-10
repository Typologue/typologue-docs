# Edit Note (Widescreen)

Create or edit a personal note anchored to a known element or occurrence.

[SVG](../../widescreen/07b_edit_note_wide.svg) · [Other layout notes](../mobile/07b_edit_note.md) · [Gallery](../../preview.html#note)

## Entry and return

- From [单词详情](05d_word_detail_wide.md) via `编辑笔记`.
- From [收藏与跨篇复习](07_saved_items_wide.md) via `编辑笔记`.

Use the originating view for Back or Cancel when an action below routes to the caller. Preserve its selection and scroll position.

| Control or event | Destination and behavior |
| --- | --- |
| 打开原句 | [课文原句](05e_passage_occurrence_wide.md) |
| 保存笔记 / 取消 / 返回 | [Originating screen](../../README.md). Return to the originating card or Favorites. |
| 朗读 / 取消收藏 | Same screen. Apply the action to the current saved element and keep the active note draft. |

## Layout and Interaction

Keep the occurrence next to the note editor. Align the actions at the lower right of the editor.

Save the note and its durable snapshot together. Keep notes after cache cleanup and preserve draft text and the attachment choice while opening an original sentence. Show the source link when its saved anchor resolves. Existing notes retain their attachment when the original becomes unavailable.

Keyboard entry focuses Back. Cancel, Back and Save restore the calling card, its scroll position and the opening action when it is still present. Deleting the final note for an item removed from Notes selects a remaining item or focuses the empty Notes tab.

[Review and personal records](../../../study-and-interface.md)
