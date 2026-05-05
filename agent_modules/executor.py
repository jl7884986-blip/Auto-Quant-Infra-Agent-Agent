import subprocess
import config


class ExecutorAgent:
    def execute_action(self, action_code):
        """根据决策执行底层的系统修复脚本"""
        print(f"[Executor] 准备执行修复动作: {action_code}")

        if action_code == "RESTART_TAILSCALE":
            self._restart_tailscale()
        elif action_code == "RESTART_MT5":
            self._restart_mt5()
        elif action_code == "REBOOT_WSL":
            self._reboot_wsl()
        else:
            print("[Executor] 未知动作指令。")

    def _restart_tailscale(self):
        print("[Executor] 正在尝试重连 Tailscale...")
        # 示例命令，根据你实际 Windows/Linux 环境调整
        try:
            subprocess.run(["tailscale", "up"], check=True)
            print("[Executor] Tailscale 重连指令已发送。")
        except Exception as e:
            print(f"[Executor] Tailscale 修复失败: {e}")

    def _restart_mt5(self):
        print("[Executor] 正在尝试拉起 MT5 终端...")
        # 示例：启动 MT5 (需要填入你的实际路径)
        mt5_path = r"C:\Program Files\MetaTrader 5\terminal64.exe"
        try:
            subprocess.Popen([mt5_path])
            print("[Executor] MT5 进程已重新启动。")
        except Exception as e:
            print(f"[Executor] 启动 MT5 失败，请检查路径。")

    def _reboot_wsl(self):
        print("[Executor] 正在重启 WSL 子系统...")
        try:
            subprocess.run(["wsl", "--terminate", config.WSL_DISTRO_NAME], check=True)
            print("[Executor] WSL 实例已终止，等待按需唤醒。")
        except Exception as e:
            print(f"[Executor] WSL 重启指令失败: {e}")
