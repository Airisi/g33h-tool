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
        self.ai_calibration_result = {}

    # ---------------- 核心命令 ----------------
    def get_version(self) -> tuple[str, str]:
        """
        获取 demo-libcmx 版本信息
        返回两个版本：
            1. demo version + demo libcmx，例如 "1.0 (2.47)"
            2. libcmx version，例如 "2.47"
        """
        out, _ = self.ssh.execute("demo-libcmx -v")

        # 匹配 demo version 和 demo libcmx
        demo_match = re.search(r"demo version\s*:\s*([\d.]+).*?demo libcmx\s*:\s*([\d.]+)", out, re.S)
        if demo_match:
            demo_combined = f"{demo_match.group(1)} ({demo_match.group(2)})"
        else:
            demo_combined = "未知"

        # 匹配 libcmx version
        libcmx_match = re.search(r"libcmx version\s*:\s*([\d.]+)", out)
        libcmx_version = libcmx_match.group(1) if libcmx_match else "未知"

        return demo_combined, libcmx_version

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

    def calibrate_ai(self, slot: str, channel: int = 255, cal_type: str = "max") -> bool:
        """
        校准 AI 通道

        @param slot: 槽号
        @param channel: 255=全部通道，否则=单通道
        @param cal_type: "max" / "min"
        @return: True=校准命令执行成功(检测到 OK)，False=失败
        """
        ref_map = {"min": 0, "max": 1}
        ref_src = ref_map.get(cal_type.lower(), 1)

        cmd = f"demo-libcmx -J {slot} {channel} {ref_src}"
        out, err = self.ssh.execute(cmd)

        output = (out or "") + "\n" + (err or "")

        # 只要出现 OK 就认为校准成功
        if re.search(r"\bOK\b", output):
            return True

        return False

    def _read_ai_calibration_values(self, slot: str) -> dict:
        cmd = f"demo-libcmx -C {slot}"
        out, err = self.ssh.execute(cmd)
        output = out or ""

        mag_pattern = re.compile(
            r"channel\s+(\d+)\s+(\S+):\s+"
            r"([-\d\.]+):\s+([-\d\.]+)\s+(\S+),\s+"
            r"([-\d\.]+):\s+([-\d\.]+)\s+(\S+),"
        )

        phase_ref_pattern = re.compile(r",\s*([-\d\.]+)°\s*:")
        phase_actual_pattern = re.compile(r":\s*([-\d\.]+)\s*°")

        result = {}

        for line in output.splitlines():
            m = mag_pattern.search(line)
            if not m:
                continue

            ch_index = int(m.group(1))
            ch_name = m.group(2)

            ref1 = float(m.group(3))
            act1 = float(m.group(4))
            unit1 = m.group(5)

            ref2 = float(m.group(6))
            act2 = float(m.group(7))
            unit2 = m.group(8)

            # 相位参考角度
            ref_ph = 0.0
            m_ref = phase_ref_pattern.search(line)
            if m_ref:
                ref_ph = float(m_ref.group(1))

            # 相位实际角度：取冒号后的3个
            act_ph_list = []
            if m_ref:
                tail = line[m_ref.end():]
                act_ph_list = [float(x) for x in phase_actual_pattern.findall(tail)]
                act_ph_list = act_ph_list[:3]

            result[ch_name] = {
                "index": ch_index,
                "mag1": {"ref": ref1, "actual": act1, "unit": unit1},
                "mag2": {"ref": ref2, "actual": act2, "unit": unit2},
                "phase": {"ref": ref_ph, "actuals": act_ph_list, "unit": "deg"},
                "raw": line,
            }

        return result


    def check_ai_calibration(
            self,
            slot: str,
            channel: int = 255,
            cal_type: str = "all",      # "min" / "max" / "all"
            tol_mag: float = 0.20,
            abs_tol_phase: float = 2
    ) -> bool:
        """
        读取 AI 校准结果并进行校验

        :param slot: 槽号
        :param channel: 255=全部通道，否则=单通道索引
        :param cal_type: "max"/"min"/"all" -> 选择校验 mag2 / mag1 / 两者都校验
        :param tol_mag: 幅值比例误差
        :param abs_tol_phase: 相位绝对误差(°)
        :return: True=全部OK / 指定通道OK
        """
        self.ai_calibration_result = {}  # 重置结果
        ignore_channels = {"I_N", "U_N"}
        values = self._read_ai_calibration_values(slot)

        all_ok = 0

        for ch_name, info in values.items():
            if ch_name in ignore_channels:
                continue

            ch_index = info["index"]
            if channel != 255 and ch_index != channel:
                continue

            mag1 = info["mag1"]
            mag2 = info["mag2"]
            phase = info["phase"]

            # 幅值判定
            if cal_type.lower() == "max":
                mag_ok = (
                    abs(mag2["actual"] - mag2["ref"]) / abs(mag2["ref"]) <= tol_mag
                    if mag2["ref"] != 0 else (mag2["actual"] == 0)
                )
            elif cal_type.lower() == "min":
                mag_ok = (
                    abs(mag1["actual"] - mag1["ref"]) / abs(mag1["ref"]) <= tol_mag
                    if mag1["ref"] != 0 else (mag1["actual"] == 0)
                )
            else:  # "all"
                mag1_ok = (
                    abs(mag1["actual"] - mag1["ref"]) / abs(mag1["ref"]) <= tol_mag
                    if mag1["ref"] != 0 else (mag1["actual"] == 0)
                )
                mag2_ok = (
                    abs(mag2["actual"] - mag2["ref"]) / abs(mag2["ref"]) <= tol_mag
                    if mag2["ref"] != 0 else (mag2["actual"] == 0)
                )
                mag_ok = mag1_ok and mag2_ok

            # 相位判定：3 个实际角度都要满足
            ref_ph = float(phase.get("ref", 0.0))
            actuals = phase.get("actuals", [])

            # 兼容：有些情况下可能没解析到 3 个
            if not actuals:
                ph_ok = False
            else:
                ph_ok = all(abs(float(a) - ref_ph) <= abs_tol_phase for a in actuals)

            ok = mag_ok and ph_ok

            self.ai_calibration_result[ch_name] = {
                "index": ch_index,

                "mag1_ref": mag1["ref"],
                "mag1_actual": mag1["actual"],
                "mag2_ref": mag2["ref"],
                "mag2_actual": mag2["actual"],

                "phase_ref": ref_ph,
                "phase_actuals": actuals,

                "mag_ok": mag_ok,
                "phase_ok": ph_ok,
                "ok": ok,
                "raw": info.get("raw", "")
            }

            if ok:
                all_ok += 1

        if all_ok == 6:
            all_ok = True
        else:
            all_ok = False

        return all_ok

    def calibrate_phase(self, slot: str) -> bool:
        """
        校准指定槽号的电压/电流通道相位

        @param slot: 板卡槽号，必须指定
        @return: bool, True 表示校准成功，False 表示失败
        """
        if not slot:
            raise ValueError("必须指定槽号进行相位校准")

        # 执行相位校准命令
        cmd = f"demo-libcmx -P {slot}"
        out, err = self.ssh.execute(cmd)
        output = out  # 只取 stdout

        success = False
        for line in output.splitlines():
            line = line.strip()
            if line.upper() == "OK":
                success = True
                break
            elif "ERROR" in line.upper():
                success = False
                break

        return success

    def reboot_module(self, slot: str):
        """
        重启指定板卡

        @param slot: 板卡槽号
        """
        cmd = f"demo-libcmx -r {slot}"
        self.ssh.execute(cmd)
