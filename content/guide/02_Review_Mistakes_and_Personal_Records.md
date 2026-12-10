# 02. Review, Mistake Words, and Personal Records

Finishing typing an article is just the starting point of comprehension. Once you complete a passage, Typologue transitions automatically to "Review article" and connects your mistyped words, favorited entries, personal notes, and recurring cross-article language elements into a local personal knowledge base built for ongoing review.

## 2.1 Post-Practice Review: Intensive Review of Article, Words, and Grammar

After you finish typing the final sentence of a short lesson or a long-work portion, the app opens "Review article" automatically (you can also reopen it anytime via "My Practice -> Studied articles -> Review"). The summary metrics card at the top displays your study time, pace, accuracy, input errors, character count, word count, and sentence count for that session.

### Article Tab

Revisit the full practiced passage along with reading annotations and the language-pack summary, with one-click read-aloud for the entire article. If the lesson belongs to a multi-lesson series (such as sequential VOA English lessons or Japanese café dialogues), a "Next lesson" button appears directly at the top so you can continue seamlessly:

![Article Review · Article tab](../screenshots/web-review-passage-wide.png)

### Words Tab

Lists every word appearing in the lesson in one place. Click any entry to view its full definitions, accepted input variants, and original sentences; words that still feel unfamiliar can be marked as unfamiliar ("Mark unfamiliar") for focused follow-up review:

![Article Review · Words tab](../screenshots/web-review-vocab-wide.png)

### Grammar Tab

Filter the grammar points covered in the lesson by sentence number (All / First sentence / Second sentence…) and curriculum level. Selecting any grammar card highlights the matching span in the "Original sentence" panel on the right, and clicking "View article" jumps straight back to that sentence in its full passage context:

![Article Review · Grammar tab with original sentence highlighting](../screenshots/web-review-grammar-wide.png)

## 2.2 Word Detail Page: Variants, Source Passages, Favorites, and Notes

Whether you click "View word" in the right panel during Standard Study Mode or open an entry from "Review article", Typologue opens the dedicated "Word" detail page:

![Word detail page (pronunciation, accepted variants, Favorites, and note editor)](../screenshots/web-word-detail-wide.png)

On the detail page, you can:

- Click the speaker icon in the top-right corner to replay the pronunciation and practice shadowing.
- Inspect the "Direct romaji input · variants allowed" section to see all commonly accepted spellings for the word at a glance.
- Click "Favorite" to save the entry to your personal Favorites, or click "Edit note" to jot down your own mnemonics, example sentences, or usage distinctions.
- Click any card under "Appears in" below to jump directly back to the full original passage where the word occurs.

## 2.3 Mistake Words: Targeted Practice for Frequently Mistyped Words

Whenever a keystroke error occurs on a word during regular practice, the engine automatically adds it to the mistake queue for that learning language. Click "Mistake Words" at the top of "My Practice" to start a targeted drill:

![Mistake Words practice view and source-article navigation](../screenshots/web-mistakes-wide.png)

- Previously mistyped entries are presented one by one. Type the matching keys and click "Check" (or press Enter) to verify your answer; Japanese mistake practice also fully supports lenient Japanese romaji matching.
- If you are unsure, click "Skip word" to revisit it later, or click "Appears in" below to review the word in its original context.
- If you want to organize your records externally, you can also export your mistake list as a standard CSV file under "Settings -> Backup and restore".

## 2.4 Favorites and Study Notes

Click "Favorites" in the left navigation bar to open your personal records hub, organized into four category tabs at the top: "Words", "Grammar", "Sentences", and "Notes":

![Favorites page (word list, details, source passages, and notes access)](../screenshots/web-personal-favorites-wide.png)

- The left list displays your saved items along with brief definitions. Selecting an item updates the right panel with audio playback, accepted variants, source dictionary details, "Appears in" passages, and any attached personal notes.
- Click the pencil icon on the "Notes" card on the right to add to or edit a note anytime. Saved changes stay anchored to the original article revision, so editing the article later will not lose the reference location.
- The Flutter client shares the same four-tab structure and workflow as the Web client:

![Favorites page on the Flutter client](../screenshots/flutter-personal-wide.png)

## 2.5 Language Elements: Cross-Article Search and Relationship Graph

Click "Language elements" in the top-right corner of "Review article" for structured review across Words, Grammar, and Sentences from either the current article or all studied articles:

![Language Elements page (scope switcher, part-of-speech/level/sort filters, and detail panel)](../screenshots/web-elements-list-wide.png)

- Use the scope switcher at the top to toggle between "This article" and "Studied articles".
- Quickly narrow entries by word group ("All words", "Noun", "Demonstrative", and "Other word groups"), curriculum level, and sort order (such as "Source order").
- When a word or grammar point has cataloged semantic or pragmatic contrast relationships (such as polite vs. casual request forms in Japanese), switch to the "Graph" view to explore connected nodes visually and navigate freely between related items and their original sentences using arrow keys or clicks.
