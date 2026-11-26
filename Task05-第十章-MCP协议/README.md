# Task05 · 第十章 MCP 协议（10.1 / 10.2 / 10.5）

- [学习笔记](./学习笔记.md)
- [五道课后题解答](./习题解答.md)
- [第一个 MCP Server（天气查询服务）](./weather_mcp_server.py)
- [MCP 客户端验证脚本](./test_weather_mcp.py)
- [第十章配套视频入口](https://github.com/datawhalechina/hello-agents/blob/main/Extra-Chapter/Extra13-Hello-Agents视频课录制共创.md#-视频课程录制导航)

## 本机验证

环境为 Windows、Python 3.13.5、`hello-agents 0.2.9`、`fastmcp 2.14.7`、Node.js `v24.16.0`。课程代码位于 Hello-Agents 仓库的 `code/chapter10`。

| 示例 | 验证结果 |
| --- | --- |
| `01_TestConnect.py` | 内存传输调用内置 `add(10, 20)` 返回 `30.0`；ANP 注册与发现 `calculator` 正常；`A2ATool` 创建成功。 |
| `03_GitHubMCP.py` | 通过 `npx -y @modelcontextprotocol/server-github` 自动加载只读 Token，发现 26 个工具并成功调用 `search_repositories`。 |
| `14_test_weather_server.py` | 前置虚拟环境 `Scripts` 到 `PATH` 后运行通过，测得 `Weather MCP Server v1.0.0`（12 个预设城市）及北京/深圳实时天气。 |
| `14_weather_agent.py demo` | 展开注册 `mcp_get_weather` 等 3 个子工具到 `SimpleAgent`，实际调用 ModelScope 生成北京实时天气报告。 |
| `test_weather_mcp.py` | 使用 `sys.executable` 通过 Stdio 连接本目录下的 [weather_mcp_server.py](./weather_mcp_server.py)，列出 3 个工具并完成 `get_server_info`、`list_supported_cities` 与北京/深圳 `get_weather` 实测。 |

在装有 `hello-agents 0.2.9` 与 `fastmcp>=2.0.0,<3.0.0` 的 Python 环境中，进入本目录执行 `python test_weather_mcp.py` 即可复现第一个 MCP Server 的本地通信与工具调用。
