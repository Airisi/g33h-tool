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
        # 用于维护最新一次AI校准结果
        self.ai_calibration_result = {}  # {channel_name: {"ref": float, "actual": float, "status": bool}}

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

    def get_three_phase_measurement(self, slot: str, dev_path: str) -> dict:
        """
        获取指定板卡三相测量值（电压、电流、相位）

        @param slot: 板卡槽号
        @param dev_path: 板卡设备路径，例如 /dev/D
        @return: dict，结构如下
            {
                "U": {"A": float, "B": float, "C": float},
                "I": {"A": float, "B": float, "C": float},
                "phase_U": {"A": float, "B": float, "C": float},
                "phase_I": {"A": float, "B": float, "C": float},
            }
        """
        cmd = f"demo-libcmx -p {slot} /dev/{dev_path}"
        out, _ = self.ssh.execute(cmd)

        result = {
            "U": {"A": 0.0, "B": 0.0, "C": 0.0},
            "I": {"A": 0.0, "B": 0.0, "C": 0.0},
            "phase_U": {"A": 0.0, "B": 0.0, "C": 0.0},
            "phase_I": {"A": 0.0, "B": 0.0, "C": 0.0},
        }

        # 电压 RMS
        u_match = re.search(r"【电压 RMS】\(V\)\s+Ua=(\S+)\s+Ub=(\S+)\s+Uc=(\S+)", out)
        if u_match:
            result["U"]["A"] = float(u_match.group(1))
            result["U"]["B"] = float(u_match.group(2))
            result["U"]["C"] = float(u_match.group(3))

        # 电流 RMS
        i_match = re.search(r"【电流 RMS】\(A\)\s+Ia=(\S+)\s+Ib=(\S+)\s+Ic=(\S+)", out)
        if i_match:
            result["I"]["A"] = float(i_match.group(1))
            result["I"]["B"] = float(i_match.group(2))
            result["I"]["C"] = float(i_match.group(3))

        # 相位
        phase_match = re.search(
            r"【相位】\(°\)\s+U:\s+A=(\S+)\s+B=(\S+)\s+C=(\S+)\s+I:\s+A=(\S+)\s+B=(\S+)\s+C=(\S+)",
            out,
        )
        if phase_match:
            result["phase_U"]["A"] = float(phase_match.group(1))
            result["phase_U"]["B"] = float(phase_match.group(2))
            result["phase_U"]["C"] = float(phase_match.group(3))
            result["phase_I"]["A"] = float(phase_match.group(4))
            result["phase_I"]["B"] = float(phase_match.group(5))
            result["phase_I"]["C"] = float(phase_match.group(6))

        return result

    def calibrate_ai_channels(self, slot: str, channel: int = 255, cal_type: str = "max") -> bool:
        """
        校准电压/电流通道（AI）

        @param slot: 板卡槽号
        @param channel: 255 表示全部通道，其他数字表示单独通道
        @param cal_type: "max" 或 "min"，控制校准为最大或最小
        @return: bool, True 表示校准成功，False 表示有异常
        """
        ref_map = {"min": 0, "max": 1}
        ref_src = ref_map.get(cal_type.lower(), 1)

        # 执行校准命令
        cmd = f"demo-libcmx -J {slot} {channel} {ref_src}"
        out, err = self.ssh.execute(cmd)
        output = out  # 只取 stdout

        pattern = re.compile(
            r"channel\s+\d+\s+(\S+):\s+([\d\.]+):\s+([\d\.]+)\s+[VA],\s+([\d\.]+):\s+([\d\.]+)\s+[VA]"
        )

        ignore_channels = {"I_N", "U_N"}
        success = True  # 默认成功

        for line in output.splitlines():
            match = pattern.search(line)
            if not match:
                continue

            ch_name = match.group(1)
            if ch_name in ignore_channels:
                continue

            ref_min = float(match.group(2))
            actual_min = float(match.group(3))
            ref_max = float(match.group(4))
            actual_max = float(match.group(5))

            if cal_type.lower() == "max":
                ref_val = ref_max
                actual_val = actual_max
            else:
                ref_val = ref_min
                actual_val = actual_min

            tolerance = ref_val * 0.10
            status = abs(ref_val - actual_val) <= tolerance

            # 更新全局结果
            self.ai_calibration_result[ch_name] = {
                "ref": ref_val,
                "actual": actual_val,
                "status": status
            }

            # 单通道校准只关心这一通道的状态
            if channel != 255 and int(ch_name.split("_")[-1], 16) == channel:
                success = status

            # 全部通道校准，任何通道异常都标记失败
            if channel == 255 and not status:
                success = False

        return success

    def print_ai_calibration(self):
        """打印最近一次 AI 校准结果"""
        for ch_name, val in self.ai_calibration_result.items():
            print(
                f"{ch_name}: 参考值={val['ref']:.3f} V/A, "
                f"实际值={val['actual']:.3f} V/A, "
                f"状态={'OK' if val['status'] else '异常'}"
            )

    def reboot_module(self, slot: str):
        """
        重启指定板卡

        @param slot: 板卡槽号
        """
        cmd = f"demo-libcmx -r {slot}"
        self.ssh.execute(cmd)
