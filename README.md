# Typologue 文档中心

本仓库集中维护 Typologue 的全部对外项目文档与最新实机 UI 截图资产，并内置 MkDocs Material 静态站点配置与 GitHub Pages 自动部署工作流。

- [使用说明（图文操作指南）](content/guide/README.md)：面向学习者的端到端上手手册，结合 47 张最新 Web / Flutter 实机截图串联无包冷启动、打字练习、日语宽容输入、专注模式、长文分段、回顾与收藏、自定义导入、外部离线资源、远端大模型路由、本地联网公开辞典与备份恢复。
- [实现文档（技术方案与工程取舍）](content/implementation/README.md)：记录三仓解耦交付架构、Rust 单核引擎、SQLite 持久化、日语宽容罗马音匹配、外部离线资源与本地语言小 Agent Harness、远端大模型结构化输出以及核心工程取舍与实测验证指标。
- [产品设计规范](content/design/README.md)：自顶向下组织的 `design/product/`（产品愿景、命名、竞品与路线图）、`design/architecture/`（技术选型、领域模型、存储、引擎协议、文案词条契约与运行时/语言包格式）、`design/subsystems/`（分段学习、知识图谱、本地解读、本地 Agent Harness、远端大模型路由）以及 `design/wireframes/`（72 组线框图规范）。
- 验证报告与项目进度：独立存放于 [`content/verification/`](content/verification/)、[开发进度矩阵](content/DEVELOPMENT_PROGRESS.md) 与 [交付交接记录](content/HANDOFF.md)，不混入纯设计规范目录。
- [变更日志与历史归档](content/CHANGELOG.md)：汇总历史版本里程碑、语言包修订记录与已废弃的早期设计（如内置 `starter` 语言包方案）。
- 实机 UI 截图目录 [`content/screenshots/`](content/screenshots/)：由 `app` 仓库 `scripts/capture_docs_screenshots.py` 自动采集并原地覆写维护的 47 张最新规范化界面截图。

## 本地预览与静态网页构建

```bash
pip install -r requirements.txt
mkdocs serve          # 本地实时预览
mkdocs build -d site  # 构建静态 HTML 到 site/
```

推送到 `main` 或 `draft` 分支时，`.github/workflows/pages.yml` 会自动构建并发布到 GitHub Pages。
