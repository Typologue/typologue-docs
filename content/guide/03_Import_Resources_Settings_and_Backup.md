# Import Content, Resources, Remote Models, and Backup

Typologue works out of the box without forcing you to download gigabytes of bundled data up front. You can import your own books and articles, add offline language packs, translation models, and neural voices whenever you want them, optionally route tasks to third-party cloud or local LLM servers, and export everything in a single portable `.zip` backup.

## Importing Texts, Books, Web Pages, and Feeds

Click the purple `Import text` button on the `Discover` page to open the import editor:

![Import article screen showing Paste text, Local file, and Article URL modes](../screenshots/web-import-wide.png)

![Import article screen in the Flutter client](../screenshots/flutter-import-wide.png)

1. Paste text: Enter an optional title, paste a Japanese, English, or Korean passage, and click `Import article`. Typologue normalizes and tokenizes the text locally (generating kana readings and romaji automatically via `Lindera` IPADIC when a Japanese pack is installed).
2. Local file: Pick a local `.txt`, `.md`, or `.epub` file. When you choose an `.epub` book, Typologue lists its table of contents in reading order so you can pick the exact chapter to import while preserving author metadata and embedded Japanese `<ruby>` readings.
3. Article URL: Paste any public `https://` article URL (or paste it straight into the `Discover` search box) to extract a clean offline reading copy that works without an internet connection afterward.
4. Public RSS and Atom feeds: Manage feed subscriptions under `Settings -> Data and content -> Feed sources`, then click `Refresh feeds` in `Discover` to pull recent headlines and save selected articles offline.

Local pasted texts and file imports can be edited at any time; Typologue saves a new revision while keeping earlier practiced revisions and notes intact.

## Managing Offline Resources and Storage

Open `Resources` from the main navigation to manage your `.typopack` language packs, local GGUF language models, `CTranslate2` offline translation models, `Sherpa-ONNX` neural voice packs, and OS offline speech voices:

![Offline resources management screen](../screenshots/web-resources-wide.png)

- Language packs and corpus packs: Displays each installed per-language Language Pack and optional Corpus Pack with its revision, disk size, and active status. Click `Import resource` to install downloaded `.typopack` files (such as `typologue-lang-ja.typopack` alongside `typologue-corpus-ja.typopack` or `typologue-lang-en.typopack`), layering multiple languages simultaneously without losing study checkpoints.
- Models and voices: Lists packaged lesson audio, zero-footprint OS speech voices (with per-language preview), and any imported local language models, dedicated translation models, or neural voice packs.
- Open-source attributions: Lists upstream dictionary, corpus, and grammar licenses transparently at the bottom of the screen.

Click `View storage details` to open `Storage` management:

![Storage management in widescreen layout](../screenshots/web-storage-wide.png)

![Storage management in portrait layout](../screenshots/web-storage-portrait.png)

- The color-coded bar breaks down disk usage across six categories: language packs, language models, translation models, voices, article cache, and other local data.
- Open `Article cache -> Manage` to inspect cache sizes per article and slim, clear, or rebuild derived summaries and translations — previewing reclaimable space beforehand without ever deleting checkpoints, favorites, or notes.

## Preferences and Reference Languages

Open `Settings` to customize per-language study options and shared preferences across light and dark themes:

![Settings screen in light widescreen layout](../screenshots/web-settings-wide.png)

![Settings screen in dark widescreen layout](../screenshots/web-settings-dark-wide.png)

![Settings screen in mobile portrait layout](../screenshots/flutter-settings-portrait.png)

- Top quick controls: Choose the learning language whose options you want to edit (matching your installed per-language packs or any imported text), set your daily study target (with live personal reading-time estimates), configure up to two ordered reference languages per learning language (independently of `English` / `简体中文` UI language), and switch between `Follow system`, `Light`, and `Dark` themes.
- Language-specific options: Toggle Japanese furigana, romaji hints, lenient matching, and direct romaji vs. system IME; toggle English `IPA` phonetic display.
- General typing and shortcuts: Toggle `Auto-skip punctuation`, `Haptic feedback`, `Hide the on-screen keyboard when a keyboard is connected`, live `Typing statistics` (`CPM` / `WPM`), and custom `Keyboard shortcuts`.
- Article analysis: Toggle `Article summary`, `Grammar`, and `Words`, or open the dedicated `Article analysis` page to configure model routing, optional public dictionary lookup, and remote API profiles.

## Optional Remote LLM Profiles and Per-Task Routing

Typologue runs completely offline by default. If you want to use cloud models (or a local `Ollama` / `vLLM` server) for specific study tasks, open `Settings -> Article analysis`:

![Model routing and Remote API profiles in Article analysis settings](../screenshots/web-analysis-settings-wide.png)

### Setting Up Remote API Profiles

Open `Remote API profiles` to manage providers across `OpenAI-compatible`, `Anthropic`, and `Google Gemini` protocols:

![Remote API profiles list](../screenshots/web-api-profiles-wide.png)

Click `Add profile` or select an existing profile to open the editor:

![API profile editor in widescreen showing verified structured-output probe](../screenshots/web-api-profile-editor-wide.png)

![API profile editor in mobile portrait](../screenshots/web-api-profile-editor-portrait.png)

1. Enter a profile name and select `OpenAI-compatible`, `Anthropic`, or `Google Gemini` to prefill the default endpoint URL and model.
2. Choose `API key` (stored write-only and shown only as a masked suffix like `sk-...7654`) or `Subscription sign-in` (browser OAuth 2.0 PKCE or device-code sign-in with one-click `Sign out`).
3. Confirm the endpoint URL and default model (or click `Fetch models` to pick from the server's live model list).
4. Keep `Thinking depth` at `Off` (default) for snappy responses without long chain-of-thought delays; every remote request automatically enforces strict JSON Schema output so the model returns only the required fields.
5. Click `Test connection` to verify credentials, schema compliance, and round-trip latency, then click `Save`.

### Routing Individual Study Tasks

Open `Model routing` to choose local execution or any enabled remote profile independently for each of the five tasks:

![Per-task model routing in widescreen](../screenshots/web-model-routing-wide.png)

![Per-task model routing in mobile portrait](../screenshots/web-model-routing-portrait.png)

- Sentence translation: Defaults to local (`OPUS-MT` first), or routes to a fast remote model while retaining number, weekday, and unit checks.
- Article summary: Defaults to local GGUF, or routes to a remote model for longer passages.
- Contextual words and grammar: Defaults to local GGUF, or routes to a remote model while keeping exact word and span anchors.
- Structured segmentation & tokenization: Defaults to local tokenizers, or routes complex newly imported prose to lossless remote segmentation.
- Unfamiliar word spelling & reading: Powers the `Fetch spelling & reading` button on unlisted words, returning readings, typing keys, glosses, and dictionary source badges (`Jisho.org`, `Free Dictionary API`, `Wiktionary`).
- Fall back to local when remote unavailable: Keep enabled so offline travel, timeouts, or expired quotas fall back seamlessly to local tools without interrupting typing.
- Local model public dictionary lookup: Off by default for strict offline operation. Turning it on lets local analysis query the language pack's allowlist of free public HTTPS dictionaries for unlisted words or idioms (sending only the word itself and caching results locally for 30 days).

## Portable Backups and Mistake Export

Under `Settings -> Data and content -> Backup and restore`, export all local study data into a single `.zip` archive:

- Included in `.zip` backups: Checkpoints, archived sessions, daily targets, preferences, favorites, personal notes, mistake history, imported articles and revisions, plus non-secret remote profile settings and task routes. Large offline resource packages are kept separately, and raw API keys and OAuth tokens are always excluded for safety.
- Restoring on another device: Pick a backup `.zip` to inspect its verified preview summary, then confirm to restore all progress atomically (if you use remote APIs, simply re-enter your API key or sign in again afterward).
- Mistake `.csv` export: Export mistyped words and source citations as a `.csv` file from the same screen.
