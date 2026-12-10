# Design Trade-offs and Benchmarks

Building a five-platform, local-first language-reading app that stays lightweight while handling CJK typography, sub-millisecond typing feedback, and optional local or remote models requires deliberate trade-offs. This chapter summarizes the key architectural choices, measured verification numbers, and remaining physical-device checks.

## Major Engineering Trade-offs

| Area | Chosen Approach | Alternatives Considered | Why This Trade-off Works Best |
| --- | --- | --- | --- |
| Desktop container | `Tauri v2` native window + optional `127.0.0.1` `typologue-daemon` browser archive | Electron with bundled Chromium | Avoids shipping hundreds of megabytes of duplicate browser runtime per installer while still offering a zero-WebView browser mode on any desktop machine. |
| Business logic layer | Single Rust crate (`typologue`, Edition 2024) | Separate TypeScript / Dart logic or multi-process microservices | Tokenization (`Lindera` IPADIC), SQLite transactions, `.zip` backups, kana-graph romaji matching, and model orchestration are written and tested once with zero drift between frontends. |
| Frontend stack | Selectable Web (`TypeScript` + `Vite`) and Flutter (`Dart` + `CanvasKit`) frontends | Shipping only one frontend or adding heavy client state frameworks | Web delivers the smallest installers and native OS font rendering; Flutter guarantees pixel-identical layout across OSes and WebViews. Sharing `EngineBridge` keeps backend maintenance unified. |
| Japanese lenient romaji | Pack-embedded `romaji/japanese-romaji.json` + kana-graph matcher + reverse Open JTalk recovery | Hardcoded frontend alias lists or single fixed key strings | Covers Hepburn, Kunrei, Nihon-shiki, `x-`/`l-` small kana, sokuon, and contextual `n` across 563,649 units (`99.96%` direct + `222` recovered, `0` prefix conflicts) with live hint updates. |
| Reading analysis layers | Deterministic dictionary/grammar base + optional `OPUS-MT` / local GGUF + optional remote LLM APIs + numeral/unit validators | Cloud-only LLM APIs or small local models without deterministic checks | Works completely offline with zero AI model installed, lets users opt into local or frontier cloud models per task, and blocks hallucinated numbers, weekdays, or physical units before caching. |
| Small local model execution | Per-word 1-token GBNF sense selection + pinned dictionary readings + fact checklists + lazy `WarmServer` (`60 s` idle unload) + opt-in allowlisted public dictionaries | Monolithic JSON with `{"cards":[]}` escape arrays, open ReAct web search, or cold-spawning `llama.cpp` per call | Eliminates `0/14` empty-output collapse (`Qwen2.5-1.5B` reaches `13/14` WSD and `11/11` translation), prevents reading hallucinations, cuts warm micro-call latency ~10x, and frees 100% of RAM when idle. |
| Remote LLM output and security | Strict JSON Schema (`strict: true` / `input_schema` / `responseSchema`), default `reasoningControl: "off"`, isolated `remote_provider_credentials` excluded from `.zip` backups, `curl` stdin header piping, and `fallbackToLocal` | Free-text prompt parsing, plaintext keys in settings/backups, or CLI header arguments | Eliminates Markdown chatter and long thinking delays, prevents secret leaks in backups or `ps` process listings, and keeps typing uninterrupted during network outages. |
| Data persistence and typing latency | Bundled `rusqlite` with append-only revisions + isomorphic optimistic input preview + drain-before-navigation batch queue | Overwriting articles in place or synchronous per-keystroke RPCs | Keeps keystroke-to-paint latency under $9\text{ ms}$ (`6.4–8.6 ms` measured) with zero dropped keys on navigation and permanent revision anchors for notes. |
| Resource distribution | Empty app build (`Pack::empty`) + external `.typopack` and `.tar` imports from `typologue-resources` | Pre-bundling `178 MB` starter packs into every installer or hosting a proprietary cloud store | Keeps app downloads compact, decouples code releases from dictionary updates, and avoids backend servers or telemetry. |
| Linux binary portability | Relocatable Ubuntu 22.04 `glibc 2.35` sysroot linking | Host `libc` linking on rolling distros or static `musl` | `GTK` / `WebKitGTK` requires dynamic `glibc`; linking against Jammy caps imported symbols at `GLIBC_2.34` so builds run cleanly across LTS distributions. |

## Measured Test and Performance Benchmarks

- Dual-mode automated test suite (`npm test`):
  - Without external packs (`TYPOLOGUE_TEST_PACK=/nonexistent`): passes `25` Node tests + `241` Rust tests + `cargo fmt --check` + `tsc --noEmit` + `flutter analyze` with zero warnings.
  - With external resources (`TYPOLOGUE_TEST_PACK=../resources`, auto-discovering `manifest.json`): passes `25` Node tests + `294` Rust tests.
- Interactive typing, lookup, and layout metrics (Linux `Intel Core i5-12500H`, AVX2, no GPU):
  - Single-keystroke visual round-trip: `6.4–8.6 ms`.
  - Dynamic lenient-romaji hint switch vertical shift: `0.000 px`; trailing punctuation baseline delta: `0.000 px`; dialogue speaker-to-romaji gap: `5.81 px`.
  - Indexed SQLite dictionary lookup: `0.30–1.97 ms` warm across 9,192 queries (`< 5 ms` target across full per-language dictionary databases).
- Local model and allowlisted public dictionary benchmarks (`typologue-daemon` + `WarmServer` + `Qwen2.5-1.5B` / `Qwen3-4B` `Q4_K_M`):
  - `0` model child processes at app startup; lazy `llama-server` spawns on first request and unloads back to `0` after the idle TTL.
  - Warm two-word disambiguation on `パンを食べた。`: `0.810 s`; fact-checked translation of `田中さんは駅に行きませんでした。`: `1.057 s` (`"Tanaka did not go to the station."`, `11/11` benchmark suite fidelity).
  - Opt-in allowlisted public dictionary lookup: resolves `推し活 -> おしかつ / oshikatsu` (`Jisho.org`, `4.44 ms` on subsequent SQLite cache hit), `ubiquitous -> /juːˈbɪk.wə.təs/` (`Free Dictionary API`), and `눈치` (`Wiktionary`), while making `0` outbound requests when disabled.
- Remote LLM wire-protocol verification: End-to-end headless Chrome 158 tests across both Web and Flutter against a loopback mock server verify `GET /v1/models`, strict `json_schema` + `reasoning_effort: "none"` probes, persistent per-task routing, and on-demand `word_spelling` resolution.

## Remaining Target-Hardware Verification

Linux native/browser builds, headless Chrome visual regressions (`47` screens in `content/screenshots/`), Windows Wine daemon execution, Android 16 KiB APK static checks, and macOS/iOS cross-compilation probes run cleanly in automation. Physical target-hardware QA continues on four fronts:

- Physical Android ARM64 phones and tablets: Interactive testing of external Bluetooth/USB keyboards, system Japanese IME composition, Android file-picker `.typopack` imports and `.zip` exports, native and neural TTS playback, and sustained thermal behavior during local inference.
- macOS and iPhone / iPad with Xcode signing: End-to-end signed app launch, `Files` picker and Trash coordination, `GCKeyboard` hardware keyboard switching, IPv6/HTTPS feed fetching, and background/memory-warning lifecycle transitions.
- Native Windows `x86-64` workstations: Interactive installer testing across paths with spaces and Unicode characters, SAPI voices, Recycle Bin cleanup after resource import, and native file dialogs.
- Broader multilingual corpus evaluation: Larger human-reviewed evaluation sets for `4B` local summaries and colloquial dialogues alongside additional open-licensed graded reading packs.
