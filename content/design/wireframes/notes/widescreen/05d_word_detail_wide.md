# Word Detail (Widescreen)

Read a word’s sense, reading and anchored occurrences after opening a word card.

[SVG](../../widescreen/05d_word_detail_wide.svg) · [Other layout notes](../mobile/05d_word_detail.md) · [Gallery](../../preview.html#word-detail)

## Entry and return

- From [当前单词](01g_study_word_wide.md) via `查看单词`.
- From [单词回顾](05b_review_vocabulary_wide.md) via `查看单词`.
- From [收藏与跨篇复习](07_saved_items_wide.md) via `查看单词`.
- From [语言要素](07c_language_elements_wide.md) via `查看这里 / 那里 / 那边`.

Use the originating view for Back or Cancel when an action below routes to the caller. Preserve its selection and scroll position.

| Control or event | Destination and behavior |
| --- | --- |
| 打开原句 | [课文原句](05e_passage_occurrence_wide.md) |
| 生成本句分析 / 重试本句分析 | Same screen. Prepare analysis for the original sentence attached to this Word Detail entry. |
| 查看关联词 | [单词详情](05d_word_detail_wide.md). Open the exact linked dictionary sense with its edition and source locator. Back restores the prior word and the position of the link. |
| 英文释义 | [单词详情](05d_word_detail_wide.md). Open the selected WordNet definition with its own sense citation. Back restores the selected definition row. |
| 编辑笔记 | [编辑笔记](07b_edit_note_wide.md) |
| 收藏 | Same screen. Toggle the saved item through the durable snapshot. |
| 返回 | Return to Study, vocabulary review, Favorites or language elements at the saved scroll position. From Study or vocabulary review, keyboard entry focuses Back and keyboard return restores the opening control or the active filter if the word left the list. |

## Layout and accepted constraints

Use `单词` as the page title. Keep the component term in internal implementation and notes.

When opened from this screen with the keyboard, Edit Note and linked Word Detail focus Back. Returning restores the opening action and its reading position.

Use one detail column up to 690 px wide. From Study and review, place the favorite and note actions side by side in an equal-width row that spans the definition panel. Place the familiarity action below that row when available. Each occurrence row shows the pinned article title and original sentence with the occurrence's exact form emphasized.

Place the analysis action within the definition panel when the entry has an eligible original sentence with missing analysis. Keep the original definition available during preparation. Display any validated usage note below the source citation when the original occurrence and viewed sense both match. Offer a retry after failure.

When Study opens its displayed contextual sense, keep the ready usage note visible while reading the same sentence analysis. Favorite and Edit Note use that sense and its original occurrence.

Place the speaker next to the headword. Its tooltip and accessible name identify what it plays. The Word Detail example uses `朗读生れ` for the original occurrence. Reuse the word’s identity for favorites, notes and multiple articles. Use the stored source sentence and distinguish an unavailable occurrence locally.

Show the dictionary headword and reading above the gloss, followed by the original word form when it differs. Label the accepted input by the current or archived practice profile. Keep the original sentence link for that occurrence and group observations of the same source sense. A saved word can retain its first attested form and hint. The sample shows 生れ from the opening of *I Am a Cat*. [Source evidence](../../../../verification/draft-linux/README.md#japanese-dictionary-forms-and-inflections)

The related-word rows reuse the link treatment in [语言要素](07c_language_elements_wide.md). A linked dictionary word can be saved or annotated before it has a source sentence. The note editor offers the word itself as the target and adds original-sentence attachment when an occurrence is available.

Show dictionary classifications with their source and edition. Show available curriculum and exam labels with their mapping source, edition and locator. Keep the evidence available in the saved item.

For an English ECDICT entry with compatible forms, show them between the definition actions and source occurrences. Each form carries its edition and source field position.

For English entries with CMUdict pronunciations, place an American English (ARPAbet) card between the definition actions and related forms. Show one pronunciation and its dictionary line per row. The source edition links to the published dictionary.

When WordNet has senses for the English headword, show English definitions in the same detail column as pronunciation and related words. Each row shows the spelling, part of speech, English gloss, and dictionary citation. The linked detail opens that WordNet sense and its published synonyms, antonyms, and derivations.

[Review and personal records](../../../product/vision-and-prd.md#35-passage-completion-and-article-review-05_completion_summarysvg--05_completion_summary_widesvg) · [Knowledge review and notes](../../../subsystems/knowledge-graph-and-notes.md)
