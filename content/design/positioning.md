# Similar Tools and Positioning

Keyboard-driven practice and assisted reading each have well-established tools, yet learners who want to read an entire foreign-language book or article by typing it often have to stitch multiple apps together. Typologue sits at the intersection of three existing categories: vocabulary typing trainers, full-book typing sites, and assisted foreign-language readers.

## Three Neighboring Categories

| Category and Examples | What They Do Well | Where Foreign-Language Readers Hit Limits | How Typologue Approaches It |
| --- | --- | --- | --- |
| Vocabulary typing trainers (`Qwerty Learner`) | Instant keystroke feedback, curated exam and technical word lists, pronunciation playback, dictation mode, and mistake review right in a browser or editor. | Practice centers on isolated word lists rather than continuous stories or dialogues, so words are detached from real narrative context. | Uses complete passages and dialogues as the unit of practice, keeping every reviewed word, mistake, and grammar note anchored to the original sentence where you met it. |
| Full-book typing websites (`TypeLit.io`, `Entertrained`) | Calm, page-by-page typing through classic literature with saved reading position. | Built primarily for native-language typing; lacks offline bilingual dictionaries, grammar breakdowns, or multi-step input and reading annotations for non-Latin scripts (such as Japanese furigana and lenient romaji or Korean syllable-to-jamo decomposition). | Pairs full-book portion planning across any language with offline dictionaries, sentence translations, and script-aware reading and input layers. |
| Assisted language readers (`LingQ`, `Readlang`, `Satori Reader`, `Lute`) | Tap-to-lookup glosses, contextual explanations, audio narration, EPUB/web imports, and vocabulary tracking across articles. | Reading is mostly passive visual scanning, and many hosted services require cloud accounts and ongoing subscriptions to store personal texts and notes. | Adds active sentence-by-sentence typing to deepen attention, while keeping your library, dictionaries, models, and notes local on your own device. |

## Case Study: Why Japanese Exercises the Hardest Edges

Although Typologue is built for reading and typing across all languages, Japanese — one of our primary experimental languages during development alongside Korean and English — highlights the practical friction of typing-based reading most clearly because kanji, kana readings, romaji spelling variants, and word boundaries all interact on every line.

- `Shiritai` offers a browser extension for furigana lookup alongside a web typing tool for short stories and pasted Japanese snippets (accepting both Hepburn and Kunrei romaji). It works very smoothly for short web excerpts, whereas Typologue focuses on long-running ownership of full works — importing multi-chapter EPUBs or long texts without short character limits, splitting them into comfortable daily portions, and keeping everything offline.
- `SuraSura Typing` guides learners through individual Japanese sentences from curated packs with romaji hints, audio, grammar breakdowns, and adaptive sentence selection that targets weak words. Where `SuraSura` reorders sentences to drill vocabulary, Typologue follows the author's original text from start to finish and adapts the portion boundaries, pace estimate, and inline help around the work you chose to read.
- `Satori Reader` sets a high bar for human-edited Japanese reading series, voice acting, and context-sensitive annotations that explain why a word or construction means what it does in a specific sentence. Its catalog is fixed to its own editorial series; Typologue brings source-backed dictionary senses, grammar matching, and local or user-configured model explanations to texts you import yourself.

## Where Typologue Fits Best — and Its Trade-offs

Typologue is designed for learners who already have something they want to read in their target language — a classic novel, an EPUB chapter, a public news article, or a short situational dialogue — and want a calm, durable workspace to read it all the way through over days or weeks.

In one continuous loop, you pick a sentence-aligned portion sized to your daily target, see a realistic reading-time estimate based on your own pace, type through the passage with instant lexical and audio help, review unfamiliar or mistyped words afterward, and pick up cleanly from your saved checkpoint the next day.

Choosing a local-first, bring-your-own-text design also comes with two honest trade-offs:

1. Initial resource setup: Unlike a zero-setup web app that streams everything from a cloud server, offline dictionaries, neural voices, and local translation or language models take disk space and require a one-time local import (unless you prefer pasting text right away or connecting a remote LLM API).
2. Curated graded reading supply: While optional per-language corpus packs include curated dialogues and public-domain works, and the Discover tab can pull from public RSS/Atom feeds and Wikipedia featured articles, an app engine alone does not replace a large, human-graded curriculum. Building richer open reading collections remains an ongoing content effort separate from the core reader.
