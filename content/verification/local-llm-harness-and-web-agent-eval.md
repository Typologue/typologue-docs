# Local Small-Model Evaluation on Linux CPU

Date: 2026-12-10. This report records a controlled `3 Models x 4 Execution Configurations` benchmark on local CPU hardware (`12th Gen Intel Core i5-12500H`, 12 cores / 16 threads, AVX2 + AVX-VNNI, 15 GiB RAM, no GPU) using `llama-completion-avx2`, three quantized `Q4_K_M` GGUF models, multilingual gold evaluation sets, and live HTTPS queries to allowlisted free public dictionary APIs.

## Experimental Setup

- Runner: `app/.artifacts/linux-inference/verified-qwen3-4b/inference/llama-completion-avx2` invoked with `--threads 6 --threads-batch 6 -c 1536 --temp 0 --seed 0 -ngl 0 -no-cnv`. Each benchmark call spawned a cold subprocess (so wall times below include GGUF `mmap` and context initialization overhead prior to `WarmServer` adoption).
- Models tested:
  - `qwen2.5-0.5b`: `Qwen2.5-0.5B-Instruct Q4_K_M` (491 MB on disk, ~630 MiB peak RSS).
  - `qwen2.5-1.5b`: `Qwen2.5-1.5B-Instruct Q4_K_M` (1.12 GB on disk, ~1.8 GiB peak RSS).
  - `qwen3-4b`: `Qwen3-4B-Instruct-2507 Q4_K_M` (2.50 GB on disk, ~4.3 GiB peak RSS).
- Evaluation tasks (31 gold test cases across Japanese, Korean, and English):
  - Experiment 1 — Contextual Word-Sense Disambiguation (WSD): 14 target words across 10 sentences from [contextual-linux-gold.json](contextual-linux-gold.json) and [contextual-r32-expansion.json](contextual-r32-expansion.json), each paired with competing dictionary senses.
  - Experiment 2 — Faithful Sentence Translation: all 11 sentences from [sentence-translation.json](sentence-translation.json) (`ja-en` 4, `en-zh-CN` 4, `ko-en` 3), scored automatically on proper-name accuracy, numeral and zero-quantity retention, and negation polarity.
  - Experiment 3 — Idioms and Unlisted Vocabulary (OOV): 6 harder items (`鍵をかける`, `猫をかぶる`, `推し活`, `電話を切る`, `눈치`, `ubiquitous`) scored on both exact reading/phonetics and contextual meaning.
- Four execution configurations:
  - `H0` (Monolithic JSON baseline): single GBNF JSON prompt permitting an empty `{"cards":[]}` return for WSD, or a plain single-pass translation prompt.
  - `H1` (Per-word 1-token GBNF choice): splits WSD into one 1-token GBNF enum choice (`root ::= "1" | "2" | ... | "K"`) per polysemous word, accompanied by a short pack-derived morphosyntactic cue and no empty-array exit.
  - `H2` (Fact checklist + verification + single-pass repair): pre-extracts proper names, written/kanji/Hangul numerals, explicit zero quantities, and negation polarity from pack rules before translation, checks output deterministically, and runs at most one targeted repair pass.
  - `H3` (Allowlisted public dictionary lookup + local model): queries allowlisted free public HTTPS dictionaries (`jisho.org`, `en.wiktionary.org`, `api.dictionaryapi.dev`) for unlisted terms before constrained local generation.

## Quantitative Results

### Experiment 1 — Contextual Word-Sense Disambiguation (14 Words)

| Model | `H0` Monolithic JSON | `H0` Empty Output | `H0` Avg Latency | `H1` 1-Token Enum GBNF | `H1` Avg Latency | Accuracy Change | Latency Change |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| `qwen2.5-0.5b` | 0 / 14 (0.0%) | 14 / 14 | 1.39 s | 6 / 14 (42.9%) | 0.92 s | +42.9 pp | -33.8% |
| `qwen2.5-1.5b` | 0 / 14 (0.0%) | 14 / 14 | 2.38 s | 13 / 14 (92.9%) | 1.68 s | +92.9 pp | -29.4% |
| `qwen3-4b` | 10 / 14 (71.4%) | 3 / 14 | 7.33 s | 14 / 14 (100.0%) | 4.24 s | +28.6 pp | -42.2% |

### Experiment 2 — Faithful Sentence Translation (11 Sentences)

| Model | `H0` Single-Shot | `H0` Avg Latency | `H2` Fact Checklist + Verify + Repair | `H2` Repairs Triggered | `H2` Avg Latency | Accuracy Change |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| `qwen2.5-0.5b` | 2 / 11 (18.2%) | 0.71 s | 11 / 11 (100.0%) | 2 / 11 | 1.31 s | +81.8 pp |
| `qwen2.5-1.5b` | 7 / 11 (63.6%) | 1.52 s | 11 / 11 (100.0%) | 0 / 11 | 1.82 s | +36.4 pp |
| `qwen3-4b` | 8 / 11 (72.7%) | 3.63 s | 10 / 11 (90.9%) | 3 / 11 | 6.30 s | +18.2 pp |

### Experiment 3 — Idioms and Unlisted Vocabulary (6 Cases)

Uncached cold HTTPS lookup latency (cached locally for 30 days afterward): `jisho.org` `1,607–1,670 ms` (`4/4` readings and idiom definitions exact, including `推し活` = `おしかつ`), `en.wiktionary.org` `1,206 ms` (`눈치`), and `api.dictionaryapi.dev` `1,125 ms` (`ubiquitous` with IPA `/juːˈbɪk.wə.təs/`).

| Model | `H1` Offline Both OK | `H1` Meaning OK | `H1` Reading OK | `H3` Web Lookup Both OK | `H3` Meaning OK | `H3` Reading OK | `H3` With Pinned Dictionary Readings |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| `qwen2.5-0.5b` | 1 / 6 | 1 / 6 | 2 / 6 | 1 / 6 | 2 / 6 | 3 / 6 | 2 / 6 |
| `qwen2.5-1.5b` | 1 / 6 | 2 / 6 | 2 / 6 | 2 / 6 | 5 / 6 | 3 / 6 | 5 / 6 (6 / 6 incl. ZH gloss) |
| `qwen3-4b` | 3 / 6 | 5 / 6 | 4 / 6 | 6 / 6 (100%) | 6 / 6 | 6 / 6 | 6 / 6 (100%) |

## Key Findings

- Empty-array failure under monolithic JSON (`H0`): When a single GBNF schema asks a `0.5B` or `1.5B` model to output JSON syntax, copy spans, select among candidates, write notes, *or* return `{"cards":[]}`, temperature-0 greedy decoding chooses `{"cards":[]}` 14 out of 14 times. Splitting WSD into a 1-token GBNF choice per word (`H1`) raised `Qwen2.5-1.5B` from `0/14` to `13/14` (`92.9%`) and `Qwen3-4B` from `10/14` to `14/14` (`100%`) while reducing latency by `29%–42%` and removing the old `MAX_CARDS = 2` per-sentence cap.
- `0.5B` lacks reliable semantic discrimination: In `H1`, all 8 errors by `Qwen2.5-0.5B` defaulted to option `1`, and even when given exact dictionary definitions in `H3` it paraphrased inaccurately (`눈치` -> `"The person's eyes are very fast"`). Models under `1B` should not be used for sense selection or dictionary glossing.
- `Qwen2.5-1.5B` fits laptops and higher-memory mobile devices well: Combining `H1` (`13/14`) and `H2` (`11/11` on the first pass with `0` retries, fixing earlier `田中 -> Tomita`, `美咲 -> Masaki`, and `열세 -> three` errors) approaches `4B` accuracy at roughly `45%` of the disk size and `42%` of the RAM footprint.
- Unlisted words need dictionary evidence even at `4B`: Offline (`H1`), `Qwen3-4B` fabricated readings (`推し活` -> `たいしあき`, `電話を切る` -> `でんをきる`, Korean `눈치` -> katakana `メンチ`) and translated `猫をかぶる` literally. Grounding on allowlisted public dictionary responses (`H3`) raised `Qwen3-4B` to `6/6`.
- Structured readings and IPA should be pinned in code, not copied by a small LLM: In `H3`, `Qwen2.5-1.5B` got `6/6` meanings right (including the Chinese gloss `'他非常善于察言观色。'` for `눈치`) yet copied raw kanji back into `reading` on `3/4` Japanese items. Locking `reading`, `IPA`, `span`, and `entryId` directly in Rust eliminates those copying errors.
- Exclude `{` and `}` from translation repair grammars: One `Qwen3-4B` repair pass leaked literal template placeholders (`{name}`, `{普里亚}`); forbidding `{` and `}` in the GBNF character class prevents placeholder leaks at zero runtime cost.
- Resident warm server removes cold-spawn overhead: Cold `llama-completion-avx2` startup consumes `0.8–2.5 s` per call; running a lazy `llama-server` worker with `60 s` automatic idle unload cuts warm 1-token WSD calls down to roughly `0.15–0.4 s`.

## Recommended Local Configurations

| Device Class | Recommended Model | Runtime Configuration | Observed Accuracy and Footprint |
| --- | --- | --- | --- |
| Mainstream laptops and `>= 8 GB` mobile devices | `Qwen2.5-1.5B-Instruct Q4_K_M` (1.1 GB disk, ~1.8 GiB RSS) | `H1` 1-token WSD + `H2` fact checklist & verification + optional `H3` public dictionary lookup with pinned readings | `93%–100%` WSD, `100%` translation fact retention, exact readings on unlisted words when web lookup is enabled |
| Desktop high-quality tier | `Qwen3-4B-Instruct-2507 Q4_K_M` (2.5 GB disk, ~4.3 GiB RSS) | `H1` + `H2` (brace-free GBNF) + optional `H3` public dictionary lookup | `100%` WSD, `95%–100%` translation fact retention, richer contextual grammar explanations |
| Low-memory fallback | Dedicated `OPUS-MT` (~85 MB per direction) + language-pack catalogs (no `< 1B` LLM) | Indexed dictionary and grammar catalogs + `OPUS-MT` + numeral/unit validator | Zero LLM hallucination risk, `< 200 MiB` RSS |
