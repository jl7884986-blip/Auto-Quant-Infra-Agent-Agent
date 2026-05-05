import config
from openai import OpenAI


class ReasonerAgent:
    def __init__(self):
        # 实际使用中请填入真实的 API Key 或接入你本地调用的模型（如 Manus 的接口）
        self.client = OpenAI(api_key=config.OPENAI_API_KEY)

    def analyze_error(self, error_details):
        """
        利用大模型进行长链推理，判断故障根本原因并决定采取何种执行策略。
        """
        print(f"[Reasoner] 分析异常报告: {error_details}")

        # 为了演示，这里做基于规则的模拟推理。
        # 实际可以放开 LLM 调用，让大模型输出 JSON 格式的执行指令
        if "Tailscale Ping failed" in error_details:
            decision = "RESTART_TAILSCALE"
            reason = "网络连通性测试失败，判定为虚拟局域网断开，需要重启 Tailscale 服务。"
        elif "MT5 process not found" in error_details:
            decision = "RESTART_MT5"
            reason = "未检测到终端进程，判定为 EA 崩溃或内存溢出导致程序退出，需要重新拉起 MT5。"
        else:
            decision = "REBOOT_WSL"
            reason = "未知底层系统错误，执行 WSL 环境重启。"

        print(f"[Reasoner] 推理决策: {decision} - 原因: {reason}")
        return decision
