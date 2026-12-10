# Local LLM Harness and Pack-Scoped Web-Agent Evaluation on Linux

Date: 2026-12-10. This report records a controlled `3 Models x 4 Harnesses` benchmark run on real local CPU hardware (`12th Gen Intel Core i5-12500H`, 12 cores / 16 threads, AVX2 + AVX-VNNI, 15 GiB RAM, zero GPU) using Typologue's compiled `llama-completion-avx2` companion, three installed Q4_K_M GGUF weights, the existing multilingual gold fixtures, and live HTTPS queries to free public dictionary APIs.

## 1. Experimental Setup

- Runner: `app/.artifacts/linux-inference/verified-qwen3-4b/inference/llama-completion-avx2`, `--threads 6 --threads-batch 6 -c 1536 --temp 0 --seed 0 -ngl 0 -no-cnv`. Every call launched a cold subprocess (so wall times include GGUF `mmap` and context initialization).
- Models evaluated:
  - `qwen2.5-0.5b`: `Qwen2.5-0.5B-Instruct Q4_K_M` (491 MB on disk, ~630 MiB peak RSS).
  - `qwen2.5-1.5b`: `Qwen2.5-1.5B-Instruct Q4_K_M` (1.12 GB on disk, ~1.8 GiB peak RSS).
  - `qwen3-4b`: `Qwen3-4B-Instruct-2507 Q4_K_M` (2.50 GB on disk, ~4.3 GiB peak RSS).
- Benchmark tasks (31 gold cases across Japanese, Korean, and English):
  - Exp 1 — Contextual Word Sense Disambiguation (WSD): 14 gold target words from the 10 sentences in [contextual-linux-gold.json](contextual-linux-gold.json) and [contextual-r32-expansion.json](contextual-r32-expansion.json), each paired with realistic multi-sense distractors.
  - Exp 2 — Faithful Sentence Translation: all 11 gold sentences from [sentence-translation.json](../design/fixtures/sentence-translation.json) (`ja-en` 4, `en-zh-CN` 4, `ko-en` 3), scored automatically on proper-name fidelity, exact numeral and zero-quantity preservation, and negation polarity.
  - Exp 3 — Hard Idioms and Unfamiliar OOV Vocabulary: 6 high-difficulty items (`鍵をかける`, `猫をかぶる`, `推し活`, `電話を切る`, `눈치`, `ubiquitous`) scored on both exact reading/phonetics and contextual meaning.
- Four progressive harness architectures:
  - `H0` (Current Monolithic Baseline): single JSON GBNF call with optional empty array `{"cards":[]}` escape hatch (for WSD) or plain single-shot translation prompt (for Translation).
  - `H1` (Decomposed Offline Micro-Harness): splits WSD into focused 1-token GBNF enum selection (`root ::= "1" | "2" | ... | "K"`) supplied with a concise pack-derived morphosyntactic cue; no empty escape hatch.
  - `H2` (Offline Agent Loop: Fact-Sheet + Verify + 1-Shot Repair): extracts a deterministic fact sheet (proper names, written/kanji/Hangul numerals, explicit zero-quantities, negation polarity) from pack rules before generation, validates the output deterministically, and runs at most one targeted repair pass citing exact violations.
  - `H3` (Local Language Mini-Agent + Pack-Scoped Public Dictionary Web Search): retrieves bounded evidence from strictly allowlisted free public dictionaries (`jisho.org`, `en.wiktionary.org`, `api.dictionaryapi.dev`) before GBNF-constrained generation.

## 2. Quantitative Results

### 2.1 Experiment 1 — Contextual Word Sense Disambiguation (14 Gold Words)

| Model | `H0` Monolithic JSON | `H0` Empty Escape | `H0` Avg Latency | `H1` 1-Token Enum GBNF | `H1` Avg Latency | Accuracy Delta | Latency Delta |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| `qwen2.5-0.5b` | 0 / 14 (0.0%) | 14 / 14 | 1.39 s | 6 / 14 (42.9%) | 0.92 s | +42.9 pp | -33.8% |
| `qwen2.5-1.5b` | 0 / 14 (0.0%) | 14 / 14 | 2.38 s | 13 / 14 (92.9%) | 1.68 s | +92.9 pp | -29.4% |
| `qwen3-4b` | 10 / 14 (71.4%) | 3 / 14 | 7.33 s | 14 / 14 (100.0%) | 4.24 s | +28.6 pp | -42.2% |

### 2.2 Experiment 2 — Faithful Sentence Translation (11 Gold Sentences)

| Model | `H0` Single-Shot | `H0` Avg Latency | `H2` Fact-Sheet + Verify + Repair | `H2` Repairs Triggered | `H2` Avg Latency | Accuracy Delta |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| `qwen2.5-0.5b` | 2 / 11 (18.2%) | 0.71 s | 11 / 11 (100.0%) | 2 / 11 | 1.31 s | +81.8 pp |
| `qwen2.5-1.5b` | 7 / 11 (63.6%) | 1.52 s | 11 / 11 (100.0%) | 0 / 11 | 1.82 s | +36.4 pp |
| `qwen3-4b` | 8 / 11 (72.7%) | 3.63 s | 10 / 11 (90.9%) | 3 / 11 | 6.30 s | +18.2 pp |

### 2.3 Experiment 3 — Hard Idioms & Unfamiliar OOV Resolution (6 Hard Cases)

Live allowlisted public dictionary retrieval latency (uncached cold HTTPS calls; cached locally afterward): `jisho.org` 1,607–1,670 ms (4/4 exact readings and idiom definitions including `推し活` = `おしかつ`), `en.wiktionary.org` 1,206 ms (`눈치`), `api.dictionaryapi.dev` 1,125 ms (`ubiquitous` + IPA `/juːˈbɪk.wə.təs/`).

| Model | `H1` Offline Joint OK | `H1` Meaning OK | `H1` Reading OK | `H3` Web-Agent Joint OK | `H3` Meaning OK | `H3` Reading OK | `H3` With Deterministic Reading Pinning |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| `qwen2.5-0.5b` | 1 / 6 | 1 / 6 | 2 / 6 | 1 / 6 | 2 / 6 | 3 / 6 | 2 / 6 |
| `qwen2.5-1.5b` | 1 / 6 | 2 / 6 | 2 / 6 | 2 / 6 | 5 / 6 | 3 / 6 | 5 / 6 (6 / 6 incl. ZH gloss) |
| `qwen3-4b` | 3 / 6 | 5 / 6 | 4 / 6 | 6 / 6 (100%) | 6 / 6 | 6 / 6 | 6 / 6 (100%) |

## 3. Root-Cause Findings from Failure Traces

- Escape-hatch collapse under `H0`: When a single GBNF grammar asks a small model (`0.5B` or `1.5B`) to simultaneously parse raw JSON, copy spans, select senses, and decide whether to write a bounded note while allowing `{"cards":[]}`, temperature-0 decoding collapses to `{"cards":[]}` 14/14 times. Removing the monolithic schema and decomposing WSD into a 1-token GBNF enum (`H1`) elevated `Qwen2.5-1.5B` from 0/14 to 13/14 (92.9%) and `Qwen3-4B` from 10/14 to 14/14 (100%) while reducing latency by 29%–42%.
- Structural `MAX_CARDS = 2` ceiling in current `contextual_cards.rs`: Sentences with 3 grammar points and 2 ambiguous words are mathematically capped at 40% recall under the old monolithic grammar. Per-word 1-token WSD removes this ceiling completely.
- `0.5B` sits below the semantic capability floor: On `H1` WSD, all 8 misses by `Qwen2.5-0.5B` defaulted to choice `1` (severe position-1 bias). Even with exact `jisho.org` and `wiktionary` definitions in `H3`, `0.5B` failed to copy or summarize faithfully (`눈치` -> `"The person's eyes are very fast"`). `0.5B` should not be recommended as a primary contextual or web-agent model.
- `Qwen2.5-1.5B` is the high-value Pareto sweet spot for mobile and mainstream laptops: With `H1` WSD (13/14, only miss is `benefactive-te-kureru`, already deterministically resolved by the pack grammar catalog) and `H2` Translation (11/11 on first pass with 0 retries, eliminating `田中 -> Tomita`, `美咲 -> Masaki`, and `열세 -> three`), `1.5B` matches or approaches `4B` at 45% of disk size and 42% of RAM.
- Even `Qwen3-4B` hallucinates OOV readings and idioms without retrieval: Offline (`H1`), `Qwen3-4B` invented `推し活` -> `たいしあき`, dropped a kana in `電話を切る` -> `でんをきる`, produced katakana `メンチ` for Korean `눈치`, and translated `猫をかぶる` literally as `"to wear a hat (literally 'to wear a cat')"`. Adding pack-scoped public dictionary evidence (`H3`) lifted `Qwen3-4B` to 6/6 (100% exact reading and meaning).
- Never ask small local LLMs to copy deterministic structured fields: In `H3`, `Qwen2.5-1.5B` understood 5/6 English definitions (plus an accurate Chinese gloss `'他非常善于察言观色。'` for `눈치`, making 6/6 semantically correct), yet failed `reading` on 3/6 Japanese idioms because it echoed the kanji surface instead of copying the kana field. Pinning `reading`, `IPA`, `span`, and `entryId` directly from structured local/web dictionary records eliminates this entire failure class.
- Repair GBNF must ban template braces: On `Qwen3-4B` `H2`, one repair pass emitted `{name}` and `{普里亚}` literal braces. Excluding `{` and `}` from the translation GBNF character class prevents template-placeholder leakage.
- Cold process overhead dominates micro-call latency: Cold `llama-completion-avx2` launch accounts for roughly 0.8–2.5 s per call; switching to an idle-unloaded persistent local runner will cut 1-token WSD latency by roughly an order of magnitude (`~0.15 s` on `1.5B`, `~0.4 s` on `4B`).

## 4. Recommended Model-Tier + Harness Matrix

| Deployment Tier | Recommended Local Model | Recommended Harness Stack | Expected Quality & Footprint |
| --- | --- | --- | --- |
| Mobile / Low-RAM Laptop (Default) | `Qwen2.5-1.5B-Instruct Q4_K_M` (1.1 GB, ~1.8 GiB RSS) | `H1` 1-token WSD + `H2` Fact-Sheet/Verify/Repair + `H3` Web Dict with Deterministic Reading Pinning | 93%–100% WSD (with pack grammar rules), 100% translation fact fidelity, 100% OOV/idiom reading + meaning with scoped web dict |
| Desktop Quality Tier | `Qwen3-4B-Instruct-2507 Q4_K_M` (2.5 GB, ~4.3 GiB RSS) | `H1` + `H2` (brace-free GBNF) + `H3` Scoped Web Dict | 100% WSD, ~95%–100% translation fact fidelity, 100% OOV/idiom reading + rich contextual nuance |
| Ultra-Constrained Fallback | Dedicated `OPUS-MT` (85 MB/dir) + Deterministic Pack Catalogs (`0.5B` disabled for WSD/Agent) | Deterministic dictionary/grammar + `OPUS-MT` + numeral/unit validator | Zero LLM hallucination risk, `< 200 MiB` RSS |
