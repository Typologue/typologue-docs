# Linux 上的第 2 阶段离线词典查询

在这台 Linux 主机上，全部 3,096 次热态词典请求以及初始化后的 6 次首次查询均达到了 5 ms 的目标。热态观测到的最大耗时为 0.896 ms。[第 2 阶段路线图](../design/product/roadmap.md#phase-2-public-rss-ingestion-morphological-pipeline-and-offline-sqlite-lexicons)

## 测试环境

2026 年 12 月 7 日的运行使用了 Debian 13.8 x86-64、Linux 6.9.10、glibc 2.41、Intel Core i5-12500H 处理器以及约 15.4 GiB 可见内存。调试版 Typologue 守护进程报告的版本为 0.1.4，提交为 `72d304d`（工作区存在未提交改动），Rust 版本为 1.100.1。其 SHA-256 为 `3fe97224ae0ca5138074a7bd5c835362729dcd9b63b4e5e2bb02f153203daf50`。测试框架使用 Python 3.15.1，并为每个进程创建全新的临时配置文件。守护进程报告推理不可用，并以离线方式响应查询。[守护进程绑定](../design/architecture/engine-protocol.md#11-draft-daemon-process-binding)

| 修订版 9 语言包 | 已索引词义行数 | `dictionary.sqlite3` 的 SHA-256 |
| --- | ---: | --- |
| `typologue-starter` | 107,668 | `35a36450d54a9e243217704650806bbebc1a5c0b471ec84b9b55e3e62a23cb82` |
| `typologue-expanded` | 2,402,588 | `cb6aa07eb26bbb73dbfd0f9b3c6362133a06678dbeaa65c6e0e00e4b78945384` |

## 测试结果

每次采样覆盖一次串行 EngineBridge `lookup` 调用，从写入版本 1 的 NDJSON 请求开始，直到解码其响应为止。其中包含传输、地址解析、只读 SQLite 连接、查询准备以及结果序列化。进程保留了正常的操作系统文件缓存状态。这些数据仅适用于本次工作负载与该主机；桌面端渲染和移动设备不在本次测量范围内。查询实现（`typologue-app: src-tauri/src/lib.rs`）

| 语言包与词典来源 | 热态请求数 | 中位数（ms） | p95（ms） | p99（ms） | 最大值（ms） |
| --- | ---: | ---: | ---: | ---: | ---: |
| 基础版，全部 | 1,512 | 0.302 | 0.531 | 0.677 | 0.896 |
| 基础版，JMdict | 240 | 0.352 | 0.560 | 0.702 | 0.801 |
| 基础版，ECDICT | 528 | 0.250 | 0.462 | 0.555 | 0.584 |
| 基础版，KRDict | 504 | 0.393 | 0.560 | 0.704 | 0.896 |
| 基础版，Tomoshi | 240 | 0.348 | 0.502 | 0.661 | 0.804 |
| 扩展版，全部 | 1,584 | 0.345 | 0.493 | 0.620 | 0.853 |
| 扩展版，JMdict | 240 | 0.369 | 0.484 | 0.650 | 0.705 |
| 扩展版，ECDICT | 528 | 0.269 | 0.405 | 0.524 | 0.573 |
| 扩展版，KRDict | 576 | 0.440 | 0.527 | 0.682 | 0.853 |
| 扩展版，Tomoshi | 240 | 0.357 | 0.476 | 0.608 | 0.759 |

对于每种语言包，在三个全新进程中均紧接 `library` 之后发送首次查询请求。从启动到收到 `library` 响应耗时在基础版上为 5.539–5.697 秒，在扩展版上为 9.765–10.714 秒，其中包含语言包校验时间；这些耗时独立于索引查询之外。

| 全新进程中的首次查询 | 打包学习轨道 | 地址 `(sentence, unit)` | 已验证来源词义 | 基础版（ms） | 扩展版（ms） |
| --- | --- | --- | --- | ---: | ---: |
| `soseki-cat-opening` 中的 吾輩 | `ja-en` | `(0, 0)` | JMdict `1606640:1` | 1.694 | 1.834 |
| `voa-welcome` 中的 Meet | `en-zh-CN` | `(1, 4)` | ECDICT `meet:1` | 1.407 | 1.195 |
| `korean-library-dialogue` 中的 갑니다 | `ko-en` | `(2, 3)` | KRDict `27500:1` | 2.104 | 0.998 |

测试框架将守护进程返回的每一条出版方词典记录与对应的只读语言包查询结果进行比对验证，逐一核对有序来源 ID、词义 ID、词目、读音与释义。日语到简体中文条目来自 Tomoshi。三条韩语对照轨道使用 KRDict。[语言包与词典来源](../design/architecture/runtime-and-language-packs.md#portable-pack-format-1)

对于这两个数据库，使用守护进程内置的 SQLite 3.50.2 执行 `EXPLAIN QUERY PLAN` 后均返回以下步骤。该索引覆盖了三个等值约束条件以及 `rank, entry` 排序。词典 SQL（`typologue-app: src-tauri/src/review.rs`）

```text
SEARCH sense USING INDEX senses_lookup (target=? AND reference=? AND search=?)
SEARCH metadata USING PRIMARY KEY (source=? AND entry=?) LEFT-JOIN
SEARCH provenance USING PRIMARY KEY (source=?) LEFT-JOIN
SEARCH tag_set USING INTEGER PRIMARY KEY (rowid=?) LEFT-JOIN
```

## 复现步骤

构建调试版守护进程，并将 `PACK` 设为已编译的修订版 9 基础版或扩展版语言包的绝对路径，然后换用另一个语言包重复执行。语言包构建说明（`typologue-resources: README.md`）

```bash
cd app
cargo build --locked --manifest-path src-tauri/Cargo.toml --no-default-features \
  --features daemon-cli --bin typologue-daemon
profile="$(mktemp -d)"
env -u TYPOLOGUE_LLAMA_COMPLETION -u TYPOLOGUE_MODEL \
  src-tauri/target/debug/typologue-daemon --pack "$PACK" --data-dir "$profile"
```

1. 发送 `library` 请求，随后在每个进程中发送一次首次查询，并在上述三个地址之间轮换。这三篇课文均使用修订版 1。例如，按顺序发送下面两行内容，并在每次发送后等待对应的响应。
2. 对于热态采样，按语言包顺序遍历 `lessons.json`。以单元的小写文本为查询键，保留所有包含字母且索引查询返回非空结果的单元。使用对应目标语言的每一条轨道，并为每个不同的 `(trackId, search)` 组合选取其首次出现的地址。基础版共有 63 组组合，扩展版共有 66 组。按轨道统计的键数分别为：JMdict 10 个、Tomoshi 10 个、ECDICT 22 个，以及每种韩语对照语言下 KRDict 基础版 7 个或扩展版 8 个。
3. 对于每个全新进程，使用 Python `random.Random(4909 + run_index)` 打乱上述组合顺序，其中 `run_index` 从 0 开始。先执行一轮不计时的预热遍历，随后执行八轮计时遍历，每轮开始前均重新打乱顺序。使用 `time.perf_counter_ns()` 从紧接写入已编码命令前开始计时，到紧接读取并解码响应后结束计时。将每种语言包的三个进程样本汇总，并按最近秩（nearest-rank）方法计算百分位数。

```jsonl
{"version":1,"id":"1","request":{"operation":"library"}}
{"version":1,"id":"2","request":{"operation":"lookup","payload":{"selection":{"trackId":"ja-en","lessonId":"soseki-cat-opening","revision":1},"sentence":0,"unit":0}}}
```

## 0.1.5 候选版本与语言包修订版 31

优化后的 Linux 守护进程取自干净提交 `3c0198cb6be28cf3f7166457a643f6e97a198f9d` 对应的 Web 浏览器归档包，其 SHA-256 为 `bda92b9f435bc9f429ae7d125a9bd4e2d127488453c81e8c71320f0efc795ffd`。测量在同款 Intel Core i5-12500H 主机、Debian glibc 2.41 及本地 NDJSON 端点下进行，当时主机上仍在运行候选版本打包任务。基础版包含 109,672 行已索引词义，扩展版包含 2,606,646 行。测试框架为每个已索引拼写形式与对照轨道保留首次出现的内置课文地址，随后针对每种语言包运行三个全新进程，每个进程执行一轮预热遍历和八轮正式测量遍历。每一个不同地址均至少返回了一个存在于已安装词典中的来源与词义标识。[候选版本交接](../HANDOFF.md#build-checkpoint)

| 语言包修订版 31 | 热态调用次数 | 中位数（ms） | p95（ms） | p99（ms） | 最大值（ms） | 超过 5 ms 次数 |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| 基础版 | 4,200 | 1.003 | 1.572 | 3.196 | 8.216 | 2 |
| 扩展版 | 4,272 | 0.502 | 1.139 | 1.710 | 3.456 | 0 |

紧接 `library` 之后的首次查询耗时在基础版上为 1.267 至 2.014 ms，在扩展版上为 0.750 至 1.776 ms。从启动到完成 `library` 响应在基础版上耗时 1.437 至 1.796 秒，在扩展版上耗时 1.371 至 3.566 秒。两种语言包的实测热态 p99 均保持在 5 ms 以内，但基础版有 2 次请求超出了该上限。下一轮验收测试需要在具有代表性的目标主机和设备上重复测量，并涵盖实际打字输入与原生界面显示计时。

## r33 定向索引查询

RC3 之后的 Linux 调试版守护进程在仅启用回环网络命名空间的离线环境中运行，并加载了真实的 r33 基础版和扩展版语言包。测试导入了六个简短用例，并在每次请求中均断言返回匹配的出版方词义。这些用例涵盖日语“电话”与“面包”读音、韩语“购买”动词及独立“事故”名词，以及带已出版屈折变化的英语“预订”与“移动”动词。每种语言包按打乱后的用例顺序各执行 10 轮预热和 150 轮正式测量。

| 语言包 | 热态请求数 | 中位数（ms） | p99（ms） | 最大值（ms） |
| --- | ---: | ---: | ---: | ---: |
| 基础版 r33 | 900 | 1.082 | 2.227 | 3.234 |
| 扩展版 r33 | 900 | 1.066 | 2.090 | 2.332 |

在这台主机上，所有实测请求耗时均在 5 ms 以内。在具有代表性的原生桌面端与移动端目标设备上的更广泛发布评估尚待开展。

## RC6 与 r33 扩大范围索引查询

取自干净 RC6 提交 `e56226b2694ff4081ac41d1d8b00bde6d4675263` 的优化版 Web 浏览器归档守护进程，在 Debian Intel Core i5-12500H 主机上通过本地 NDJSON 协议运行。采样器使用来自两个真实 r33 版本的内置课文，并在六条轨道中选取每一种已索引轨道与表层形式组合首次出现的位置。每个版本均在三个全新进程中运行，执行一轮预热遍历与八轮正式测量遍历。包含预热遍历及紧接 `library` 后的 6 次首次请求在内的全部 10,347 条响应，均包含匹配的出版方词义、词目、读音与释义。原始计时数据、运行脚本、语言包校验与归档溯源信息均位于 `app/.artifacts/pack-archives/r33/rc6-indexed-lookup/`。

| r33 版本 | 不同地址数 | 计时请求数 | 中位数（ms） | p95（ms） | p99（ms） | 最大值（ms） | 超过 5 ms 次数 |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 基础版 | 190 | 4,560 | 0.376 | 0.654 | 1.162 | 1.854 | 0 |
| 扩展版 | 193 | 4,632 | 0.391 | 0.661 | 1.186 | 1.970 | 0 |

6 次首次测量查询的耗时为 1.763–2.730 ms。从启动到完成 `library` 响应在基础版上耗时 0.983–1.016 秒，在扩展版上耗时 1.376–1.396 秒。本次测量覆盖了 Linux 主机上的守护进程查询性能，代表性设备与可见输入计时尚待测试。
