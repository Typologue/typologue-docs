# Phase 2 offline dictionary lookup on Linux

All 3,096 warm dictionary requests and six first lookups after initialization met the 5 ms target on this Linux host. The largest warm observation was 0.896 ms. [Phase 2 roadmap](../design/product/roadmap.md#phase-2-public-rss-ingestion-morphological-pipeline-and-offline-sqlite-lexicons)

## Setup

The December 7, 2026 run used Debian 13.8 x86-64, Linux 6.9.10, glibc 2.41, an Intel Core i5-12500H and about 15.4 GiB of visible RAM. The debug Typologue daemon reported version 0.1.4, commit `72d304d` with a dirty worktree, and Rust 1.100.1. Its SHA-256 was `3fe97224ae0ca5138074a7bd5c835362729dcd9b63b4e5e2bb02f153203daf50`. The harness used Python 3.15.1 and a fresh temporary profile for each process. The daemon reported inference unavailable and served the queries offline. [Daemon process binding](../design/architecture/engine-protocol.md#11-draft-daemon-process-binding)

| Revision-9 pack | Indexed sense rows | SHA-256 of `dictionary.sqlite3` |
| --- | ---: | --- |
| `typologue-starter` | 107,668 | `35a36450d54a9e243217704650806bbebc1a5c0b471ec84b9b55e3e62a23cb82` |
| `typologue-expanded` | 2,402,588 | `cb6aa07eb26bbb73dbfd0f9b3c6362133a06678dbeaa65c6e0e00e4b78945384` |

## Results

Each sample covers a serial EngineBridge `lookup` from writing the version-1 NDJSON request through decoding its reply. It includes transport, address resolution, the read-only SQLite connection, query preparation and result serialization. The process kept the normal OS file-cache state. These figures cover this workload and host. Desktop rendering and mobile devices were outside the measurement. Lookup implementation (`typologue-app: src-tauri/src/lib.rs`)

| Pack and source | Warm requests | Median, ms | p95, ms | p99, ms | Maximum, ms |
| --- | ---: | ---: | ---: | ---: | ---: |
| Starter, all | 1,512 | 0.302 | 0.531 | 0.677 | 0.896 |
| Starter, JMdict | 240 | 0.352 | 0.560 | 0.702 | 0.801 |
| Starter, ECDICT | 528 | 0.250 | 0.462 | 0.555 | 0.584 |
| Starter, KRDict | 504 | 0.393 | 0.560 | 0.704 | 0.896 |
| Starter, Tomoshi | 240 | 0.348 | 0.502 | 0.661 | 0.804 |
| Expanded, all | 1,584 | 0.345 | 0.493 | 0.620 | 0.853 |
| Expanded, JMdict | 240 | 0.369 | 0.484 | 0.650 | 0.705 |
| Expanded, ECDICT | 528 | 0.269 | 0.405 | 0.524 | 0.573 |
| Expanded, KRDict | 576 | 0.440 | 0.527 | 0.682 | 0.853 |
| Expanded, Tomoshi | 240 | 0.357 | 0.476 | 0.608 | 0.759 |

The first request followed `library` immediately on each of three fresh processes per pack. Boot through the `library` reply took 5.539–5.697 seconds for starter and 9.765–10.714 seconds for expanded, including pack verification. Those times are separate from indexed lookup.

| First lookup on a fresh process | Packaged track | Address `(sentence, unit)` | Attested source sense | Starter, ms | Expanded, ms |
| --- | --- | --- | --- | ---: | ---: |
| 吾輩 in `soseki-cat-opening` | `ja-en` | `(0, 0)` | JMdict `1606640:1` | 1.694 | 1.834 |
| Meet in `voa-welcome` | `en-zh-CN` | `(1, 4)` | ECDICT `meet:1` | 1.407 | 1.195 |
| 갑니다 in `korean-library-dialogue` | `ko-en` | `(2, 3)` | KRDict `27500:1` | 2.104 | 0.998 |

The harness verified every publisher dictionary row returned by the daemon against the corresponding read-only pack query, comparing ordered source IDs, sense IDs, headwords, readings and glosses. Japanese-to-Simplified-Chinese rows came from Tomoshi. The three Korean reference tracks used KRDict. [Pack and dictionary sources](../design/architecture/runtime-and-language-packs.md#portable-pack-format-1)

For both databases, `EXPLAIN QUERY PLAN` using the daemon's bundled SQLite 3.50.2 reported the following steps. The index covers the three equality constraints and the `rank, entry` ordering. Dictionary SQL (`typologue-app: src-tauri/src/review.rs`)

```text
SEARCH sense USING INDEX senses_lookup (target=? AND reference=? AND search=?)
SEARCH metadata USING PRIMARY KEY (source=? AND entry=?) LEFT-JOIN
SEARCH provenance USING PRIMARY KEY (source=?) LEFT-JOIN
SEARCH tag_set USING INTEGER PRIMARY KEY (rowid=?) LEFT-JOIN
```

## Reproduce

Build the debug daemon and set `PACK` to an absolute path for a compiled revision-9 starter or expanded pack. Repeat with the other pack. Pack build instructions (`typologue-resources: README.md`)

```bash
cd app
cargo build --locked --manifest-path src-tauri/Cargo.toml --no-default-features \
  --features daemon-cli --bin typologue-daemon
profile="$(mktemp -d)"
env -u TYPOLOGUE_LLAMA_COMPLETION -u TYPOLOGUE_MODEL \
  src-tauri/target/debug/typologue-daemon --pack "$PACK" --data-dir "$profile"
```

1. Send `library` and then one first lookup per process, rotating through the three addresses above. All three lessons use revision 1. For example, send the two lines below in order and await the matching reply after each.
2. For the warm sample, walk `lessons.json` in pack order. Keep each unit with a letter and a nonempty result from the indexed query, using the unit's lowercase text. Use every track for its target language and the first address for each distinct `(trackId, search)` pair. Starter has 63 pairs and expanded has 66. The track counts are 10 JMdict, 10 Tomoshi, 22 ECDICT, and 7 starter or 8 expanded KRDict keys per Korean reference language.
3. For each fresh process, shuffle the pairs with Python `random.Random(4909 + run_index)`, starting with run index 0. Run one untimed pass and then eight timed passes, shuffling before each. Measure with `time.perf_counter_ns()` from immediately before writing the already encoded command to immediately after reading and decoding the reply. Pool three processes for each pack and compute nearest-rank percentiles.

```jsonl
{"version":1,"id":"1","request":{"operation":"library"}}
{"version":1,"id":"2","request":{"operation":"lookup","payload":{"selection":{"trackId":"ja-en","lessonId":"soseki-cat-opening","revision":1},"sentence":0,"unit":0}}}
```

## 0.1.5 candidate with pack revision 31

The Web browser archive from clean commit `3c0198cb6be28cf3f7166457a643f6e97a198f9d` supplied the optimized Linux daemon. Its SHA-256 is `bda92b9f435bc9f429ae7d125a9bd4e2d127488453c81e8c71320f0efc795ffd`. The measurements used the same Intel Core i5-12500H host class, Debian glibc 2.41 and the local NDJSON endpoint. Candidate packaging was still running on the host. The starter had 109,672 indexed sense rows and the expanded pack had 2,606,646. The harness kept the first bundled lesson address for each indexed spelling and reference track, then ran three fresh processes per pack with one warm-up pass and eight measured passes. Every distinct address returned at least one source and sense identity present in the installed dictionary. [Candidate handoff](../HANDOFF.md#build-checkpoint)

| Pack revision 31 | Warm calls | Median, ms | p95, ms | p99, ms | Maximum, ms | Over 5 ms |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| Starter | 4,200 | 1.003 | 1.572 | 3.196 | 8.216 | 2 |
| Expanded | 4,272 | 0.502 | 1.139 | 1.710 | 3.456 | 0 |

The first lookups after `library` were 1.267 to 2.014 ms for starter and 0.750 to 1.776 ms for expanded. Boot through `library` took 1.437 to 1.796 seconds for starter and 1.371 to 3.566 seconds for expanded. The measured warm p99 stayed within 5 ms for both packs, and two starter requests exceeded that limit. The next acceptance run needs repeat measurements on representative target hosts and devices, including active typing and native display timing.

## Focused r33 indexed lookup

The post-RC3 Linux debug daemon ran offline in a loopback-only network namespace with the real starter and expanded r33 packs. It imported six short cases and asserted the publisher sense on every request. The cases covered Japanese phone and bread readings, the Korean purchase verb and standalone accident noun, and English reservation and movement verbs with published inflections. Each pack received ten warm-up rounds and 150 measured rounds, in shuffled case order.

| Pack | Warm requests | Median, ms | p99, ms | Maximum, ms |
| --- | ---: | ---: | ---: | ---: |
| Starter r33 | 900 | 1.082 | 2.227 | 3.234 |
| Expanded r33 | 900 | 1.066 | 2.090 | 2.332 |

Every measured request fell within 5 ms on this host. The wider release evaluation on representative native desktop and mobile targets remains open.

## Wider RC6 and r33 indexed lookup

The optimized Web browser archive daemon from clean RC6 `e56226b2694ff4081ac41d1d8b00bde6d4675263` ran through its local NDJSON protocol on the Debian Intel Core i5-12500H host. The sampler used bundled lessons from both genuine r33 editions and selected the first occurrence of every indexed track and surface combination across six tracks. Each edition ran in three fresh processes, with one warm pass and eight measured passes. All 10,347 replies, including warm passes and six first requests after `library`, contained a matching publisher sense, headword, reading and gloss. Raw timings, runner, pack checks and archive provenance are in `app/.artifacts/pack-archives/r33/rc6-indexed-lookup/`.

| r33 edition | Distinct addresses | Timed requests | Median, ms | p95, ms | p99, ms | Maximum, ms | Over 5 ms |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Starter | 190 | 4,560 | 0.376 | 0.654 | 1.162 | 1.854 | 0 |
| Expanded | 193 | 4,632 | 0.391 | 0.661 | 1.186 | 1.970 | 0 |

The six first measured lookups took 1.763–2.730 ms. Startup through `library` took 0.983–1.016 seconds for starter and 1.376–1.396 seconds for expanded. This measures daemon lookup on the Linux host. Representative devices and visible input timing remain open.
