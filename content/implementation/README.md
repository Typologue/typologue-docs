# Typologue Technical Implementation (Architecture & Engineering Decisions)

This documentation suite records Typologue's complete technical implementation path, core subsystem designs, and engineering trade-offs. Unlike the product requirements and contract specifications under `docs/design/`, this suite focuses on codebase organization, data flows, algorithmic details, the decoupled three-repository build pipeline (`app` / `docs` / `resources`), and the practical trade-offs made across performance, privacy, binary size, and maintainability. For historical evolution and deprecated designs, see [CHANGELOG.md](../CHANGELOG.md).

## 1. Codebase Scale and Overall Architecture

The core application consists of a single Rust core engine paired with two functionally equivalent frontends, totaling roughly 104,000 lines of core business logic:

| Subsystem | Directory | Files | Lines of Code | Core Responsibilities |
| --- | --- | ---: | ---: | --- |
| Rust Core Engine & Platform Bridges | `app/src-tauri/src/` | 124 | 62,172 | SQLite persistence, tokenization and dictionary lookup, lenient Japanese romaji matching, local and remote LLM structured-inference routing, OAuth subscription sign-in, speech synthesis, resource pack transactions, and backup import/export |
| Web Frontend (TypeScript + Vite) | `app/web/src/` and `app/web/public/` | 24 | 14,130 | Lightweight DOM responsive UI, remote API configuration and model-routing workbench, shared instant preview and keyboard state machine, frontend EPUB parsing, and accessible focus restoration |
| Flutter Frontend (Dart + CanvasKit) | `app/flutter/lib/` | 38 | 27,976 | Pixel-consistent cross-platform UI, remote API configuration and model-routing UI, custom typography and caret animations, and full business-route and keyboard-accessibility parity with Web |
| Browser Host, Build & Automated Tests | `app/scripts/` | 29 | 17,570 | Local HTTP/WebSocket daemon bridge, dual-frontend multi-target build orchestration, and headless end-to-end smoke test and canonical screenshot capture suites |

```mermaid
flowchart LR
  subgraph UI["Selectable Frontends"]
    Web["Web UI (TypeScript + Vite)"]
    Flutter["Flutter UI (Dart + CanvasKit/Skia)"]
  end

  subgraph Transport["EngineBridge Transport Layer"]
    TauriIPC["Tauri v2 Native IPC"]
    LocalHTTP["Local HTTP + WebSocket (127.0.0.1)"]
  end

  subgraph Core["Shared Rust Core (typologue crate)"]
    Practice["Practice, Romaji Graph & Pace"]
    Storage["SQLite Store, Revisions & Backup"]
    Content["External Language Packs, Dictionaries & Articles"]
    Analysis["Warm Local Agent Harness (H1/H2/H3) & OPUS-MT"]
    RemoteLLM["Remote LLM Profiles, OAuth & Grammar Schema"]
    Speech["Pack Audio, eSpeak NG & Sherpa-ONNX"]
  end

  Web --> TauriIPC
  Web --> LocalHTTP
  Flutter --> TauriIPC
  Flutter --> LocalHTTP
  TauriIPC --> Core
  LocalHTTP --> Core
```

## 2. Chapter Guide

- [01. Overall Architecture and Cross-Platform Delivery Pipeline](01_Architecture_and_Runtime_Delivery.md): Three-repository decoupling and pack-free cold start, dual runtime modes (Tauri native shell and standalone browser daemon), `EngineBridge` transport decoupling, the dual-frontend × 5-platform CI pipeline, Ubuntu 22.04 Jammy `glibc 2.35` compatibility, and Android 16 KiB page-alignment strategy.
- [02. Core Engine, Storage Architecture, and Input Pipeline](02_Engine_Storage_and_Input_Pipeline.md): SQLite schema and revision retention, optimistic concurrent write queue for practice sessions, full lenient Japanese romaji matching engine (`romaji/japanese-romaji.json`), zero-latency preview synchronization across both frontends, and long-passage segmentation estimation algorithms.
- [03. External Offline Resources, Local & Remote Analysis, and Speech Pipeline](03_Offline_Resources_Analysis_and_Speech.md): Architecture and atomic installation transactions for the four categories of external offline resources, dictionary and grammar lookup, resident warm Local Language Mini-Agent (`H1/H2/H3`) with allowlisted public dictionary lookup, third-party remote API configuration and subscription sign-in, grammar-constrained structured output, reasoning-depth suppression and per-scenario model routing, offline speech synthesis, and storage governance.
- [04. Dual-Frontend Implementation, Typography Engine, and Headless Visual Regression](04_Dual_Frontend_UI_and_Typography.md): Architectural comparison between Web and Flutter frontends, responsive layouts, CJK punctuation-clustering and zero-baseline-drift typography algorithms, dual-frontend UI parity for remote API and model routing, unified light/dark theme system, keyboard focus preservation, and full-surface headless screenshot comparison.
- [05. Core Engineering Trade-Offs and Measured Verification Metrics](05_Engineering_Tradeoffs_and_Verification.md): Summary of alternatives and rationale behind key architectural decisions, dual-mode test baselines (standalone pack-free and with external resources), end-to-end wire-protocol benchmarks for the Local Language Mini-Agent and remote LLMs, and cross-platform real-device acceptance paths.

## 3. Canonical UI Screenshot Asset Policy

All UI screens visited via headless browser automation are written automatically under canonical filenames into [`docs/screenshots/`](../screenshots/). During verification of a new release, existing files are overwritten in place so the repository always keeps a complete set of real screenshots for the current version while avoiding historical binary bloat.

Generation and refresh command (uses headless Chrome 158 and ChromeDriver to capture 30 Web screenshots and 17 Flutter screenshots—47 real screenshots in total; supports `--candidate-dir` or `--web-tar` / `--flutter-tar` + `--pack-from-tar`):

```bash
python3 app/scripts/capture_docs_screenshots.py \
  --web-tar app/artifacts/browser/web/release/Typologue-browser-web-linux-x64.tar \
  --flutter-tar app/artifacts/browser/flutter/release/Typologue-browser-flutter-linux-x64.tar \
  --out docs/screenshots
```

To refresh only a single frontend, append `--frontend web` or `--frontend flutter`.

## 4. Related Documentation

- For the end-to-end learner manual, see the [Typologue User Guide](../guide/README.md).
- For upstream Product Design requirements, data contracts, and the 72 wireframe specifications, see [design/README.md](../design/README.md).
- For release history and archived deprecated designs, see [CHANGELOG.md](../CHANGELOG.md).
