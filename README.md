# 构建个人AI：用 Claude API 打造你的个人助手

一个**可复现**的教程，带你从零开始，用 Claude API 构建一个属于你自己的 AI 助手。

从"一行代码都不会跑"到拥有一个能**多轮对话、流式输出、调用工具**的个人助手，每一步都附带可直接复制运行的代码，并锁定版本，保证你在任何一台新机器上都能重现结果。

## 你将构建什么

| 阶段 | 能力 | 对应文档 |
|---|---|---|
| 起步 | 单轮对话 | [02-第一个助手](docs/02-第一个助手.md) |
| 进阶 | 记住上下文 + 设定人设 | [03-多轮对话与系统提示](docs/03-多轮对话与系统提示.md) |
| 体验 | 打字机式流式输出 | [04-流式输出](docs/04-流式输出.md) |
| 扩展 | 调用工具（联网、查天气…） | [05-让助手使用工具](docs/05-让助手使用工具.md) |
| 优化 | 省钱、更快、更稳 | [06-成本优化与提示缓存](docs/06-成本优化与提示缓存.md) |

> 🚀 想直接跑一个**能查真实天气**的助手？见 [examples/weather_assistant.py](examples/weather_assistant.py)（天气数据来自免费的 Open-Meteo，无需额外 Key）。

## 快速开始

```bash
# 1. 安装 Python 3.10+ 与官方 SDK
pip install anthropic

# 2. 配置 API Key（Windows 用 setx）
export ANTHROPIC_API_KEY="sk-ant-..."

# 3. 运行第一个助手
python docs/02-第一个助手.md   # 或把示例代码拷到 .py 文件里运行
```

> 详细的环境准备见 [01-环境准备](docs/01-环境准备.md)。

## 技术栈

- **语言**：Python 3.10+（示例代码默认用 Python，可换成 TypeScript/Go 等，官方 SDK 均支持）
- **SDK**：[`anthropic`](https://github.com/anthropics/anthropic-sdk-python)（官方 Python SDK）
- **模型**：`claude-opus-4-8`（默认，最强大；成本敏感可用 `claude-sonnet-5`，简单任务可用 `claude-haiku-4-5`）

## 目录结构

```
personal-ai/
├── README.md                     # 本文件：总览与快速开始
├── examples/
│   └── weather_assistant.py      # 可运行的天气助手 demo（真实天气数据）
└── docs/
    ├── 01-环境准备.md            # 获取 API Key、安装 SDK、配置环境变量
    ├── 02-第一个助手.md          # 最小可运行的单轮对话
    ├── 03-多轮对话与系统提示.md  # 对话历史 + 人设系统提示
    ├── 04-流式输出.md            # streaming，打字机式输出
    ├── 05-让助手使用工具.md      # Tool Use，让助手调用外部工具
    ├── 06-成本优化与提示缓存.md  # 提示缓存、effort、模型选型
    └── 07-复现清单.md            # 锁定版本、环境记录、验证步骤
```

## 可复现性说明

本教程的"可复现价值"体现在三层：

1. **版本锁定**：SDK、Python、模型 ID 全部明确到具体版本（见 [07-复现清单](docs/07-复现清单.md)）。
2. **最小依赖**：只用一个官方 SDK，无框架魔改，任何环境都能跑通。
3. **逐条验证**：每篇文档末尾都给出"预期输出"，照着跑就能确认自己没跑偏。

## 常见问题

- **API Key 怎么申请？** 见 [01-环境准备](docs/01-环境准备.md)。
- **报 401 / AuthenticationError？** 通常是 `ANTHROPIC_API_KEY` 没设对，检查环境变量。
- **想省钱？** 看 [06-成本优化与提示缓存](docs/06-成本优化与提示缓存.md)。

## License

MIT — 欢迎 fork、修改、分享。
