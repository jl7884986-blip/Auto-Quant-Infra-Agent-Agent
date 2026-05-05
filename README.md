# Auto-Quant-Infra-Agent: 跨云端交易基础设施自动化运维 Agent

## 简介 (Introduction)
本项目是一个基于长链推理的自动化运维 Agent，专为高频量化交易（如 XAUUSD 剥头皮策略）的底层云基础设施设计。它能够实现对云服务器集群、跨国网络穿透（Tailscale）、以及 MetaTrader 5 (MT5) 运行状态的 24/7 无人值守监控与逻辑自修复。

## 核心架构 (Architecture)
采用"感知-决策-执行"三层 Agent 协同架构：
1. **感知探针 (Monitor Agent)**: 实时侦测 Windows Server/WSL2 环境状态、Tailscale 组网连通性及 MT5 进程存活率。
2. **长链推理 (Reasoner Agent)**: 结合 LLM，自动分析系统日志与报错（如 WebRequest 限制、断线重连失败），定位故障节点。
3. **自动化执行 (Executor Agent)**: 自动生成并下发修复脚本，实现进程守护与网络秒级重连。

## 快速开始 (Quick Start)
```bash
pip install -r requirements.txt
# 修改 config.py 中的配置
python main.py
```

## 技术栈
- Python 3.10+
- OpenAI API (GPT-4-Turbo / 可替换为本地模型)
- psutil (进程监控)
- Tailscale (跨国组网)

## 项目结构
```
Trading-Infra-Agent/
├── README.md                 # 项目说明文档
├── main.py                   # 主程序入口
├── requirements.txt          # 依赖包
├── config.py                 # 配置文件
└── agent_modules/            # Agent 核心模块
    ├── __init__.py
    ├── monitor.py            # 感知模块：负责扫描网络和 MT5
    ├── reasoner.py           # 决策模块：调用 LLM 分析故障原因
    └── executor.py           # 执行模块：下发修复脚本 (WSL/Tailscale)
```

## License
MIT
