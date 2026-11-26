#!/usr/bin/env python3
"""天气查询 MCP 服务器"""

from datetime import datetime
import json
from typing import Any, Dict

import requests
from hello_agents.protocols import MCPServer

weather_server = MCPServer(
    name="weather-server",
    description="真实天气查询服务（基于 wttr.in）",
)

CITY_MAP = {
    "北京": "Beijing",
    "上海": "Shanghai",
    "广州": "Guangzhou",
    "深圳": "Shenzhen",
    "杭州": "Hangzhou",
    "成都": "Chengdu",
    "重庆": "Chongqing",
    "武汉": "Wuhan",
    "西安": "Xi'an",
    "南京": "Nanjing",
    "天津": "Tianjin",
    "苏州": "Suzhou",
}


def get_weather_data(city: str) -> Dict[str, Any]:
    """从 wttr.in 获取指定城市的实时天气数据。"""
    city_en = CITY_MAP.get(city, city)
    url = f"https://wttr.in/{city_en}?format=j1"
    response = requests.get(url, timeout=15)
    response.raise_for_status()
    data = response.json()
    current = data["current_condition"][0]

    return {
        "city": city,
        "temperature": float(current["temp_C"]),
        "feels_like": float(current["FeelsLikeC"]),
        "humidity": int(current["humidity"]),
        "condition": current["weatherDesc"][0]["value"],
        "wind_speed": round(float(current["windspeedKmph"]) / 3.6, 1),
        "visibility": float(current["visibility"]),
        "timestamp": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
    }


def get_weather(city: str) -> str:
    """获取指定城市的当前天气（支持中文城市名或英文城市名）。"""
    try:
        weather_data = get_weather_data(city)
        return json.dumps(weather_data, ensure_ascii=False, indent=2)
    except Exception as exc:
        return json.dumps({"error": str(exc), "city": city}, ensure_ascii=False)


def list_supported_cities() -> str:
    """列出内置映射支持的中文城市列表。"""
    result = {"cities": list(CITY_MAP.keys()), "count": len(CITY_MAP)}
    return json.dumps(result, ensure_ascii=False, indent=2)


def get_server_info() -> str:
    """获取天气 MCP 服务器元信息与工具清单。"""
    info = {
        "name": "Weather MCP Server",
        "version": "1.0.0",
        "tools": ["get_weather", "list_supported_cities", "get_server_info"],
    }
    return json.dumps(info, ensure_ascii=False, indent=2)


weather_server.add_tool(get_weather)
weather_server.add_tool(list_supported_cities)
weather_server.add_tool(get_server_info)


if __name__ == "__main__":
    weather_server.run()
