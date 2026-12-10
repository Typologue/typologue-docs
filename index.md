# Typologue 文档中心

欢迎查阅 Typologue 完整文档库。本站集中维护与当前软件一致的使用说明、技术实现文档、自顶向下的产品设计规范、界面线框图以及独立的变更日志与验证归档。

## 文档导航

- [使用说明](guide/README.md)：面向学习者的完整操作手册，配有 47 张最新 Web 与 Flutter 实机界面截图，覆盖无包冷启动、打字练习、日语宽容罗马音、专注模式、回顾复习、4 类外部离线资源导入、远端大模型路由、本地联网公开辞典与备份恢复。
- [技术实现文档](implementation/README.md)：面向开发者的技术路径、三仓解耦交付架构、Rust 单核引擎、外部离线资源与本地小 Agent Harness、远端大模型结构化输出以及核心工程取舍。
- [产品设计规范](design/README.md)：自顶向下组织的产品愿景与 PRD（`design/product/`）、系统架构与数据契约（`design/architecture/`）、核心学习与 AI 子系统（`design/subsystems/`）以及 72 组手机/宽屏线框图（`design/wireframes/`）。
- [开发进度矩阵](DEVELOPMENT_PROGRESS.md)、[交付交接记录](HANDOFF.md) 与 [验证报告归档](verification/local-llm-harness-and-web-agent-eval.md)：独立位于文档库顶层 `verification/` 与根目录，与纯产品设计规范解耦。
- [变更日志与历史设计归档](CHANGELOG.md)：集中记录版本里程碑、语言包演进历史与已废弃的历史设计，保持正文文档聚焦当前最终版本。

## 本地预览与构建静态网页

文档仓库内置 MkDocs Material 配置（`mkdocs.yml`）、自定义样式（`styles/extra.css`）与 GitHub Pages 自动部署流水线（`.github/workflows/pages.yml`）：

```bash
pip install -r requirements.txt
mkdocs serve          # 本地实时预览（http://127.0.0.1:8000）
mkdocs build -d site  # 生成静态 HTML 站点到 site/
```
