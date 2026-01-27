import re
from PySide6.QtCore import Qt
from PySide6.QtGui import (
    QTextCursor, QTextCharFormat, QColor,
    QAction, QGuiApplication
)
from PySide6.QtWidgets import QApplication, QStyle


class LogManager:
    """
    统一日志管理：
    - 追加日志（错误 / 警告 / 调试）
    - 合并重复日志
    - 右键菜单（清空）
    """

    COLOR_ERROR = "#e74c3c"   # 红色：表示错误或异常
    COLOR_WARN  = "#f39c12"   # 橙色：表示警告或提示
    COLOR_DEBUG = "#2c3e50"   # 深蓝色：表示调试信息
    COLOR_INFO  = "#2ecc71"   # 绿色：表示成功或普通信息

    def __init__(self, text_browser):
        self.tb_log = text_browser

        self._last_log_tpl = None
        self._last_log_pos = None

        self._init_context_menu()

    # ================== 右键菜单 ==================
    def _init_context_menu(self):
        self.tb_log.setContextMenuPolicy(Qt.CustomContextMenu)
        self.tb_log.customContextMenuRequested.connect(
            self._show_context_menu
        )

    def _show_context_menu(self, point):
        menu = self.tb_log.createStandardContextMenu()

        trash_icon = QApplication.style().standardIcon(
            QStyle.SP_DialogResetButton
        )

        clear_action = QAction(trash_icon, "Clear All", self.tb_log)
        clear_action.triggered.connect(self.clear)

        menu.addSeparator()
        menu.addAction(clear_action)
        menu.exec(self.tb_log.mapToGlobal(point))

    def clear(self):
        self.tb_log.clear()
        self._last_log_tpl = None
        self._last_log_pos = None

    # ================== 核心日志 ==================
    def _append(self, text, color):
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
            self.tb_log.moveCursor(QTextCursor.End)


        fmt = QTextCharFormat()
        fmt.setForeground(QColor(color))
        cursor.insertText(text + "\n", fmt)

    # ================== 对外接口 ==================
    def error(self, text):
        self._append(text, self.COLOR_ERROR)

    def warning(self, text):
        self._append(text, self.COLOR_WARN)

    def debug(self, text):
        self._append(text, self.COLOR_DEBUG)

    def info(self, text):
        self._append(text, self.COLOR_INFO)
