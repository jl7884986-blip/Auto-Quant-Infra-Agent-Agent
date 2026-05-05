import psutil
import subprocess
import platform
import config


class MonitorAgent:
    def __init__(self):
        self.os_type = platform.system()

    def check_mt5_status(self):
        """扫描 MT5 进程是否存活"""
        for proc in psutil.process_iter(['name']):
            if proc.info['name'] == config.MT5_PROCESS_NAME:
                return True, "MT5 is running smoothly."
        return False, "MT5 process not found. Possible crash."

    def check_network_tailscale(self):
        """测试 Tailscale 节点连通性"""
        param = '-n' if self.os_type.lower() == 'windows' else '-c'
        command = ['ping', param, '1', config.TAILSCALE_TARGET_IP]

        try:
            result = subprocess.run(command, stdout=subprocess.PIPE, stderr=subprocess.PIPE, text=True)
            if result.returncode == 0:
                return True, "Tailscale network is connected."
            else:
                return False, f"Tailscale Ping failed to {config.TAILSCALE_TARGET_IP}."
        except Exception as e:
            return False, f"Ping command exception: {str(e)}"

    def get_system_status(self):
        """聚合系统状态"""
        mt5_ok, mt5_msg = self.check_mt5_status()
        net_ok, net_msg = self.check_network_tailscale()

        status = {
            "status": "HEALTHY" if (mt5_ok and net_ok) else "ERROR",
            "details": f"{mt5_msg} | {net_msg}"
        }
        return status
