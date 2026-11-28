# Task06 · 第十四章 自动化深度研究智能体

- [学习笔记](./学习笔记.md)
- [实测研究报告样例](./sample_report.md)
- [第十四章配套视频入口](https://github.com/datawhalechina/hello-agents/blob/main/Extra-Chapter/Extra13-Hello-Agents视频课录制共创.md#-视频课程录制导航)

## 本机验证

环境为 Windows、Python 3.13.5、`hello-agents 0.2.9`、Node.js `v24.16.0`、`Vite v6.4.1`，后端使用 ModelScope `Qwen/Qwen3.5-27B` 与 Tavily 搜索。课程代码位于 Hello-Agents 仓库的 `code/chapter14/helloagents-deepresearch`。

| 检查项 | 验证结果 |
| --- | --- |
| 后端依赖与服务启动 | 补充安装 `loguru` 与 `ddgs`；在 `backend/` 目录执行 `uvicorn main:app --app-dir src --env-file .env --host 0.0.0.0 --port 8000` 启动正常，`/healthz` 返回 `{"status":"ok"}`。 |
| 前端构建与开发服务 | 在 `frontend/` 执行 `npm install`、`npm run build`（`vue-tsc --noEmit && vite build`，783ms）均通过；`npm run dev` 在 `http://localhost:5174/` 正常响应 HTTP 200。 |
| `/research/stream` 端到端闭环 | 以 `Datawhale是一个什么样的组织？` 触发流式研究，共收到 `tool_call × 3`、`todo_list × 1`、`sources × 1`、`task_summary_chunk × 678`、`report_note × 1`、`final_report × 1`、`done × 1`，生成 2693 字结构化报告并落盘为 [sample_report.md](./sample_report.md)。 |
| `NoteTool` 持久化 | `backend/notes/` 目录生成并索引了规划笔记、任务笔记与最终 `conclusion` 报告笔记。 |

## 本地启动方式

1. 后端（在 `code/chapter14/helloagents-deepresearch/backend` 目录配置 `.env` 后执行）：
   ```powershell
   uvicorn main:app --app-dir src --env-file .env --host 0.0.0.0 --port 8000
   ```
2. 前端（在 `code/chapter14/helloagents-deepresearch/frontend` 目录执行）：
   ```powershell
   npm run dev
   ```
   浏览器访问 `http://localhost:5174` 即可发起深度研究并查看实时进度与来源引用。
