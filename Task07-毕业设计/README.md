# Task07 · 第十六章 毕业设计（StudyReviewAgent）

- [毕业设计项目说明（PR 规范目录）](./enderealP1g-StudyReviewAgent/README.md)
- [核心实现代码 study_review_agent.py](./enderealP1g-StudyReviewAgent/study_review_agent.py)
- [实测生成的学习复盘报告](./enderealP1g-StudyReviewAgent/sample_review_report.md)
- [依赖清单](./enderealP1g-StudyReviewAgent/requirements.txt) / [环境变量模板](./enderealP1g-StudyReviewAgent/.env.example)

## 设计思路概览

毕业设计主题为 **智能学习与技术周报复盘助手（`enderealP1g-StudyReviewAgent`）**，整合本学习营核心模块：
1. **自定义 Tool（`RepoScannerTool`）**：跨平台扫描本地学习/项目仓库的阶段目录、Markdown 章节结构、代码文件与 Git 提交记录。
2. **上下文工程（`ContextBuilder`）**：通过 `ContextPacket` 与 GSSC 预算控制在 3600 token 内组装仓库状态、Git 证据与历史复盘摘要。
3. **三智能体 + Reflection 反思流水线**：`AnalyzerAgent`（产出盘点） → `ReviewerAgent`（对照原始仓库证据核查遗漏与薄弱环节） → `PlannerAgent`（生成可量化验收的下阶段进阶计划）。
4. **结构化笔记持久化（`NoteTool`）**：自动归档每次复盘结论，供后续周期增量对照。

## 本机验证

环境为 Windows、Python 3.13.5、`hello-agents 0.2.9`，实测使用 ModelScope `Qwen/Qwen3.5-27B` 对本打卡仓库 `hello-agents-learningHub` 运行全流程。

| 检查项 | 验证结果 |
| --- | --- |
| 离线冒烟测试（`--dry-run`） | 扫描识别 8 个阶段目录与 9 条 Git 提交，正常组装 `ContextBuilder` `[State]`/`[Evidence]` 区段并完成 `NoteTool` 写入，输出 1334 字校验报告。 |
| 完整三智能体实测 | 串联调用 `AnalyzerAgent`、`ReviewerAgent`（Reflection）与 `PlannerAgent`，自动创建 `NoteTool` 复盘结论笔记，导出 8221 字结构化报告至 [sample_review_report.md](./enderealP1g-StudyReviewAgent/sample_review_report.md)。 |

## 向官方仓库提交 PR 指南

`enderealP1g-StudyReviewAgent/` 已按 `datawhalechina/hello-agents` 的 `Co-creation-projects` 目录规范整理，如需向官方提 PR：

```bash
# 1. Fork https://github.com/datawhalechina/hello-agents 后克隆你的 Fork
git clone https://github.com/enderealP1g/hello-agents.git
cd hello-agents
git checkout -b feat/enderealP1g-StudyReviewAgent

# 2. 复制毕业设计目录到 Co-creation-projects/
cp -r /path/to/hello-agents-learningHub/Task07-毕业设计/enderealP1g-StudyReviewAgent Co-creation-projects/

# 3. 提交并推送，在 GitHub 发起 Pull Request
git add Co-creation-projects/enderealP1g-StudyReviewAgent
git commit -m "feat: add enderealP1g-StudyReviewAgent graduation project"
git push origin feat/enderealP1g-StudyReviewAgent
```
