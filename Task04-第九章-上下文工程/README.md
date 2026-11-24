# Task04 · 第九章 上下文工程

- [学习笔记](./学习笔记.md)
- [五道课后题解答](./习题解答.md)
- [上下文质量评估示例](./context_quality_demo.py)
- [第九章配套视频入口](https://github.com/datawhalechina/hello-agents/blob/main/Extra-Chapter/Extra13-Hello-Agents视频课录制共创.md#-视频课程录制导航)

## 本机验证

环境为 Windows、Python 3.13.5、`hello-agents 0.2.9`。课程代码位于 Hello-Agents 仓库的 `code/chapter9`。

| 示例 | 验证结果 |
| --- | --- |
| `01_context_builder_basic.py` | 实际调用 ModelScope，核对角色、任务、历史和输出约束进入请求。 |
| `02_context_builder_with_agent.py` | 实际调用两轮，验证字符串返回值兼容处理。 |
| `03_note_tool_operations.py` | 在临时目录运行创建、读取、更新、搜索与摘要流程。 |
| `04_note_tool_integration.py` | 实际调用两轮，确认第一轮保存的 `85%` 测试覆盖率出现在第二轮的 `[State]`。 |
| `05_terminal_tool_examples.py` | 单独验证了 Windows 下列目录和工作区外导航检查。完整脚本依赖 Unix 命令，当前检出也缺少 `logs/app.log` 样例。 |
| `06_three_day_workflow.py` | 用固定的模型响应运行完整工作流，实际调用本地工具，并核对笔记跨会话恢复和 JSON 报告。 |

在有 `hello-agents 0.2.9` 的 Python 环境中，进入本目录运行 `python context_quality_demo.py`。对照组的相关性为 `1.0`、完整性为 `1.0`。换入一条无关证据后，分别降到 `0.5` 和 `0.8`，报告指出缺失的事实。评估脚本不调用模型 API。
