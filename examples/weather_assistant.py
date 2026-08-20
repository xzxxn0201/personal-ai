"""可运行的天气助手 demo —— 用 Claude API + Open-Meteo 天气 API。

用法：
    python examples/weather_assistant.py

依赖：
    - pip install anthropic
    - 设置 ANTHROPIC_API_KEY 环境变量

天气数据来自 Open-Meteo（https://open-meteo.com/），完全免费、无需注册、无需 Key，
因此整个 demo 只需一个 Anthropic Key 即可复现。
"""

import json
import urllib.parse
import urllib.request

import anthropic

client = anthropic.Anthropic()

SYSTEM_PROMPT = (
    "你是一个中文个人助手。用户询问天气时，务必调用 get_weather 工具"
    "查询真实数据，不要凭空编造。"
)

# 工具定义：名称 + 说明 + 输入格式
TOOLS = [
    {
        "name": "get_weather",
        "description": "查询某个城市的当前天气。当用户询问天气、气温、是否下雨、该穿什么时调用。",
        "input_schema": {
            "type": "object",
            "properties": {
                "city": {"type": "string", "description": "城市名，例如 北京 或 上海"},
            },
            "required": ["city"],
        },
    },
]

# WMO 天气代码 → 中文描述（Open-Meteo 使用 WMO 代码）
_WMO = {
    0: "晴", 1: "大致晴朗", 2: "多云", 3: "阴",
    45: "有雾", 48: "雾凇",
    51: "小毛毛雨", 53: "毛毛雨", 55: "大毛毛雨",
    61: "小雨", 63: "中雨", 65: "大雨",
    71: "小雪", 73: "中雪", 75: "大雪",
    80: "小阵雨", 81: "阵雨", 82: "强阵雨",
    95: "雷雨", 96: "雷雨伴冰雹", 99: "强雷雨伴冰雹",
}


def _get_json(url: str) -> dict:
    """用标准库发 GET 请求并解析 JSON，不引入额外依赖。"""
    with urllib.request.urlopen(url, timeout=10) as resp:
        return json.loads(resp.read().decode("utf-8"))


def _get_weather(city: str) -> str:
    """真实实现：城市名 → 经纬度 → 当前天气。"""
    # 1. 地名 → 经纬度（Open-Meteo 地理编码 API）
    geo = _get_json(
        "https://geocoding-api.open-meteo.com/v1/search?"
        + urllib.parse.urlencode({"name": city, "count": 1, "language": "zh"})
    )
    results = geo.get("results") or []
    if not results:
        return f"没有找到城市「{city}」，请换个名称再试。"
    loc = results[0]
    name = loc.get("name", city)
    lat, lon = loc["latitude"], loc["longitude"]

    # 2. 经纬度 → 当前天气（Open-Meteo 天气预报 API）
    w = _get_json(
        "https://api.open-meteo.com/v1/forecast?"
        + urllib.parse.urlencode({"latitude": lat, "longitude": lon, "current_weather": "true"})
    )
    cur = w.get("current_weather") or {}
    temp = cur.get("temperature")
    wind = cur.get("windspeed")
    desc = _WMO.get(cur.get("weathercode"), "未知")

    return f"{name}当前：{desc}，{temp}°C，风速 {wind} km/h"


def _run_tool(name: str, args: dict) -> str:
    """按工具名分发到真实实现。"""
    if name == "get_weather":
        return _get_weather(args.get("city", ""))
    return f"未知工具：{name}"


def main() -> None:
    print("天气助手已就绪。试试问「北京今天天气怎么样？」，输入「退出」结束。\n")
    messages = []

    while True:
        user_input = input("你：").strip()
        if user_input.lower() in ("退出", "exit", "quit"):
            break
        messages.append({"role": "user", "content": user_input})

        # 手动工具调用循环：直到模型不再要求调用工具为止
        while True:
            response = client.messages.create(
                model="claude-opus-4-8",
                max_tokens=16000,
                system=SYSTEM_PROMPT,
                tools=TOOLS,
                messages=messages,
            )
            if response.stop_reason != "tool_use":
                break  # 不再需要调用工具

            # 把助手这轮（含 tool_use 请求）追加进历史
            messages.append({"role": "assistant", "content": response.content})

            # 逐个执行工具，收集结果
            tool_results = []
            for block in response.content:
                if block.type == "tool_use":
                    result = _run_tool(block.name, block.input)
                    tool_results.append({
                        "type": "tool_result",
                        "tool_use_id": block.id,  # 必须回填对应 id
                        "content": result,
                    })

            # 工具结果作为 user 消息追加
            messages.append({"role": "user", "content": tool_results})

        # 提取最终回复
        reply = next((b.text for b in response.content if b.type == "text"), "")
        print(f"助手：{reply}\n")
        messages.append({"role": "assistant", "content": reply})


if __name__ == "__main__":
    main()
