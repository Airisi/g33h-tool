# ui/main_window_logic.py
import copy
import json
import os
import re
import threading
import time
import xml.etree.ElementTree as ET

from PySide6.QtCore import QTimer
from PySide6.QtGui import QIcon
from PySide6.QtWidgets import QMainWindow, QApplication

from services.ot_client import OTClient, ENCODING_XML
from ui.generated.ui_main_window import Ui_MainWindow
from services.ssh_service import SSHService
from services.libcmx_service import LibCMXService
from utils.log_manager import LogManager
from services.calibration_profiles import CalibrationProfiles


class MainWindow(QMainWindow, Ui_MainWindow):

    CONFIG_FILE = "device_config.json"

    def __init__(self):
        super().__init__()
        self.setupUi(self)

        # 板卡资源映射表
        self.module_list: list[dict] = []
        self.slot_current = None       # 当前选择的板卡槽号

        # 绑定按钮
        self.btn_connect.clicked.connect(self.on_connect_clicked)
        self.btn_disconnect.clicked.connect(self.on_disconnect_clicked)

        self.btn_OTConnect.clicked.connect(self.on_btn_OTConnect_clicked)
        self.btn_OTDisconnect.clicked.connect(self.on_btn_OTDisconnect_clicked)

        self.btn_refresh_module_info.clicked.connect(self.refresh_module_info)
        self.cmb_board_type.currentIndexChanged.connect(self.update_current_board_resource)
        self.btn_refresh_3phase.clicked.connect(self.refresh_3phase_values)

        self.btn_cal_all.clicked.connect(self.on_btn_cal_all_clicked)
        self.btn_ot_start_stop.clicked.connect(self.on_btn_ot_start_stop_clicked)

        # 自动加载配置
        config = self.load_device_config("ssh")
        if config:
            self.le_ip.setText(config.get("host", ""))
            self.le_username.setText(config.get("username", ""))
            self.le_password.setText(config.get("password", ""))

        config = self.load_device_config("ot")
        if config:
            self.le_OTService.setText(config.get("ip", ""))

        self.log = LogManager(self.tb_log)

        # 创建 SSHService 绑定 SSH 信号
        self.ssh = SSHService()
        self.ssh.connected.connect(self.on_ssh_connected)
        self.ssh.disconnected.connect(self.on_ssh_disconnected)
        self.ssh.reconnecting.connect(self.on_ssh_reconnecting)

        # 创建 LibCMXService
        self.libcmx = LibCMXService(self.ssh)

        self.ot_client = OTClient()
        self.ot_client.log_signal.connect(self.on_ot_log)
        self.ot_client.packet_received.connect(self.on_ot_packet_received)
        self.ot_client.connected.connect(self.on_ot_connected)
        self.ot_client.disconnected.connect(self.on_ot_disconnected)
        self.ot_client.reconnecting.connect(self.on_ot_reconnecting)

        # 类内初始化绑定
        self.ui_params = {}  # 存储实时 ui_params

        self.dsb_map = {
            "Ua": (self.dsb_ua, self.dsb_ua_ph),
            "Ub": (self.dsb_ub, self.dsb_ub_ph),
            "Uc": (self.dsb_uc, self.dsb_uc_ph),
            "Ia": (self.dsb_ia, self.dsb_ia_ph),
            "Ib": (self.dsb_ib, self.dsb_ib_ph),
            "Ic": (self.dsb_ic, self.dsb_ic_ph),
        }

        # 默认频率/直流
        self.fre_default = 50.0
        self.is_dc_default = 0

        # 动态绑定：信号槽
        for key, (dsb_mag, dsb_ang) in self.dsb_map.items():
            # 初始化 ui_params
            self.ui_params[key] = {
                "Mag": dsb_mag.value(),
                "Ang": dsb_ang.value(),
                "Fre": self.fre_default,
                "IsDC": self.is_dc_default
            }
            # 当 dsb_mag 改变时更新 ui_params
            dsb_mag.editingFinished.connect(lambda k=key, dsb=dsb_mag: self._update_ui_param_mag(k, dsb.value()))
            dsb_ang.editingFinished.connect(lambda k=key, dsb=dsb_ang: self._update_ui_param_ang(k, dsb.value()))

        self.on_connect_clicked()
        self.on_btn_OTConnect_clicked()

    def closeEvent(self, event):
        # 停止后台线程
        if hasattr(self, 'ssh'):
            self.ssh.close()

        if hasattr(self, 'ot_client'):
            self.ot_client.disconnect()
        event.accept()

    def _update_ui_param_mag(self, key: str, val: float):
        if self.ui_params[key]["Mag"] == val:
            return

        self.ui_params[key]["Mag"] = val

        # 如果测试已开始，则立即更新对应通道
        if self.btn_ot_start_stop.text() == "停止":
            # 只发送这个通道的 ui_params
            single_ui = {key: self.ui_params[key]}
            try:
                self.ot_client.test_ui_update(ui_params=single_ui)
            except Exception as e:
                self.log.error(f"更新 {key} Mag 失败: {e}")


    def _update_ui_param_ang(self, key: str, val: float):
        if self.ui_params[key]["Ang"] == val:
            return

        self.ui_params[key]["Ang"] = val

        if self.btn_ot_start_stop.text() == "停止":
            single_ui = {key: self.ui_params[key]}
            try:
                self.ot_client.test_ui_update(ui_params=single_ui)
            except Exception as e:
                self.log.error(f"更新 {key} Ang 失败: {e}")

    def sync_ui_params_to_dsb(self):
        for key, (dsb_mag, dsb_ang) in self.dsb_map.items():
            dsb_mag.blockSignals(True)
            dsb_ang.blockSignals(True)
            dsb_mag.setValue(self.ui_params[key]["Mag"])
            dsb_ang.setValue(self.ui_params[key]["Ang"])
            dsb_mag.blockSignals(False)
            dsb_ang.blockSignals(False)

    def set_ssh_status(self, text, bg_color):
        self.lbl_ssh_status.setText(text)
        self.lbl_ssh_status.setStyleSheet(
            f"""
            QLabel {{
                background-color: {bg_color};
                color: white;
                padding: 4px 8px;
                border-radius: 4px;
            }}
            """
        )

    def set_ot_status(self, text, bg_color):
        self.lbl_OTStatus.setText(text)
        self.lbl_OTStatus.setStyleSheet(
            f"""
            QLabel {{
                background-color: {bg_color};
                color: white;
                padding: 4px 8px;
                border-radius: 4px;
            }}
            """
        )

    def save_device_config(self, device_type: str, device_info: dict):
        """
        保存设备配置到同一个 JSON 文件
        device_type: "ssh", "ot" 等
        device_info: 字典，包含 host/ip、用户名、密码等
        """
        config = {}
        if os.path.exists(self.CONFIG_FILE):
            try:
                with open(self.CONFIG_FILE, "r", encoding="utf-8") as f:
                    config = json.load(f)
            except Exception:
                pass  # 文件可能为空或损坏，忽略

        config[device_type] = device_info
        try:
            with open(self.CONFIG_FILE, "w", encoding="utf-8") as f:
                json.dump(config, f, ensure_ascii=False, indent=2)
        except Exception as e:
            print(f"保存 {device_type} 配置失败:", e)

    def load_device_config(self, device_type: str) -> dict | None:
        """
        读取设备配置
        device_type: "ssh", "ot" 等
        """
        if os.path.exists(self.CONFIG_FILE):
            try:
                with open(self.CONFIG_FILE, "r", encoding="utf-8") as f:
                    config = json.load(f)
                return config.get(device_type)
            except Exception as e:
                print(f"加载 {device_type} 配置失败:", e)
        return None

    # ===== 按钮回调 =====
    def on_connect_clicked(self):
        self.btn_connect.setEnabled(False)
        self.btn_disconnect.setEnabled(True)
        host = self.le_ip.text().strip()
        username = self.le_username.text().strip()
        password = self.le_password.text().strip()
        device_info = {"host": host, "username": username, "password": password}
        self.ssh.setup(host, username, password)
        def _connect():
            try:
                self.ssh._connect()
                # 连接成功后保存配置
                self.save_device_config("ssh", device_info)
            except Exception as e:
                if self.view:
                    self.view.on_ssh_error(str(e))
        t = threading.Thread(target=_connect, daemon=True)
        t.start()

    def on_disconnect_clicked(self):
        self.log.warning("用户手动断开 SSH")
        self.ssh.close()
        self.ssh.has_connected = False
        self.set_ssh_status("已断开", "#9e9e9e")  # 浅灰
        self.btn_connect.setEnabled(True)
        self.btn_disconnect.setEnabled(False)

    # ===== SSH 信号回调 =====
    def on_ssh_connected(self):
        self.ssh.has_connected = True
        self.set_ssh_status("已连接", "#2ecc71")  # 绿色
        self.log.info("SSH 已连接")
        self.btn_connect.setEnabled(False)
        self.btn_disconnect.setEnabled(True)

        self.update_libcmx_version()
        self.refresh_module_info()

    def on_ssh_disconnected(self, reason):
        self.ssh.has_connected = False
        self.set_ssh_status("已断开", "#e74c3c")  # 红色
        self.log.warning(f"SSH 异常断开：{reason}")
        self.btn_connect.setEnabled(True)
        self.btn_disconnect.setEnabled(False)

    def on_ssh_reconnecting(self, attempt):
        if attempt == 1:
            return
        self.set_ssh_status("连接中", "#f39c12")  # 橙色
        self.log.warning(f"SSH 连接中，第 {attempt} 次尝试")

    def on_btn_OTConnect_clicked(self):
        self.btn_OTConnect.setEnabled(False)
        self.btn_OTDisconnect.setEnabled(True)
        ip = self.le_OTService.text().strip()
        if not ip:
            self.log.warning("请输入测试仪 IP")
            return

        device_info = {"ip": ip}
        self.save_device_config("ot", device_info)
        self.ot_client._connect(ip)

    def on_btn_OTDisconnect_clicked(self):
        """
        点击 OT 断开按钮
        """
        try:
            self.ot_client.disconnect()
        except Exception as e:
            self.log.error(f"用户手动断开测试仪异常：{e}")
        finally:
            self.ot_client.has_control = False
            self.btn_OTConnect.setEnabled(True)
            self.btn_OTDisconnect.setEnabled(False)
            self.set_ot_status("已断开", "#9e9e9e")  # 浅灰
            self.log.warning("用户手动断开测试仪")

    def on_ot_connected(self):
        self.ot_client.has_control = True
        self.set_ot_status("已连接", "#2ecc71")  # 绿色
        self.log.info("测试仪连接成功")
        self.btn_OTConnect.setEnabled(False)
        self.btn_OTDisconnect.setEnabled(True)

    def on_ot_disconnected(self, reason):
        self.ot_client.has_control = False
        self.set_ot_status("已断开", "#e74c3c")  # 红色
        self.log.warning(f"测试仪连接断开：{reason}")
        self.btn_OTConnect.setEnabled(True)
        self.btn_OTDisconnect.setEnabled(False)

    def on_ot_reconnecting(self, attempt):
        if attempt == 1:
            return
        self.set_ot_status("连接中", "#f39c12")  # 橙色
        self.log.warning(f"测试仪连接中，第 {attempt} 次尝试")
        self.on_btn_OTConnect_clicked()

    def on_ot_log(self, level, text):
        """
        OTClient 日志槽
        level: debug / warning / error / info
        text: 日志内容
        """
        if level == "info":
            self.log.info(text)
        elif level == "warning":
            self.log.warning(text)
        elif level == "error":
            self.log.error(text)
        else:
            self.log.debug(text)  # 默认当作 debug

    def on_ot_packet_received(self, head, payload: bytes):
        synf, version, ptype, encoding, pindx, msgid, dsize, reserve = head

        try:
            payload_text  = payload.decode("utf-8", errors="ignore") if encoding == ENCODING_XML else "<RAW DATA>"
            root = ET.fromstring(payload_text)
        except Exception:
            payload_text  = "<解析失败>"
            root = None

        self.log.debug(f"[packet received: MsgID={msgid}, PType=0x{ptype:02X}, PIndex={pindx}, Encoding={encoding}, len={dsize}]")

        # 根据 msgID 做业务处理
        if msgid == 1003:
            if self.ot_client.msgid_send == 0x0001:
                # 申请控制权: 开入开出初始化
                self.log.debug("------------- 测试仪：开入开出当前状态 --------------")
            else:
                self.log.debug("------------- 测试仪：开入开出变位 --------------")
        elif msgid == 1004:
            self.log.warning("------------- 测试仪：硬件故障告警 --------------")
        elif msgid == 1010:
            self.log.debug("------------- 测试仪：测试结果 --------------")
        elif msgid == 1000:
            self.log.debug("------------- 测试仪：硬件基本信息 --------------");
            # 查找 DevID
            if root is not None:
                dev_id_elem = root.find("./param[@id='DevID']")
                dev_id = dev_id_elem.text if dev_id_elem is not None else None
                self.le_DevID.setText(dev_id)
        elif msgid == 1006:
            self.log.debug("------------- 测试仪：试验开始 --------------");
        elif msgid == 1007:
            self.log.debug("------------- 测试仪：试验停止 --------------");
        elif msgid == 1008:
            self.log.debug("------------- 测试仪：试验过程中, 当前所处的测试状态索引号 --------------")
        elif msgid == 1009:
            self.log.debug("------------- 测试仪：试验过程中, 刷新数据上送（中间数据） --------------")
        elif msgid == 1011:
            self.log.debug("------------- 测试仪：PPS 对时信息报文 --------------")
        elif msgid == 1012:
            self.log.debug("------------- 测试仪：试验过程中, 当前输出电压电流跟踪 --------------")
        elif msgid == 1023:
            self.log.debug("------------- 测试仪：试验过程中, 无参数上传的开关量记录事件 --------------")
        elif msgid == 26:
            self.log.debug("------------- 测试仪：获取硬件配置 --------------")

        if(dsize > 0):
            self.log.debug(f"报文数据：\n{payload_text }\n")
        else:
            self.log.debug("报文数据：无\n")

    def update_libcmx_version(self):
        """
        获取并刷新 libcmx SDK 版本信息
        """
        if not self.ssh.has_connected:
            self.log.warning("无法获取 Libcmx 库版本，SSH 未连接")
            return

        try:
            demo_combined, libcmx_version = self.libcmx.get_version()
            self.le_demo_version.setText(f"{demo_combined}")
            self.le_lib_version.setText(f"{libcmx_version}")
        except Exception as e:
            self.log.error(f"获取 Libcmx 库版本失败: {e}")

    def refresh_module_info(self):
        """
        扫描板卡并刷新 cmb_board_type 下拉框
        保留当前选择的槽号
        """
        if not self.ssh.has_connected:
            self.log.warning("无法刷新板卡信息，SSH 未连接")
            return

        self.btn_refresh_module_info.setEnabled(False)
        try:
            # 保存当前选择槽号
            old_slot = self.slot_current

            # 执行板卡扫描
            self.module_list = self.libcmx.scan_modules()

            # 阻塞信号，防止 setCurrentIndex 触发多次
            self.cmb_board_type.blockSignals(True)
            self.cmb_board_type.clear()
            for m in self.module_list:
                slot = m.get("slot", "未知")
                type_ = m.get("type", "未知")
                display_text = f"{slot} - {type_}"
                self.cmb_board_type.addItem(display_text, slot)

            # 恢复原来的选择（如果存在）
            index_to_restore = self.cmb_board_type.findData(old_slot)
            if index_to_restore >= 0:
                self.cmb_board_type.setCurrentIndex(index_to_restore)
                self.slot_current = old_slot
            elif self.cmb_board_type.count() > 0:
                self.cmb_board_type.setCurrentIndex(0)
                self.slot_current = self.cmb_board_type.currentData()

            self.cmb_board_type.blockSignals(False)

            # 刷新资源和板卡数量
            self.update_current_board_resource()
            self.le_board_num.setText(str(len(self.module_list)))

        except Exception as e:
            self.log.error(f"板卡扫描失败: {e}")
        finally:
            self.btn_refresh_module_info.setEnabled(True)

    def update_calibration_status(self):
        """更新当前板卡校准状态显示"""
        if self.is_module_type("G33H"):
            check_ok = self.libcmx.check_ai_calibration(self.slot_current, channel=255, cal_type="all", tol_mag = 0.2, abs_tol_phase=2)
            if check_ok:
                self.lbl_cal_state_val.setText("已校准")
                self.lbl_cal_state_val.setStyleSheet(
                    "background-color: #4CAF50; color: white; padding: 4px; border-radius: 3px;"
                )
                return True
            else:
                self.lbl_cal_state_val.setText("未校准")
                self.lbl_cal_state_val.setStyleSheet(
                    "background-color: #9E9E9E; color: white; padding: 4px; border-radius: 3px;"
                )
                return False
        else:
            self.lbl_cal_state_val.setText("未知")
            self.lbl_cal_state_val.setStyleSheet(
                "background-color: #9E9E9E; color: white; padding: 4px; border-radius: 3px;"
            )
            return False

    def update_current_board_resource(self):
        self.slot_current = self.cmb_board_type.currentData()
        self.update_calibration_status()
        # self.print_calibration_result()
        if not self.slot_current:
            self.le_board_resource.clear()
            return

        for module in self.module_list:
            if module.get("slot") == self.slot_current:
                self.le_board_resource.setText(module.get("resource", ""))
                return

    def check_and_mark(self, le, actual, ref, tol=0.001, abs_tol=None):
        """
        校验实际值与参考值偏差是否超限（固定值优先，兼容比例）

        判定规则：
        1. abs_tol != None → 使用绝对偏差
           |actual - ref| <= abs_tol
        2. 否则 → 使用比例偏差
           - ref != 0 : |actual - ref| / |ref| <= tol
           - ref == 0 : |actual| <= 0   （比例参考为 0）

        :return: True / False
        """

        # ---------- 固定值判定（优先） ----------
        if abs_tol is not None:
            ok = abs(actual - ref) <= abs_tol

        # ---------- 比例判定 ----------
        else:
            if ref == 0:
                ok = (actual == 0)
            else:
                ok = abs(actual - ref) / abs(ref) <= tol

        font = le.font()
        if ok:
            le.setStyleSheet(
                f"color:#228B22; font-size:{font.pointSize()}pt;"
            )
        else:
            le.setStyleSheet(
                f"color:#FF0000; font-size:{font.pointSize()}pt;"
            )

        return ok

    def is_module_type(self, module_type, module=None):
        """
        判断指定板卡是否为指定类型。

        参数:
            module_type (str): 期望的板卡类型，如 "G33H"。
            module (dict, optional): 要判断的板卡字典对象，如果未提供则使用当前 slot。

        返回:
            bool: True 表示是指定类型板卡，False 表示不是。
        """
        if module is None:
            module = next(
                (m for m in self.module_list if m.get("slot") == self.slot_current),
                None
            )

        if module is None:
            return False

        if module.get("type") != module_type:
            return False

        return True


    def refresh_3phase_values(self):
        """
        刷新三相电测量值，并与参考值校验
        返回：
            True  - 全部通道在 ±0.1% 内
            False - 任一通道超差
        """
        if not self.ssh.has_connected:
            self.log.warning("无法刷新三相电测量值，SSH 未连接")
            return False

        current_module = next(
            (m for m in self.module_list if m.get("slot") == self.slot_current),
            None
        )

        if not self.is_module_type("G33H"):
            self.log.warning(f"当前选择的板卡不是 G33H（type={current_module.get('type') if current_module else '未知'}）")
            return False

        all_ok = True

        try:
            data = self.libcmx.get_three_phase_measurement(
                self.slot_current,
                self.slot_current
            )

            # ========= 实测值 =========
            meas = {
                "Ua": (data["U"]["A"], data["phase_U"]["A"], self.le_ua, self.le_ua_ph),
                "Ub": (data["U"]["B"], data["phase_U"]["B"], self.le_ub, self.le_ub_ph),
                "Uc": (data["U"]["C"], data["phase_U"]["C"], self.le_uc, self.le_uc_ph),
                "Ia": (data["I"]["A"], data["phase_I"]["A"], self.le_ia, self.le_ia_ph),
                "Ib": (data["I"]["B"], data["phase_I"]["B"], self.le_ib, self.le_ib_ph),
                "Ic": (data["I"]["C"], data["phase_I"]["C"], self.le_ic, self.le_ic_ph),
            }

            for ch, (mag, ang, le_mag, le_ang) in meas.items():
                # 显示
                le_mag.setText(f"{mag:.4f}")
                le_ang.setText(f"{ang:.4f}")

                ref = self.ui_params.get(ch)
                if not ref:
                    continue

                # 幅值校验
                if not self.check_and_mark(le_mag, mag, ref.get("Mag", 0)):
                    all_ok = False

                # 相位校验
                if not self.check_and_mark(le_ang, ang, ref.get("Ang", 0), abs_tol=0.12):
                    all_ok = False

            return all_ok

        except Exception as e:
            self.log.error(f"三相电测量刷新失败: {e}")
            return False

    def on_btn_cal_all_clicked(self):
        """
        点击全部校准按钮
        """
        if not self.ssh.has_connected:
            self.log.warning("无法刷新三相电测量值，SSH 未连接")
            return

        if not self.slot_current:
            self.log.warning("请先选择板卡进行校准")
            return

        if not self.ot_client.has_control:
            self.log.warning("请先连接测试仪")
            return

        self.btn_cal_all.setEnabled(False)
        self.progressBar_cal.setValue(0)
        self.set_progress_color("#4CAF50")  # 绿色

        try:
            self.lbl_cal_state_val.setText("校准中")
            self.lbl_cal_state_val.setStyleSheet(
                "background-color: #FF9800; color: white; padding: 4px; border-radius: 3px;"
            )

            # 1. 启动测试仪
            if self.btn_ot_start_stop.text() == "启动":
                self.on_btn_ot_start_stop_clicked("start")

            # 2. 最大量程校准
            self.block_ui_with_progress(5, 0.5)
            self.load_ui_params_from_template(CalibrationProfiles.CAL_MAX)
            self.ot_client.test_ui_update(self.ui_params)
            self.block_ui_with_progress(10, 0.5)
            cal_ok = self.libcmx.calibrate_ai(self.slot_current, channel=255, cal_type="max")
            self.sync_ui_params_to_dsb()
            self.refresh_3phase_values()
            if not cal_ok:
                self.log.error("最大量程校准异常，退出")
                return  # 出现异常立即退出
            self.log.info(f"板卡 {self.slot_current} 最大量程校准成功")

            # 3. 最小量程校准
            self.block_ui_with_progress(15, 0.2)
            self.load_ui_params_from_template(CalibrationProfiles.CAL_MIN)
            self.ot_client.test_ui_update(self.ui_params)
            self.block_ui_with_progress(20, 0.5)
            cal_ok = self.libcmx.calibrate_ai(self.slot_current, channel=255, cal_type="min")
            self.sync_ui_params_to_dsb()
            self.refresh_3phase_values()
            if not cal_ok:
                self.log.error("最小量程校准异常，退出")
                return  # 出现异常立即退出
            self.log.info(f"板卡 {self.slot_current} 最小量程校准成功")

            # 4. 相位校准
            self.block_ui_with_progress(25, 0.2)
            self.load_ui_params_from_template(CalibrationProfiles.PHASE_POS1)
            self.ot_client.test_ui_update(self.ui_params)
            self.block_ui_with_progress(30, 0.5)
            cal_ok = self.libcmx.calibrate_phase(self.slot_current)
            self.sync_ui_params_to_dsb()
            check_ok = self.refresh_3phase_values()
            if not (cal_ok and check_ok):
                self.log.error("相位校准异常，退出")
                return

            self.block_ui_with_progress(35, 0.2)
            self.load_ui_params_from_template(CalibrationProfiles.PHASE_POS2)
            self.ot_client.test_ui_update(self.ui_params)
            self.block_ui_with_progress(40, 0.5)
            cal_ok = self.libcmx.calibrate_phase(self.slot_current)
            self.sync_ui_params_to_dsb()
            check_ok = self.refresh_3phase_values()
            if not (cal_ok and check_ok):
                self.log.error("相位校准异常，退出")
                return

            self.block_ui_with_progress(45, 0.2)
            self.load_ui_params_from_template(CalibrationProfiles.PHASE_POS3)
            self.ot_client.test_ui_update(self.ui_params)
            self.block_ui_with_progress(50, 0.5)
            cal_ok = self.libcmx.calibrate_phase(self.slot_current)
            self.sync_ui_params_to_dsb()
            check_ok = self.refresh_3phase_values()
            if not (cal_ok and check_ok):
                self.log.error("相位校准异常，退出")
                return

            self.log.info(f"板卡 {self.slot_current} 相位校准成功")

            # 5. 校准结果验证
            self.block_ui_with_progress(55, 0.2)
            self.load_ui_params_from_template(CalibrationProfiles.TEST_80P)
            self.ot_client.test_ui_update(self.ui_params)
            self.block_ui_with_progress(60, 0.5)
            self.sync_ui_params_to_dsb()
            check_ok = self.refresh_3phase_values()
            if not check_ok:
                self.log.error("校准结果验证错误，退出")
                return

            self.block_ui_with_progress(65, 0.2)
            self.load_ui_params_from_template(CalibrationProfiles.TEST_U_I_VARIED)
            self.ot_client.test_ui_update(self.ui_params)
            self.block_ui_with_progress(70, 0.5)
            self.sync_ui_params_to_dsb()
            check_ok = self.refresh_3phase_values()
            if not check_ok:
                self.log.error("校准结果验证错误，退出")
                return

            self.block_ui_with_progress(75, 0.2)
            check_ok = self.update_calibration_status()
            self.print_calibration_result()
            self.block_ui_with_progress(80, 0.5)
            if not check_ok:
                self.lbl_cal_state_val.setText("校准失败")
                self.lbl_cal_state_val.setStyleSheet(
                    "background-color: #F44336; color: white; padding: 4px; border-radius: 3px;"
                )
                self.log.error("校准结果验证错误，退出")
                return

            # 5. 校准完成
            self.block_ui_with_progress( 100, 0.2)
            self.log.success(f"板卡 {self.slot_current} 全部校准成功")
        except Exception as e:
            self.log.error(f"校准失败: {e}")
        finally:
            self.on_btn_ot_start_stop_clicked("stop")
            self.btn_cal_all.setEnabled(True)
            # 校准完成或异常，确保进度条结束状态
            if self.progressBar_cal.value() < 100:
                self.set_progress_color("#F44336")  # 红色
                self.lbl_cal_state_val.setText("校准失败")
                self.lbl_cal_state_val.setStyleSheet(
                    "background-color: #F44336; color: white; padding: 4px; border-radius: 3px;"
                )

    def print_calibration_result(self):
        """打印最近一次 AI 校准结果（带容错机制）"""
        # 表头
        self.log.info(f"{'通道':<6} | {'Mag1(V/A)':>9} | {'Mag2(V/A)':>9} | {'Phase(°)':>20}")
        self.log.info("-" * 60)

        # 遍历通道
        for ch_name, val in self.libcmx.ai_calibration_result.items():
            try:
                # 确保 val 是 dict
                if not isinstance(val, dict):
                    raise ValueError(f"通道 {ch_name} 数据不是字典: {val}")

                # 幅值
                mag1 = f"{val['mag1_actual']:.3f}" if "mag1_actual" in val else "N/A"
                mag2 = f"{val['mag2_actual']:.3f}" if "mag2_actual" in val else "N/A"

                # 相位
                if "phase_actuals" in val and isinstance(val["phase_actuals"], list):
                    actuals = val["phase_actuals"]
                    actuals_str = ",  ".join(f"{float(a):.3f}" for a in actuals) if actuals else "N/A"
                else:
                    actuals_str = "N/A"

                # 打印日志
                if val['mag_ok'] and val['phase_ok']:
                    self.log.info(f"{ch_name:<6} | {mag1:>9} | {mag2:>9} | {actuals_str:>20}")
                else:
                    self.log.error(f"{ch_name:<6} | {mag1:>9} | {mag2:>9} | {actuals_str:>20}")

            except Exception as e:
                # 捕获单通道异常，继续打印其他通道
                self.log.error(f"打印通道 {ch_name} 数据失败: {e}")
                self.log.info(f"{ch_name:<6} | {'N/A':>9} | {'N/A':>9} | {'N/A':>20}")


    def on_btn_ot_start_stop_clicked(self, action: str | None = None):
        """
        OT 测试 启动 / 停止

        action:
            None    - 根据当前按钮状态自动判断
            "start" - 强制启动
            "stop"  - 强制停止
        """
        if not self.ot_client.has_control:
            self.log.warning("请先连接测试仪")
            return

        # 统一判定是否启动
        if action == "start":
            do_start = True
        elif action == "stop":
            do_start = False
        else:
            do_start = (self.btn_ot_start_stop.text() == "启动")

        self.btn_ot_start_stop.setEnabled(False)

        if do_start:
            try:
                self.ot_client.test_ui_start_default(self.ui_params)
                self.log.debug("已发送开始测试命令")
                self.btn_ot_start_stop.setText("停止")
                self.btn_ot_start_stop.setIcon(QIcon.fromTheme(QIcon.ThemeIcon.MediaPlaybackPause))
                self.btn_ot_start_stop.setStyleSheet("background-color: #FF9800;")
            except Exception as e:
                self.log.error(f"开始测试失败: {e}")
        else:
            try:
                self.ot_client.test_stop()
                self.log.debug("已发送停止测试命令")
                self.btn_ot_start_stop.setText("启动")
                self.btn_ot_start_stop.setIcon(QIcon.fromTheme(QIcon.ThemeIcon.MediaPlaybackStart))
                self.btn_ot_start_stop.setStyleSheet("background-color: #E0E0E0;")
            except Exception as e:
                self.log.error(f"停止测试失败: {e}")

        # 延时 0.5s 再使能，避免重复点击
        QTimer.singleShot(500, lambda: self.btn_ot_start_stop.setEnabled(True))


    def load_ui_params_from_template(self, template: dict):
        """
        使用模板覆盖 self.ui_params

        template: 只读模板字典，例如 CAL_MAX、CAL_MIN、PHASE_POS1 等
        """
        # 使用深拷贝避免修改模板
        self.ui_params = copy.deepcopy(template)

    def set_progress_color(self, color: str):
        self.progressBar_cal.setStyleSheet(f"""
            QProgressBar {{
                border: 1px solid #CCCCCC;
                border-radius: 8px;
                text-align: center;
                background-color: #F0F0F0;
                color: #333333;
                font-size: 11pt;
                height: 20px;
            }}
        
            QProgressBar::chunk {{
                border-radius: 8px;
                background-color: {color};
            }}
            """)

    def block_ui_with_progress(self, end_val: int, duration: float, start_val: int | None = None):
        """
        阻塞 UI 并平滑更新进度条

        参数:
            end_val: 结束进度条值
            duration: 阻塞总时间，单位秒
            start_val: 起始进度条值，如果 None，则取当前 progressBar 的值
        """
        if start_val is None:
            start_val = self.progressBar_cal.value()

        # 设置初始进度条值
        self.progressBar_cal.setValue(start_val)

        start_time = time.time()
        while True:
            elapsed = time.time() - start_time
            if elapsed >= duration:
                break

            # 线性插值计算当前进度条值
            val = start_val + (end_val - start_val) * (elapsed / duration)
            self.progressBar_cal.setValue(int(val))

            # 刷新界面
            QApplication.processEvents()
            time.sleep(0.01)

        # 确保最后值精确
        self.progressBar_cal.setValue(end_val)
