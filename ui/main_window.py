# ui/main_window_logic.py
import re

from PySide6.QtCore import Qt
from PySide6.QtGui import QTextCursor, QTextCharFormat, QColor, QAction
from PySide6.QtWidgets import QMainWindow, QApplication, QStyle

from ui.generated.ui_main_window import Ui_MainWindow
from controllers.main_controller import MainController
from services.ssh_service import SSHService

class MainWindow(QMainWindow, Ui_MainWindow):
    def __init__(self, controller: MainController):
        super().__init__()
        self.controller = controller
        self.setupUi(self)

        # 初始化日志状态
        self._last_log_tpl = None
        self._last_log_pos = None

        # 设置日志右键菜单
        self.tb_log.setContextMenuPolicy(Qt.CustomContextMenu)
        self.tb_log.customContextMenuRequested.connect(self.show_log_context_menu)

        # 绑定按钮
        self.btn_connect.clicked.connect(self.on_connect_clicked)
        self.btn_disconnect.clicked.connect(self.on_disconnect_clicked)

        # 创建 SSHService 绑定 SSH 信号
        self.ssh = SSHService()
        self.ssh.on_connected = self.on_ssh_connected
        self.ssh.on_disconnected = self.on_ssh_disconnected
        self.ssh.on_reconnecting = self.on_ssh_reconnecting

        # 注入 MainController
        self.controller.set_view(self)
        self.controller.set_ssh(self.ssh)

        # 自动加载配置
        config = self.controller.load_ssh_config()
        if config:
            self.le_ip.setText(config.get("host", ""))
            self.le_username.setText(config.get("username", ""))
            self.le_password.setText(config.get("password", ""))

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

    # ===== 按钮回调 =====
    def on_connect_clicked(self):
        self.btn_connect.setEnabled(False)
        self.btn_disconnect.setEnabled(True)
        host = self.le_ip.text().strip()
        username = self.le_username.text().strip()
        password = self.le_password.text().strip()
        self.controller.connect_device(host, username, password)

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

    def on_ssh_disconnected(self, reason):
        self.set_ssh_status("已断开", "#e74c3c")  # 红色
        self.append_log(f"SSH 异常断开：{reason}", "#e74c3c")
        self.btn_connect.setEnabled(True)
        self.btn_disconnect.setEnabled(False)

    def on_ssh_reconnecting(self, attempt):
        self.set_ssh_status("连接中", "#f39c12")  # 橙色
        self.append_log(f"SSH 连接中，第 {attempt} 次尝试", "#f39c12")

    def append_log(self, text, color="#ffffff"):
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
