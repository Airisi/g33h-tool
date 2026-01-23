# services/libcmx_service.py
from services.ssh_service import SSHService
import re

class LibCMXService:
    """
    LibCMXService
    ----------------
    基于 SSHService 封装 demo-libcmx 命令：
    - 获取 SDK 版本
    - 扫描设备板卡
    - 读取板卡插槽信息
    - 其他基础命令封装
    """

    def __init__(self, ssh: SSHService):
        self.ssh = ssh

    # ---------------- 核心命令 ----------------
    def get_version(self) -> str:
        """
        获取 demo-libcmx 版本信息
        返回主版本.次版本，例如 2.46
        """
        out, _ = self.ssh.execute("demo-libcmx -v")
        match = re.search(r"libcmx version:\s*(\S+)", out)
        if match:
            hex_ver_str = match.group(1)  # 例如 '0x022e'
            try:
                ver_int = int(hex_ver_str, 16)
                major = (ver_int >> 8) & 0xFF
                minor = ver_int & 0xFF
                return f"{major}.{minor}"
            except Exception:
                return hex_ver_str  # 转换失败则原样返回
        return out.strip()

    def scan_modules(self) -> list[dict]:
        """
        扫描设备板卡信息

        @return:
            [
                {
                    "slot": str,
                    "type": str,
                    "resource": str
                },
                ...
            ]
        """
        out, _ = self.ssh.execute("demo-libcmx -S")
        modules = []

        # 以“板卡槽号:”分块
        blocks = re.split(r"板卡槽号:", out)

        for blk in blocks[1:]:
            blk = blk.strip()
            m = {}

            # 槽号
            slot_match = re.match(r"(\S+)", blk)
            if not slot_match:
                continue
            slot = slot_match.group(1)
            m["slot"] = slot

            # 板卡类型（Z 固定为主板）
            type_match = re.search(r"板卡类型:(\S+)", blk)
            if slot == "Z":
                m["type"] = "主板"
            elif type_match:
                m["type"] = type_match.group(1)
            else:
                m["type"] = "未知"

            # 资源字符串
            res_match = re.search(r"板卡资源:(.*)", blk)
            if res_match:
                m["resource"] = res_match.group(1).strip()
            else:
                m["resource"] = "DI: 0  DO: 0  AI_L: 0  AI_H: 0  LED: 0  TMP: 0"

            modules.append(m)

        return modules


    def reboot_module(self, slot: str):
        """
        重启指定板卡

        @param slot: 板卡槽号
        """
        cmd = f"demo-libcmx -r {slot}"
        self.ssh.execute(cmd)
