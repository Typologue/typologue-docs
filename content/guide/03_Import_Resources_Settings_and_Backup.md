# 03. Importing Custom Content, Offline Resources, Remote LLMs, and Backups

Typologue launches in a lightweight, pack-free state by default. It lets you import any foreign-language reading material of your own along with external offline language packs, voices, and model resources. You can also optionally configure third-party LLM APIs or provider subscription accounts to invoke proprietary LLMs flexibly per task while staying strictly local-first, alongside fine-grained study settings and full database backup and restore.

## 3.1 Importing Articles: Pasted Text, Local Files, and Public Web Pages

On the **Discover** page, click the purple **Import text** button to open the import editor, which offers three import methods at the top:

![Import article screen (Paste text / Local file / Article URL)](../screenshots/web-import-wide.png)

![Import article screen in the Flutter app](../screenshots/flutter-import-wide.png)

1. **Paste text**: Enter an optional title, paste your foreign-language passage into the **Original text** box, and select the corresponding **Learning language** (Japanese, English, or Korean). After clicking **Import article**, the engine automatically performs sentence segmentation and tokenization locally (for Japanese, kana readings and romaji are generated automatically via the built-in IPADIC dictionary).
2. **Local file**: Directly select local `.txt` plain text files and `.epub` e-books. When importing an EPUB, Typologue lists the full table of contents locally so you can choose which chapters to practice, automatically extracting the body text and author metadata.
3. **Article URL**: Paste any publicly accessible `http://` or `https://` article URL (or paste the URL directly into the search bar at the top of **Discover**). After fetching, Typologue cleans the web page body and saves an offline copy so you can practice repeatedly anytime without an internet connection.
4. **Feed subscriptions**: Manage public RSS/Atom feeds under **Settings -> Data and content -> Feed sources**, then click **Refresh feeds** in **Discover** to pull the latest headlines. Selecting and importing an article converts it into a local offline article.

All custom imported articles support editing the title or body later. Typologue retains previous revisions so that existing study records, favorites, and notes always trace back accurately to their original text.

## 3.2 Offline Resources and Storage Management

Click **Resources** in the left navigation bar to open the **Offline resources** page, where you can import on demand and manage all four categories of external offline resources (language packs, local language models, dedicated offline translation models, and neural voice packs) alongside system offline speech:

![Offline resources management screen](../screenshots/web-resources-wide.png)

- **Language packs card**: Displays the name, version (for example, `typologue-starter · Version 37`), actual disk usage, and status of currently imported and active external language packs. When launching for the first time with no pack installed, click **Import resource** (**Resources -> Import**) to select a locally obtained `.typopack` archive (such as the compact `starter` pack or the full `expanded` pack). After verification, installation, and restart, the bundled lessons, dictionaries, grammar catalogs, and pack audio become active, and you can safely switch or roll back between multiple versions.
- **Models and voices card**: Shows language-pack audio, system offline speech voices (such as Linux `eSpeak NG`, with per-language preview), as well as optional user-imported local language models (GGUF `.tar`), dedicated translation models (CTranslate2 `.tar`), and neural voice packs (Sherpa-ONNX `.tar`).
- **Sources and licenses**: Transparently lists the sources and open-source licenses of all included dictionaries, public-domain corpora, and grammar catalogs at the bottom of the page.

Click **View storage details** to open the **Storage** management page (responsive across widescreen two-column and mobile portrait layouts):

![Storage management widescreen view](../screenshots/web-storage-wide.png)

![Storage management portrait view](../screenshots/web-storage-portrait.png)

- The top capacity bar visually breaks down total usage and proportions across 6 categories: language packs, language models, translation models, read-aloud voices, article cache, and other local data.
- Click **Article cache -> Manage** to inspect offline analysis cache usage per article, trim or clear individual articles, clear all caches, or rebuild caches in one click. Every cleanup action previews the estimated space to be freed beforehand and never deletes your typing progress checkpoints, favorites, or notes.

## 3.3 Personalized Settings

Click **Settings** in the left navigation bar to open global preferences (both the Web and Flutter clients support the exact same options and light/dark themes):

![Settings screen (light theme, widescreen)](../screenshots/web-settings-wide.png)

![Settings screen (dark theme, widescreen)](../screenshots/web-settings-dark-wide.png)

![Settings screen (mobile portrait)](../screenshots/flutter-settings-portrait.png)

Core settings sections:

- **Top quick configuration bar**:
  - **Learning language**: Switch the active learning language (Japanese, English, or Korean) whose language-specific options you are adjusting.
  - **Daily study amount**: Set your daily target by characters or words. Adjusting the slider updates the estimated study minutes in real time based on your personal pace, and you can toggle **Prefer slightly above the target**.
  - **Reference languages**: Configure up to 2 reference languages and their priority order per learning language (for example, showing Chinese definitions first and English definitions second for Japanese), either inheriting the global order or overriding it individually.
  - **Interface language & Appearance**: Switch between Chinese and English UI with one click, and choose from **Follow system**, **Light**, or **Dark** appearance.
- **Language-specific typing and display**:
  - **Japanese options**: Independently toggle **Kana readings**, **Romaji typing hints**, and **Lenient matching**, and switch **Input method** between **Direct romaji input** and **Japanese input method editor (IME)**.
  - **English options**: Independently toggle **Show IPA** phonetic transcriptions.
- **General typing and Typing statistics**:
  - Toggle **Auto-skip punctuation**, **Haptic feedback**, and **Hide the on-screen keyboard when a keyboard is connected**.
  - Click **Typing statistics >** in the upper right to toggle the live pace, accuracy, and error counters at the top of the practice screen (this setting does not affect the distraction-free, counter-free Focus Mode).
  - Click **Keyboard shortcuts** to view or customize key bindings for reading the current sentence aloud, reading the current word aloud, entering/exiting Focus Mode, and more.
- **Article analysis**: Independently toggle **Article summary**, **Grammar**, and **Dictionary definitions**. Click the arrow on the right of the section header to enter the advanced **Article analysis** page, where you can manage reference languages, local language packs and models, task-based model routing, and remote API profiles.

## 3.4 Remote LLM APIs, Subscription Sign-In, and Task-Based Model Routing

Typologue runs completely offline by default. If you want higher-quality proprietary LLM assistance for sentence translation, article summaries, contextual words and grammar, segmentation and tokenization of imported articles, or spelling and reading lookup for unfamiliar words, you can connect third-party APIs or sign in with provider subscription accounts under **Settings -> Article analysis**.

![Model routing and Remote API profiles entries in Article analysis settings](../screenshots/web-analysis-settings-wide.png)

### 1. Managing Remote API Profiles

Click **Remote API profiles** to open the unified profile list, where you can maintain multiple profiles across different providers and protocols (such as OpenAI-compatible, Anthropic, and Google Gemini) and inspect each profile's default model, thinking depth, and credential status at a glance:

![Remote API profiles list screen](../screenshots/web-api-profiles-wide.png)

Click **Add profile** or select any existing profile to open the profile editor (responsive across widescreen and mobile portrait layouts):

![Edit API profile screen (widescreen, showing connection and structured output verification result)](../screenshots/web-api-profile-editor-wide.png)

![Edit API profile screen (mobile portrait)](../screenshots/web-api-profile-editor-portrait.png)

Setup steps:

1. Enter a **Profile name** and choose a **Protocol** (`OpenAI-compatible`, `Anthropic`, or `Google Gemini`). Switching protocols automatically populates the corresponding default endpoint URL and recommended model.
2. Choose an **Authentication** method:
   - **API key**: Paste your provider's API key. Once saved, the interface displays only a masked suffix (such as `sk-...7654`); leave the field blank when editing other settings to keep the existing key.
   - **Subscription sign-in**: Fill in the corresponding OAuth endpoint parameters and click **Sign in**. Typologue opens the authorization page in your browser (or displays a device code) and polls automatically in the background to complete token issuance. You can click **Sign out** at any time to clear the local token.
3. Confirm the **Endpoint URL** and **Default model**: Click **Fetch models** to retrieve the list of available models directly from the remote endpoint and select one with a single click.
4. Configure **Thinking depth**, **Timeout (seconds)**, and **Max output tokens**: **Thinking depth** defaults to **Off** so reasoning models do not slow down your reading flow with lengthy thinking traces. When sending requests remotely, Typologue automatically attaches strict grammar constraints (JSON Schema / forced tool schema / `responseSchema`) so only the structured fields required for the active task are returned.
5. Click **Test connection** to verify network reachability, authentication credentials, and server compliance with structured output constraints. Once you see the green **Connected and structured output verified** indicator, click **Save** to apply.

### 2. Assigning Models Per Task

Return to **Article analysis** and open **Model routing** (or click **Assign models by task** directly from the **Remote API profiles** page). You can independently assign either the local engine or any enabled remote profile to each of the 5 LLM task scenarios, and override the model name and thinking depth per task:

![Task-based model routing screen (widescreen)](../screenshots/web-model-routing-wide.png)

![Task-based model routing screen (mobile portrait)](../screenshots/web-model-routing-portrait.png)

- **Sentence translation**: Defaults to **Local auto (dedicated translator first)**, or can be routed to a lightweight, fast remote model with thinking depth set to **Off**.
- **Article summary**: Can be assigned to a remote model with stronger long-context comprehension (for example, with thinking depth set to **Minimal**).
- **Contextual words and grammar**: Can be routed to a remote model to improve polysemous word disambiguation and complex sentence grammar explanations while keeping exact anchor alignment with the source sentence.
- **Structured segmentation & tokenization**: Defaults to the local tokenizer, and can be switched to remote structured segmentation and tokenization when importing archaic registers or complexly formatted articles.
- **Unfamiliar word spelling & reading**: When you encounter a newly coined word or proper noun not found in the offline dictionary, the **Words** panel on the right side of the practice screen displays a **Fetch spelling & reading** button. Clicking it queries the selected model on demand for the word's reading, romaji/pronunciation, accepted typing keys, and concise definition, then caches the result locally. If a public dictionary source matches, a **Source** badge appears below the entry (for example, `Jisho.org (JMdict / EDRDG)`, `Free Dictionary API`, or `Wiktionary`).
- **Fall back to local when remote unavailable**: Recommended to keep enabled. When you are offline, experience a remote timeout, or run out of quota, Typologue seamlessly falls back to local dictionaries, tokenizers, or local models so your typing practice is never interrupted.
- **Local model public dictionary lookup**: Disabled by default to keep local usage strictly offline with zero outbound requests. If you use the local engine (Local Language Mini-Agent) and want to automatically query the language pack's built-in allowlist of free public dictionaries (such as Jisho.org, Free Dictionary API, and Wiktionary) for trending slang, loanwords, or unlisted proper nouns, you can enable this toggle manually. Lookups transmit only the current unfamiliar term, results are cached locally for 30 days, and Japanese kana readings along with the complete set of lenient Japanese romaji input keys are deterministically generated by local rules.

## 3.5 Backup and Restore

Under **Settings -> Data and content -> Backup and restore**, you can export all of your local study data into a single ZIP archive:

- **What is included**: Practice progress and checkpoints for all articles, daily study targets and preferences, favorites, personal notes, mistake records, custom imported articles and their revision histories, plus non-sensitive remote API profile metadata and model routing rules. (Large offline language packs and model binaries are excluded, and for security, API keys and subscription OAuth tokens are never exported into the backup ZIP.)
- **Migrating across devices or restoring after reinstall**: Select the exported backup ZIP on the new device. Typologue first shows a backup preview (matching language pack version and record summary) and then atomically restores all data once confirmed. If you use remote APIs, simply re-enter your API keys or sign in to your subscriptions again under **Remote API profiles** after restoring.
- **Exporting mistake words**: From the same page, you can export your mistake word list as a `.csv` file for importing into other study tools or printing for review.
