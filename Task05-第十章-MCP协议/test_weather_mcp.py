#!/usr/bin/env python3
"""天气 MCP 服务器客户端验证脚本"""

import asyncio
import json
import os
import sys

from hello_agents.protocols import MCPClient


async def test_weather_server() -> None:
    """通过 Stdio 启动 weather_mcp_server.py 并验证其工具列表与调用结果。"""
    server_script = os.path.join(os.path.dirname(__file__), "weather_mcp_server.py")
    client = MCPClient([sys.executable, server_script])

    async with client:
        tools = await client.list_tools()
        print(f"发现工具数: {len(tools)} -> {[t['name'] for t in tools]}")

        info = json.loads(await client.call_tool("get_server_info", {}))
        print(f"服务器: {info['name']} v{info['version']}")

        cities = json.loads(await client.call_tool("list_supported_cities", {}))
        print(f"支持城市: {cities['count']} 个")

        for city in ("北京", "深圳"):
            weather = json.loads(await client.call_tool("get_weather", {"city": city}))
            if "error" in weather:
                print(f"{city}天气查询返回错误: {weather['error']}")
            else:
                print(
                    f"{city}天气: {weather['temperature']}°C, "
                    f"湿度 {weather['humidity']}%, {weather['condition']}"
                )


if __name__ == "__main__":
    asyncio.run(test_weather_server())
