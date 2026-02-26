import os
import sys

from PySide6 import QtGui
from PySide6.QtWidgets import QApplication
from ui.main_window import MainWindow

APP_VERSION = "1.0.0"

if __name__ == "__main__":
    app = QApplication(sys.argv)

    basedir = os.path.dirname(__file__)
    app.setWindowIcon(QtGui.QIcon(os.path.join(basedir, './image/logo.ico')))

    # 创建主窗口
    main_window = MainWindow()
    main_window.setWindowTitle("G33H 校准工具")
    main_window.resize(800, 600)

    try:
        base_path = sys._MEIPASS
    except AttributeError:
        base_path = os.path.abspath(".")
    bg = os.path.normpath(os.path.join(base_path, 'image/bg.jpg')).replace('\\', '/')
    main_window.setStyleSheet(f"#MainWindow{{border-image:url({bg})}}")

    # 显示窗口
    main_window.show()

    # 启动事件循环
    sys.exit(app.exec())
