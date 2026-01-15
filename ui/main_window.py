from PySide6.QtWidgets import QMainWindow
from ui.generated.ui_main_window import Ui_MainWindow

class MainWindow(QMainWindow, Ui_MainWindow):
    def __init__(self, controller):
        super().__init__()
        self.controller = controller
        self.setupUi(self)  # 关键

        self._connect_signals()

    def _connect_signals(self):
        self.btn_start.clicked.connect(self.on_start_clicked)

    def on_start_clicked(self):
        self.text_log.append("开始校准...")
