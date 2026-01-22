import sys
from PySide6.QtWidgets import QApplication
from controllers.main_controller import MainController
from ui.main_window import MainWindow

if __name__ == "__main__":
    app = QApplication(sys.argv)

    # 创建控制器
    controller = MainController()

    # 创建主窗口，并把 controller 传入
    main_window = MainWindow(controller)
    main_window.setWindowTitle("G33H 工具 - 校准界面")
    main_window.resize(800, 600)

    # 显示窗口
    main_window.show()

    # 启动事件循环
    sys.exit(app.exec())
