import sys
from PySide6.QtWidgets import QApplication
from ui.main_window import MainWindow

APP_VERSION = "1.0.0"

if __name__ == "__main__":
    app = QApplication(sys.argv)

    # 创建主窗口
    main_window = MainWindow()
    main_window.setWindowTitle("G33H 工具 - 校准界面")
    main_window.resize(800, 600)

    # 显示窗口
    main_window.show()

    # 启动事件循环
    sys.exit(app.exec())
