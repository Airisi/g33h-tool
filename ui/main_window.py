# ui/main_window_logic.py
import json
import os
import re
import threading

from PySide6.QtCore import Qt
from PySide6.QtGui import QTextCursor, QTextCharFormat, QColor, QAction
from PySide6.QtWidgets import QMainWindow, QApplication, QStyle

from ui.generated.ui_main_window import Ui_MainWindow
from services.ssh_service import SSHService
from services.libcmx_service import LibCMXService

class MainWindow(QMainWindow, Ui_MainWindow):

    CONFIG_FILE = "ssh_config.json"

    def __init__(self):
        super().__init__()
        self.setupUi(self)

        # 初始化日志状态
        self._last_log_tpl = None
        self._last_log_pos = None

        # 板卡资源映射表
        self.module_list: list[dict] = []
        self.slot_current = None       # 当前选择的板卡槽号

        # 设置日志右键菜单
        self.tb_log.setContextMenuPolicy(Qt.CustomContextMenu)
        self.tb_log.customContextMenuRequested.connect(self.show_log_context_menu)

        # 绑定按钮
        self.btn_connect.clicked.connect(self.on_connect_clicked)
        self.btn_disconnect.clicked.connect(self.on_disconnect_clicked)
        self.cmb_board_type.currentIndexChanged.connect(self.update_current_board_resource)
        self.btn_refresh_3phase.clicked.connect(self.refresh_3phase_values)

        # 自动加载配置
        config = self.load_ssh_config()
        if config:
            self.le_ip.setText(config.get("host", ""))
            self.le_username.setText(config.get("username", ""))
            self.le_password.setText(config.get("password", ""))

        # 创建 SSHService 绑定 SSH 信号
        self.ssh = SSHService()
        self.ssh.on_connected = self.on_ssh_connected
        self.ssh.on_disconnected = self.on_ssh_disconnected
        self.ssh.on_reconnecting = self.on_ssh_reconnecting

        # 创建 LibCMXService
        self.libcmx = LibCMXService(self.ssh)

    # ===== 日志右键菜单 =====
    def show_log_context_menu(self, point):
        # 获取默认右键菜单
        menu = self.tb_log.createStandardContextMenu()

        # Qt 自带垃圾桶图标
        trash_icon = QApplication.style().standardIcon(QStyle.SP_DialogResetButton)

        # 自定义“清空”动作
        clear_action = QAction(trash_icon, "Clear All", self.tb_log)
        clear_action.triggered.connect(self.tb_log.clear)

        # 添加分隔符和自定义动作
        menu.addSeparator()
        menu.addAction(clear_action)

        # 显示菜单
        menu.exec(self.tb_log.mapToGlobal(point))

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

    def append_log(self, text, color="#000000"):
        tpl = re.sub(r'\d+', '#', text)
        cursor = self.tb_log.textCursor()

        if tpl == self._last_log_tpl and self._last_log_pos is not None:
            cursor.setPosition(self._last_log_pos)
            cursor.select(QTextCursor.LineUnderCursor)
            cursor.removeSelectedText()
            cursor.deleteChar()
        else:
            cursor.movePosition(QTextCursor.End)
            self._last_log_pos = cursor.position()
            self._last_log_tpl = tpl

        fmt = QTextCharFormat()
        fmt.setForeground(QColor(color))
        cursor.insertText(text + "\n", fmt)
        self.tb_log.moveCursor(QTextCursor.End)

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
        self.append_log("用户手动断开 SSH", "#6ec6ff")  # 浅蓝
        self.ssh.close()
        self.set_ssh_status("已断开", "#9e9e9e")  # 浅灰
        self.btn_connect.setEnabled(True)
        self.btn_disconnect.setEnabled(False)

    # ===== SSH 信号回调 =====
    def on_ssh_connected(self):
        self.set_ssh_status("已连接", "#2ecc71")  # 绿色
        self.append_log("SSH 已连接", "#2ecc71")
        self.btn_connect.setEnabled(False)
        self.btn_disconnect.setEnabled(True)

        self.update_libcmx_version()
        self.update_module_info()

    def on_ssh_disconnected(self, reason):
        self.set_ssh_status("已断开", "#e74c3c")  # 红色
        self.append_log(f"SSH 异常断开：{reason}", "#e74c3c")
        self.btn_connect.setEnabled(True)
        self.btn_disconnect.setEnabled(False)

    def on_ssh_reconnecting(self, attempt):
        self.set_ssh_status("连接中", "#f39c12")  # 橙色
        self.append_log(f"SSH 连接中，第 {attempt} 次尝试", "#f39c12")

    def update_libcmx_version(self):
        """
        获取并刷新 libcmx SDK 版本信息
        """
        try:
            version = self.libcmx.get_version()
            self.le_lib_version.setText(f"{version}")
        except Exception as e:
            self.append_log(f"获取 Libcmx 库版本失败: {e}")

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
            self.append_log(f"板卡扫描失败: {e}", color="#ff0000")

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
            self.append_log(f"三相电测量刷新失败: {e}", color="#ff0000")
