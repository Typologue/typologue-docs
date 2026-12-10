# Technical Implementation

These chapters explain how Typologue is built under the hood: how the shared Rust engine, SQLite database, lenient Japanese romaji matcher, offline and remote model pipelines, Web and Flutter frontends, CJK typography, and five-platform builds fit together, along with the engineering trade-offs behind each choice.

## Codebase Overview

The application centers on a single Rust engine (`typologue`) paired with two feature-equivalent frontends (TypeScript Web and Dart Flutter), totaling roughly 104,000 lines of application and test-orchestration code:

| Component | Directory | Files | Lines | Primary Responsibilities |
| --- | --- | ---: | ---: | --- |
| Rust Core Engine and Platform Layer | `app/src-tauri/src/` | 124 | 62,172 | Bundled SQLite storage, tokenization and dictionary lookup, kana-graph Japanese romaji matching, local and remote structured LLM routing, OAuth subscription sign-in, offline TTS, atomic resource installs, and `.zip` backups |
| Web Frontend (TypeScript + Vite) | `app/web/src/` and `app/web/public/` | 24 | 14,130 | Framework-free DOM responsive UI, isomorphic input preview, browser-side EPUB reader, remote API and routing views, and keyboard focus restoration |
| Flutter Frontend (Dart + CanvasKit) | `app/flutter/lib/` | 38 | 27,976 | Cross-platform pixel-consistent UI, custom CJK reading layout and caret animation, and full screen and keyboard parity with Web |
| Browser Host, Build, and Test Scripts | `app/scripts/` | 29 | 17,570 | `127.0.0.1` HTTP/WebSocket daemon bridge, five-platform build scripts, and headless browser visual and interaction tests |

```mermaid
flowchart LR
  subgraph UI["Selectable Frontends"]
    Web["Web UI (TypeScript)"]
    Flutter["Flutter UI (Dart)"]
  end

  subgraph Transport["EngineBridge Transport"]
    TauriIPC["Tauri v2 Native IPC"]
    LocalHTTP["Local HTTP + WebSocket (127.0.0.1)"]
  end

  subgraph Core["Shared Rust Core (typologue crate)"]
    Practice["Practice, Romaji Graph & Pace"]
    Storage["SQLite Store, Revisions & Backup"]
    Content["External Language Packs, Dictionaries & Articles"]
    Analysis["Lazy Warm Local Models & OPUS-MT"]
    RemoteLLM["Remote LLM Profiles, OAuth & JSON Schema"]
    Speech["Pack Audio, Sherpa-ONNX & OS TTS"]
  end

  Web --> TauriIPC
  Web --> LocalHTTP
  Flutter --> TauriIPC
  Flutter --> LocalHTTP
  TauriIPC --> Core
  LocalHTTP --> Core
```

## Chapters

- [Runtime and Cross-Platform Delivery](01_Architecture_and_Runtime_Delivery.md): Three-repository separation, native Tauri window vs. `127.0.0.1` browser daemon, `EngineBridge` transport decoupling, five-platform CI builds, Ubuntu 22.04 `glibc 2.35` linking, and Android 16 KiB page alignment.
- [Engine, Storage, and Input Matching](02_Engine_Storage_and_Input_Pipeline.md): Immutable SQLite article revisions, optimistic typing preview and serialized batch saves, the kana-graph lenient Japanese romaji matcher, long-text portion planning, and multi-format article imports.
- [Offline Resources, Models, and Speech](03_Offline_Resources_Analysis_and_Speech.md): External `.typopack` and model installation transactions, `< 5 ms` dictionary and grammar lookup, numeral/unit translation checks, small local model runtime (`WarmServer`, 1-token sense selection, allowlisted public dictionary lookup), remote LLM profiles and JSON Schema enforcement, and three-tier offline speech.
- [Web and Flutter Frontends and Typography](04_Dual_Frontend_UI_and_Typography.md): Side-by-side comparison of the Web and Flutter frontends, trailing punctuation clustering, collapsed ruby rows, unified light/dark theming, and keyboard focus management.
- [Design Trade-offs and Benchmarks](05_Engineering_Tradeoffs_and_Verification.md): Key architectural alternatives and trade-offs, test and latency benchmarks, and target-device verification steps.

## Automated Visual Regression and Screenshots

Headless browser tests (`app/scripts/capture_docs_screenshots.py`, driving Chrome 158 and ChromeDriver against the real daemon) visit every major screen across Web (30 views) and Flutter (17 views), assert CJK layout geometry, and refresh the 47 canonical screenshots in `content/screenshots/` in place:

```bash
python3 app/scripts/capture_docs_screenshots.py \
  --web-tar app/artifacts/browser/web/release/Typologue-browser-web-linux-x64.tar \
  --flutter-tar app/artifacts/browser/flutter/release/Typologue-browser-flutter-linux-x64.tar \
  --out docs/content/screenshots
```

Append `--frontend web` or `--frontend flutter` to refresh a single frontend.

## Related Sections

- Step-by-step learner manual: [User Guide](../guide/README.md)
- Product philosophy, UI workflows, data model, and wireframes: [Product Design](../design/README.md)
- Release milestones and retired early designs: [Changelog](../CHANGELOG.md)
