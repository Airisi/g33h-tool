# ui/main_window_logic.py
import json
import os
import re
import threading
import xml.etree.ElementTree as ET

from PySide6.QtWidgets import QMainWindow

from services.ot_client import OTClient, ENCODING_XML
from ui.generated.ui_main_window import Ui_MainWindow
from services.ssh_service import SSHService
from services.libcmx_service import LibCMXService
from utils.log_manager import LogManager


class MainWindow(QMainWindow, Ui_MainWindow):

    CONFIG_FILE = "ssh_config.json"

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

        self.cmb_board_type.currentIndexChanged.connect(self.update_current_board_resource)
        self.btn_refresh_3phase.clicked.connect(self.refresh_3phase_values)

        self.btn_cal_all.clicked.connect(self.on_btn_cal_all_clicked)

        # 自动加载配置
        config = self.load_ssh_config()
        if config:
            self.le_ip.setText(config.get("host", ""))
            self.le_username.setText(config.get("username", ""))
            self.le_password.setText(config.get("password", ""))

        self.log = LogManager(self.tb_log)

        # 创建 SSHService 绑定 SSH 信号
        self.ssh = SSHService()
        self.ssh.on_connected = self.on_ssh_connected
        self.ssh.on_disconnected = self.on_ssh_disconnected
        self.ssh.on_reconnecting = self.on_ssh_reconnecting

        # 创建 LibCMXService
        self.libcmx = LibCMXService(self.ssh)

        self.ot_client = OTClient()
        self.ot_client.log_signal.connect(self.on_ot_log)
        self.ot_client.packet_received.connect(self.on_ot_packet_received)
        self.ot_client.on_connected = self.on_ot_connected
        self.ot_client.on_disconnected = self.on_ot_disconnected
        self.ot_client.on_reconnecting = self.on_ot_reconnecting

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

    def save_ssh_config(self, device_info):
        try:
            with open(self.CONFIG_FILE, "w") as f:
                json.dump(device_info, f)
        except Exception as e:
            print("保存 SSH 配置失败:", e)

    def load_ssh_config(self):
        if os.path.exists(self.CONFIG_FILE):
            try:
                with open(self.CONFIG_FILE, "r") as f:
                    return json.load(f)
            except Exception as e:
                print("加载 SSH 配置失败:", e)
        return None

    # ===== 按钮回调 =====
    def on_connect_clicked(self):
        self.btn_connect.setEnabled(False)
        self.btn_disconnect.setEnabled(True)
        host = self.le_ip.text().strip()
        username = self.le_username.text().strip()
        password = self.le_password.text().strip()
        device_info = {
            "host": host,
            "username": username,
            "password": password
        }
        self.ssh.setup(host, username, password)
        def _connect():
            try:
                self.ssh.connect()
                # 连接成功后保存配置
                self.save_ssh_config(device_info)
            except Exception as e:
                if self.view:
                    self.view.on_ssh_error(str(e))
        t = threading.Thread(target=_connect, daemon=True)
        t.start()

    def on_disconnect_clicked(self):
        self.log.warning("用户手动断开 SSH")  # 浅蓝
        self.ssh.close()
        self.set_ssh_status("已断开", "#9e9e9e")  # 浅灰
        self.btn_connect.setEnabled(True)
        self.btn_disconnect.setEnabled(False)

    # ===== SSH 信号回调 =====
    def on_ssh_connected(self):
        self.set_ssh_status("已连接", "#2ecc71")  # 绿色
        self.log.info("SSH 已连接")
        self.btn_connect.setEnabled(False)
        self.btn_disconnect.setEnabled(True)

        self.update_libcmx_version()
        self.update_module_info()

    def on_ssh_disconnected(self, reason):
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
            self.log.warning("请输入 OT 服务 IP")
            return

        self.ot_client.connect(ip)

    def on_btn_OTDisconnect_clicked(self):
        """
        点击 OT 断开按钮
        """
        try:
            self.ot_client.disconnect()
        except Exception as e:
            self.log.error(f"用户手动断开OT异常：{e}")
        finally:
            self.btn_OTConnect.setEnabled(True)
            self.btn_OTDisconnect.setEnabled(False)
            self.on_ot_disconnected("用户手动断开")


    def on_ot_connected(self):
        self.set_ot_status("已连接", "#2ecc71")  # 绿色
        self.log.info("Onlly 测试仪连接成功")
        self.btn_OTConnect.setEnabled(False)
        self.btn_OTDisconnect.setEnabled(True)

    def on_ot_disconnected(self, reason):
        self.set_ot_status("已断开", "#e74c3c")  # 红色
        self.log.warning(f"OT 断开：{reason}")
        self.btn_OTConnect.setEnabled(True)
        self.btn_OTDisconnect.setEnabled(False)

    def on_ot_reconnecting(self, attempt):
        if attempt == 1:
            return
        self.set_ot_status("连接中", "#f39c12")  # 橙色
        self.log.warning(f"OT 连接中，第 {attempt} 次尝试")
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
        except Exception:
            payload_text  = "<解析失败>"

        self.log.debug(f"[packet received: MsgID={msgid}, PType=0x{ptype:02X}, PIndex={pindx}, Encoding={encoding}, len={dsize}]")

        root = ET.fromstring(payload_text)

        # 根据 msgID 做业务处理
        if msgid == 1003:
            if self.ot_client.msgid_send == 0x0001:
                # 申请控制权: 开入开出初始化
                self.log.info("------------- 测试仪：开入开出当前状态 --------------")
            else:
                self.log.info("------------- 测试仪：开入开出变位 --------------")
        elif msgid == 1004:
            self.log.warning("------------- 测试仪：硬件故障告警 --------------")
        elif msgid == 1010:
            self.log.info("------------- 测试仪：测试结果 --------------")
        elif msgid == 1000:
            self.log.info("------------- 测试仪：硬件基本信息 --------------");
            # 查找 DevID
            dev_id_elem = root.find("./param[@id='DevID']")
            dev_id = dev_id_elem.text if dev_id_elem is not None else None
            self.le_DevID.setText(dev_id)
        elif msgid == 1006:
            self.log.info("------------- 测试仪：试验开始 --------------");
        elif msgid == 1007:
            self.log.info("------------- 测试仪：试验停止 --------------");
        elif msgid == 1008:
            self.log.info("------------- 测试仪：试验过程中, 当前所处的测试状态索引号 --------------")
        elif msgid == 1009:
            self.log.info("------------- 测试仪：试验过程中, 刷新数据上送（中间数据） --------------")
        elif msgid == 1011:
            self.log.info("------------- 测试仪：PPS 对时信息报文 --------------")
        elif msgid == 1012:
            self.log.info("------------- 测试仪：试验过程中, 当前输出电压电流跟踪 --------------")
        elif msgid == 1023:
            self.log.info("------------- 测试仪：试验过程中, 无参数上传的开关量记录事件 --------------")
        elif msgid == 26:
            self.log.info("------------- 测试仪：获取硬件配置 --------------")

        if(dsize > 0):
            self.log.debug(f"报文数据：\n{payload_text }\n")
        else:
            self.log.debug("报文数据：无\n")

    def update_libcmx_version(self):
        """
        获取并刷新 libcmx SDK 版本信息
        """
        try:
            version = self.libcmx.get_version()
            self.le_lib_version.setText(f"{version}")
        except Exception as e:
            self.log.error(f"获取 Libcmx 库版本失败: {e}")

    def update_module_info(self):
        """
        扫描板卡并刷新 cmb_board_type 下拉框
        保留当前选择的槽号
        """
        try:
            # 保存当前选择槽号
            old_slot = self.slot_current

            # 执行板卡扫描
            self.module_list = self.libcmx.scan_modules()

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

            # 刷新资源和板卡数量
            self.update_current_board_resource()
            self.le_board_num.setText(str(len(self.module_list)))

        except Exception as e:
            self.log.error(f"板卡扫描失败: {e}")

    def update_current_board_resource(self):
        self.slot_current = self.cmb_board_type.currentData()
        if not self.slot_current:
            self.le_board_resource.clear()
            return

        for module in self.module_list:
            if module.get("slot") == self.slot_current:
                self.le_board_resource.setText(module.get("resource", ""))
                return

    def refresh_3phase_values(self):
        """
        刷新三相电测量值（A / B / C）
        - 电压 Ua / Ub / Uc（根据量程选择写入 max / min）
        - 电流 Ia / Ib / Ic（根据量程选择写入 max / min）
        - 相位 Ua / Ub / Uc / Ia / Ib / Ic
        """
        if not self.slot_current:
            # 清空电压 / 电流
            for le in (
                    self.le_ua_max, self.le_ua_min,
                    self.le_ub_max, self.le_ub_min,
                    self.le_uc_max, self.le_uc_min,
                    self.le_ia_max, self.le_ia_min,
                    self.le_ib_max, self.le_ib_min,
                    self.le_ic_max, self.le_ic_min,
            ):
                le.clear()

            # 清空相位
            for le in (
                    self.le_ua_ph, self.le_ub_ph, self.le_uc_ph,
                    self.le_ia_ph, self.le_ib_ph, self.le_ic_ph,
            ):
                le.clear()
            return

        try:
            data = self.libcmx.get_three_phase_measurement(
                self.slot_current,
                self.slot_current
            )

            # ========= 三相电压 =========
            ua = data["U"]["A"]
            ub = data["U"]["B"]
            uc = data["U"]["C"]

            # ========= 三相电流 =========
            ia = data["I"]["A"]
            ib = data["I"]["B"]
            ic = data["I"]["C"]

            # ========= 相位 =========
            pha_u = data["phase_U"]["A"]
            phb_u = data["phase_U"]["B"]
            phc_u = data["phase_U"]["C"]

            pha_i = data["phase_I"]["A"]
            phb_i = data["phase_I"]["B"]
            phc_i = data["phase_I"]["C"]

            # ========= 根据量程写入 =========
            if self.rb_range_max.isChecked():
                # 电压
                self.le_ua_max.setText(f"{ua:.4f}")
                self.le_ub_max.setText(f"{ub:.4f}")
                self.le_uc_max.setText(f"{uc:.4f}")

                # 电流
                self.le_ia_max.setText(f"{ia:.4f}")
                self.le_ib_max.setText(f"{ib:.4f}")
                self.le_ic_max.setText(f"{ic:.4f}")

            elif self.rb_range_min.isChecked():
                # 电压
                self.le_ua_min.setText(f"{ua:.4f}")
                self.le_ub_min.setText(f"{ub:.4f}")
                self.le_uc_min.setText(f"{uc:.4f}")

                # 电流
                self.le_ia_min.setText(f"{ia:.4f}")
                self.le_ib_min.setText(f"{ib:.4f}")
                self.le_ic_min.setText(f"{ic:.4f}")

            else:
                # 未选择量程
                for le in (
                        self.le_ua_max, self.le_ua_min,
                        self.le_ub_max, self.le_ub_min,
                        self.le_uc_max, self.le_uc_min,
                        self.le_ia_max, self.le_ia_min,
                        self.le_ib_max, self.le_ib_min,
                        self.le_ic_max, self.le_ic_min,
                ):
                    le.clear()

            # ========= 相位 =========
            self.le_ua_ph.setText(f"{pha_u:.4f}")
            self.le_ub_ph.setText(f"{phb_u:.4f}")
            self.le_uc_ph.setText(f"{phc_u:.4f}")

            self.le_ia_ph.setText(f"{pha_i:.4f}")
            self.le_ib_ph.setText(f"{phb_i:.4f}")
            self.le_ic_ph.setText(f"{phc_i:.4f}")

        except Exception as e:
            self.log.error(f"三相电测量刷新失败: {e}")


    def on_btn_cal_all_clicked(self):
        """
        点击全部校准按钮
        """
        if not self.slot_current:
            self.log.warning("请先选择板卡进行校准")
            return

        self.btn_cal_all.setEnabled(False)
        self.progressBar_cal.setValue(0)
        self.set_progress_color("#4CAF50")  # 绿色

        try:
            # 全通道最大量程校准
            self.log.info(f"板卡槽号 {self.slot_current} 开始全通道最大量程校准")
            self.progressBar_cal.setValue(10)
            success = self.libcmx.calibrate_ai_channels(self.slot_current, channel=255, cal_type="max")
            self.progressBar_cal.setValue(50)
            self.libcmx.print_ai_calibration()

            if not success:
                self.log.error("全通道最大量程校准异常，退出")
                return  # 出现异常立即退出

            self.log.info("全通道最大量程校准成功")

            # 全通道最小量程校准
            self.log.info(f"板卡槽号 {self.slot_current} 开始全通道最小量程校准")
            self.progressBar_cal.setValue(60)
            success = self.libcmx.calibrate_ai_channels(self.slot_current, channel=255, cal_type="min")
            self.progressBar_cal.setValue(90)
            self.libcmx.print_ai_calibration()

            if not success:
                self.log.error("全通道最小量程校准异常，退出")
                return  # 出现异常立即退出

            self.progressBar_cal.setValue(100)
            self.log.info(f"板卡槽号 {self.slot_current} 全部校准成功")

        except Exception as e:
            self.log.error(f"全部校准失败: {e}")
        finally:
            self.btn_cal_all.setEnabled(True)
            # 校准完成或异常，确保进度条结束状态
            if self.progressBar_cal.value() < 100:
                self.set_progress_color("#F44336")  # 红色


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
