import time
import config
from agent_modules import MonitorAgent, ReasonerAgent, ExecutorAgent


def main():
    print("=" * 50)
    print("Auto-Quant-Infra-Agent 已启动")
    print("正在监控 MT5 与跨云端网络节点...")
    print("=" * 50)

    monitor = MonitorAgent()
    reasoner = ReasonerAgent()
    executor = ExecutorAgent()

    while True:
        try:
            # 1. 感知层获取状态
            system_status = monitor.get_system_status()

            if system_status["status"] == "ERROR":
                print(f"\n[ALERT] 监测到环境异常! 详情: {system_status['details']}")

                # 2. 推理层分析错误
                action_code = reasoner.analyze_error(system_status['details'])

                # 3. 执行层进行修复
                executor.execute_action(action_code)

                print("[系统] 修复流程执行完毕，等待下一次巡检...")
                # 修复后多等一会，避免频繁重启
                time.sleep(30)
            else:
                # 状态正常，静默运行
                pass

        except KeyboardInterrupt:
            print("\n[系统] Agent 运行结束。")
            break
        except Exception as e:
            print(f"[致命错误] 主循环发生异常: {e}")

        # 按配置的频率循环监控
        time.sleep(config.MONITOR_INTERVAL)


if __name__ == "__main__":
    main()
