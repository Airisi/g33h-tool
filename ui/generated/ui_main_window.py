# -*- coding: utf-8 -*-

################################################################################
## Form generated from reading UI file 'main_window.ui'
##
## Created by: Qt User Interface Compiler version 6.10.0
##
## WARNING! All changes made in this file will be lost when recompiling UI file!
################################################################################

from PySide6.QtCore import (QCoreApplication, QDate, QDateTime, QLocale,
    QMetaObject, QObject, QPoint, QRect,
    QSize, QTime, QUrl, Qt)
from PySide6.QtGui import (QBrush, QColor, QConicalGradient, QCursor,
    QFont, QFontDatabase, QGradient, QIcon,
    QImage, QKeySequence, QLinearGradient, QPainter,
    QPalette, QPixmap, QRadialGradient, QTransform)
from PySide6.QtWidgets import (QApplication, QDoubleSpinBox, QGridLayout, QHBoxLayout,
    QLabel, QLayout, QLineEdit, QMainWindow,
    QPushButton, QSizePolicy, QStatusBar, QTabWidget,
    QTextEdit, QVBoxLayout, QWidget)

class Ui_MainWindow(object):
    def setupUi(self, MainWindow):
        if not MainWindow.objectName():
            MainWindow.setObjectName(u"MainWindow")
        MainWindow.resize(797, 653)
        self.centralwidget = QWidget(MainWindow)
        self.centralwidget.setObjectName(u"centralwidget")
        self.vboxLayout = QVBoxLayout(self.centralwidget)
        self.vboxLayout.setObjectName(u"vboxLayout")
        self.hboxLayout = QHBoxLayout()
        self.hboxLayout.setObjectName(u"hboxLayout")
        self.le_ip = QLineEdit(self.centralwidget)
        self.le_ip.setObjectName(u"le_ip")
        font = QFont()
        font.setPointSize(11)
        self.le_ip.setFont(font)

        self.hboxLayout.addWidget(self.le_ip)

        self.le_username = QLineEdit(self.centralwidget)
        self.le_username.setObjectName(u"le_username")
        self.le_username.setFont(font)

        self.hboxLayout.addWidget(self.le_username)

        self.le_password = QLineEdit(self.centralwidget)
        self.le_password.setObjectName(u"le_password")
        self.le_password.setFont(font)
        self.le_password.setEchoMode(QLineEdit.EchoMode.Password)

        self.hboxLayout.addWidget(self.le_password)

        self.btn_connect = QPushButton(self.centralwidget)
        self.btn_connect.setObjectName(u"btn_connect")
        self.btn_connect.setFont(font)

        self.hboxLayout.addWidget(self.btn_connect)

        self.btn_disconnect = QPushButton(self.centralwidget)
        self.btn_disconnect.setObjectName(u"btn_disconnect")
        self.btn_disconnect.setFont(font)

        self.hboxLayout.addWidget(self.btn_disconnect)


        self.vboxLayout.addLayout(self.hboxLayout)

        self.tabWidget = QTabWidget(self.centralwidget)
        self.tabWidget.setObjectName(u"tabWidget")
        self.tabWidget.setFont(font)
        self.tab_calibration = QWidget()
        self.tab_calibration.setObjectName(u"tab_calibration")
        self.vboxLayout1 = QVBoxLayout(self.tab_calibration)
        self.vboxLayout1.setObjectName(u"vboxLayout1")
        self.grid_channels = QGridLayout()
        self.grid_channels.setObjectName(u"grid_channels")
        self.grid_channels.setSizeConstraint(QLayout.SizeConstraint.SetDefaultConstraint)
        self.grid_channels.setVerticalSpacing(6)
        self.lbl_va_meas_val = QLabel(self.tab_calibration)
        self.lbl_va_meas_val.setObjectName(u"lbl_va_meas_val")
        self.lbl_va_meas_val.setFont(font)
        self.lbl_va_meas_val.setAlignment(Qt.AlignmentFlag.AlignCenter)

        self.grid_channels.addWidget(self.lbl_va_meas_val, 1, 3, 1, 1)

        self.lbl_vb_meas_phase = QLabel(self.tab_calibration)
        self.lbl_vb_meas_phase.setObjectName(u"lbl_vb_meas_phase")
        self.lbl_vb_meas_phase.setFont(font)
        self.lbl_vb_meas_phase.setAlignment(Qt.AlignmentFlag.AlignCenter)

        self.grid_channels.addWidget(self.lbl_vb_meas_phase, 2, 6, 1, 1)

        self.lbl_vc_ref_val = QLabel(self.tab_calibration)
        self.lbl_vc_ref_val.setObjectName(u"lbl_vc_ref_val")
        self.lbl_vc_ref_val.setFont(font)
        self.lbl_vc_ref_val.setAlignment(Qt.AlignmentFlag.AlignCenter)

        self.grid_channels.addWidget(self.lbl_vc_ref_val, 3, 1, 1, 1)

        self.label = QLabel(self.tab_calibration)
        self.label.setObjectName(u"label")
        self.label.setFont(font)
        self.label.setAlignment(Qt.AlignmentFlag.AlignCenter)

        self.grid_channels.addWidget(self.label, 0, 2, 1, 1)

        self.btn_ia_cal = QPushButton(self.tab_calibration)
        self.btn_ia_cal.setObjectName(u"btn_ia_cal")
        self.btn_ia_cal.setFont(font)

        self.grid_channels.addWidget(self.btn_ia_cal, 4, 7, 1, 1)

        self.ds_ia_set_val = QDoubleSpinBox(self.tab_calibration)
        self.ds_ia_set_val.setObjectName(u"ds_ia_set_val")
        self.ds_ia_set_val.setFont(font)
        self.ds_ia_set_val.setAlignment(Qt.AlignmentFlag.AlignRight|Qt.AlignmentFlag.AlignTrailing|Qt.AlignmentFlag.AlignVCenter)
        self.ds_ia_set_val.setDecimals(4)
        self.ds_ia_set_val.setMinimum(0.000000000000000)
        self.ds_ia_set_val.setMaximum(99.989999999999995)
        self.ds_ia_set_val.setSingleStep(0.001000000000000)
        self.ds_ia_set_val.setValue(5.000000000000000)

        self.grid_channels.addWidget(self.ds_ia_set_val, 4, 2, 1, 1)

        self.lbl_ib_ref_val = QLabel(self.tab_calibration)
        self.lbl_ib_ref_val.setObjectName(u"lbl_ib_ref_val")
        self.lbl_ib_ref_val.setFont(font)
        self.lbl_ib_ref_val.setAlignment(Qt.AlignmentFlag.AlignCenter)

        self.grid_channels.addWidget(self.lbl_ib_ref_val, 5, 1, 1, 1)

        self.label1 = QLabel(self.tab_calibration)
        self.label1.setObjectName(u"label1")
        self.label1.setFont(font)
        self.label1.setAlignment(Qt.AlignmentFlag.AlignCenter)

        self.grid_channels.addWidget(self.label1, 5, 0, 1, 1)

        self.label2 = QLabel(self.tab_calibration)
        self.label2.setObjectName(u"label2")
        self.label2.setFont(font)
        self.label2.setAlignment(Qt.AlignmentFlag.AlignCenter)

        self.grid_channels.addWidget(self.label2, 6, 0, 1, 1)

        self.label3 = QLabel(self.tab_calibration)
        self.label3.setObjectName(u"label3")
        self.label3.setFont(font)
        self.label3.setAlignment(Qt.AlignmentFlag.AlignCenter)

        self.grid_channels.addWidget(self.label3, 0, 5, 1, 1)

        self.ds_ia_set_phase = QDoubleSpinBox(self.tab_calibration)
        self.ds_ia_set_phase.setObjectName(u"ds_ia_set_phase")
        self.ds_ia_set_phase.setFont(font)
        self.ds_ia_set_phase.setAlignment(Qt.AlignmentFlag.AlignRight|Qt.AlignmentFlag.AlignTrailing|Qt.AlignmentFlag.AlignVCenter)
        self.ds_ia_set_phase.setDecimals(4)
        self.ds_ia_set_phase.setMinimum(-180.000000000000000)
        self.ds_ia_set_phase.setMaximum(180.000000000000000)
        self.ds_ia_set_phase.setSingleStep(0.001000000000000)

        self.grid_channels.addWidget(self.ds_ia_set_phase, 4, 5, 1, 1)

        self.ds_va_set_val = QDoubleSpinBox(self.tab_calibration)
        self.ds_va_set_val.setObjectName(u"ds_va_set_val")
        self.ds_va_set_val.setFont(font)
        self.ds_va_set_val.setAlignment(Qt.AlignmentFlag.AlignRight|Qt.AlignmentFlag.AlignTrailing|Qt.AlignmentFlag.AlignVCenter)
        self.ds_va_set_val.setDecimals(4)
        self.ds_va_set_val.setMinimum(0.000000000000000)
        self.ds_va_set_val.setSingleStep(0.001000000000000)

        self.grid_channels.addWidget(self.ds_va_set_val, 1, 2, 1, 1)

        self.label4 = QLabel(self.tab_calibration)
        self.label4.setObjectName(u"label4")
        self.label4.setFont(font)
        self.label4.setAlignment(Qt.AlignmentFlag.AlignCenter)

        self.grid_channels.addWidget(self.label4, 0, 0, 1, 1)

        self.lbl_va_meas_phase = QLabel(self.tab_calibration)
        self.lbl_va_meas_phase.setObjectName(u"lbl_va_meas_phase")
        self.lbl_va_meas_phase.setFont(font)
        self.lbl_va_meas_phase.setAlignment(Qt.AlignmentFlag.AlignCenter)

        self.grid_channels.addWidget(self.lbl_va_meas_phase, 1, 6, 1, 1)

        self.lbl_ia_ref_phase = QLabel(self.tab_calibration)
        self.lbl_ia_ref_phase.setObjectName(u"lbl_ia_ref_phase")
        self.lbl_ia_ref_phase.setFont(font)
        self.lbl_ia_ref_phase.setAlignment(Qt.AlignmentFlag.AlignCenter)

        self.grid_channels.addWidget(self.lbl_ia_ref_phase, 4, 4, 1, 1)

        self.lbl_ib_ref_phase = QLabel(self.tab_calibration)
        self.lbl_ib_ref_phase.setObjectName(u"lbl_ib_ref_phase")
        self.lbl_ib_ref_phase.setFont(font)
        self.lbl_ib_ref_phase.setAlignment(Qt.AlignmentFlag.AlignCenter)

        self.grid_channels.addWidget(self.lbl_ib_ref_phase, 5, 4, 1, 1)

        self.ds_ic_set_val = QDoubleSpinBox(self.tab_calibration)
        self.ds_ic_set_val.setObjectName(u"ds_ic_set_val")
        self.ds_ic_set_val.setFont(font)
        self.ds_ic_set_val.setAlignment(Qt.AlignmentFlag.AlignRight|Qt.AlignmentFlag.AlignTrailing|Qt.AlignmentFlag.AlignVCenter)
        self.ds_ic_set_val.setDecimals(4)
        self.ds_ic_set_val.setMinimum(0.000000000000000)
        self.ds_ic_set_val.setMaximum(99.989999999999995)
        self.ds_ic_set_val.setSingleStep(0.001000000000000)
        self.ds_ic_set_val.setValue(5.000000000000000)

        self.grid_channels.addWidget(self.ds_ic_set_val, 6, 2, 1, 1)

        self.lbl_vc_meas_val = QLabel(self.tab_calibration)
        self.lbl_vc_meas_val.setObjectName(u"lbl_vc_meas_val")
        self.lbl_vc_meas_val.setFont(font)
        self.lbl_vc_meas_val.setAlignment(Qt.AlignmentFlag.AlignCenter)

        self.grid_channels.addWidget(self.lbl_vc_meas_val, 3, 3, 1, 1)

        self.label5 = QLabel(self.tab_calibration)
        self.label5.setObjectName(u"label5")
        self.label5.setFont(font)
        self.label5.setAlignment(Qt.AlignmentFlag.AlignCenter)

        self.grid_channels.addWidget(self.label5, 0, 4, 1, 1)

        self.lbl_vc_ref_phase = QLabel(self.tab_calibration)
        self.lbl_vc_ref_phase.setObjectName(u"lbl_vc_ref_phase")
        self.lbl_vc_ref_phase.setFont(font)
        self.lbl_vc_ref_phase.setAlignment(Qt.AlignmentFlag.AlignCenter)

        self.grid_channels.addWidget(self.lbl_vc_ref_phase, 3, 4, 1, 1)

        self.btn_vc_cal = QPushButton(self.tab_calibration)
        self.btn_vc_cal.setObjectName(u"btn_vc_cal")
        self.btn_vc_cal.setFont(font)

        self.grid_channels.addWidget(self.btn_vc_cal, 3, 7, 1, 1)

        self.lbl_ia_meas_phase = QLabel(self.tab_calibration)
        self.lbl_ia_meas_phase.setObjectName(u"lbl_ia_meas_phase")
        self.lbl_ia_meas_phase.setFont(font)
        self.lbl_ia_meas_phase.setAlignment(Qt.AlignmentFlag.AlignCenter)

        self.grid_channels.addWidget(self.lbl_ia_meas_phase, 4, 6, 1, 1)

        self.label6 = QLabel(self.tab_calibration)
        self.label6.setObjectName(u"label6")
        self.label6.setFont(font)
        self.label6.setAlignment(Qt.AlignmentFlag.AlignCenter)

        self.grid_channels.addWidget(self.label6, 0, 1, 1, 1)

        self.lbl_va_ref_phase = QLabel(self.tab_calibration)
        self.lbl_va_ref_phase.setObjectName(u"lbl_va_ref_phase")
        self.lbl_va_ref_phase.setFont(font)
        self.lbl_va_ref_phase.setAlignment(Qt.AlignmentFlag.AlignCenter)

        self.grid_channels.addWidget(self.lbl_va_ref_phase, 1, 4, 1, 1)

        self.lbl_ic_ref_val = QLabel(self.tab_calibration)
        self.lbl_ic_ref_val.setObjectName(u"lbl_ic_ref_val")
        self.lbl_ic_ref_val.setFont(font)
        self.lbl_ic_ref_val.setAlignment(Qt.AlignmentFlag.AlignCenter)

        self.grid_channels.addWidget(self.lbl_ic_ref_val, 6, 1, 1, 1)

        self.btn_ic_cal = QPushButton(self.tab_calibration)
        self.btn_ic_cal.setObjectName(u"btn_ic_cal")
        self.btn_ic_cal.setFont(font)

        self.grid_channels.addWidget(self.btn_ic_cal, 6, 7, 1, 1)

        self.label7 = QLabel(self.tab_calibration)
        self.label7.setObjectName(u"label7")
        self.label7.setFont(font)
        self.label7.setAlignment(Qt.AlignmentFlag.AlignCenter)

        self.grid_channels.addWidget(self.label7, 3, 0, 1, 1)

        self.btn_ib_cal = QPushButton(self.tab_calibration)
        self.btn_ib_cal.setObjectName(u"btn_ib_cal")
        self.btn_ib_cal.setFont(font)

        self.grid_channels.addWidget(self.btn_ib_cal, 5, 7, 1, 1)

        self.lbl_vb_ref_val = QLabel(self.tab_calibration)
        self.lbl_vb_ref_val.setObjectName(u"lbl_vb_ref_val")
        self.lbl_vb_ref_val.setFont(font)
        self.lbl_vb_ref_val.setAlignment(Qt.AlignmentFlag.AlignCenter)

        self.grid_channels.addWidget(self.lbl_vb_ref_val, 2, 1, 1, 1)

        self.btn_va_cal = QPushButton(self.tab_calibration)
        self.btn_va_cal.setObjectName(u"btn_va_cal")
        self.btn_va_cal.setFont(font)

        self.grid_channels.addWidget(self.btn_va_cal, 1, 7, 1, 1)

        self.ds_vc_set_val = QDoubleSpinBox(self.tab_calibration)
        self.ds_vc_set_val.setObjectName(u"ds_vc_set_val")
        self.ds_vc_set_val.setFont(font)
        self.ds_vc_set_val.setAlignment(Qt.AlignmentFlag.AlignRight|Qt.AlignmentFlag.AlignTrailing|Qt.AlignmentFlag.AlignVCenter)
        self.ds_vc_set_val.setDecimals(4)
        self.ds_vc_set_val.setMinimum(0.000000000000000)
        self.ds_vc_set_val.setSingleStep(0.001000000000000)

        self.grid_channels.addWidget(self.ds_vc_set_val, 3, 2, 1, 1)

        self.label8 = QLabel(self.tab_calibration)
        self.label8.setObjectName(u"label8")
        self.label8.setFont(font)
        self.label8.setAlignment(Qt.AlignmentFlag.AlignCenter)

        self.grid_channels.addWidget(self.label8, 2, 0, 1, 1)

        self.ds_vb_set_val = QDoubleSpinBox(self.tab_calibration)
        self.ds_vb_set_val.setObjectName(u"ds_vb_set_val")
        self.ds_vb_set_val.setFont(font)
        self.ds_vb_set_val.setAlignment(Qt.AlignmentFlag.AlignRight|Qt.AlignmentFlag.AlignTrailing|Qt.AlignmentFlag.AlignVCenter)
        self.ds_vb_set_val.setDecimals(4)
        self.ds_vb_set_val.setMinimum(0.000000000000000)
        self.ds_vb_set_val.setSingleStep(0.001000000000000)

        self.grid_channels.addWidget(self.ds_vb_set_val, 2, 2, 1, 1)

        self.label9 = QLabel(self.tab_calibration)
        self.label9.setObjectName(u"label9")
        self.label9.setFont(font)
        self.label9.setAlignment(Qt.AlignmentFlag.AlignCenter)

        self.grid_channels.addWidget(self.label9, 4, 0, 1, 1)

        self.ds_vc_set_phase = QDoubleSpinBox(self.tab_calibration)
        self.ds_vc_set_phase.setObjectName(u"ds_vc_set_phase")
        self.ds_vc_set_phase.setFont(font)
        self.ds_vc_set_phase.setAlignment(Qt.AlignmentFlag.AlignRight|Qt.AlignmentFlag.AlignTrailing|Qt.AlignmentFlag.AlignVCenter)
        self.ds_vc_set_phase.setDecimals(4)
        self.ds_vc_set_phase.setMinimum(-180.000000000000000)
        self.ds_vc_set_phase.setMaximum(180.000000000000000)
        self.ds_vc_set_phase.setSingleStep(0.001000000000000)
        self.ds_vc_set_phase.setValue(120.000000000000000)

        self.grid_channels.addWidget(self.ds_vc_set_phase, 3, 5, 1, 1)

        self.lbl_va_ref_val = QLabel(self.tab_calibration)
        self.lbl_va_ref_val.setObjectName(u"lbl_va_ref_val")
        self.lbl_va_ref_val.setFont(font)
        self.lbl_va_ref_val.setAlignment(Qt.AlignmentFlag.AlignCenter)

        self.grid_channels.addWidget(self.lbl_va_ref_val, 1, 1, 1, 1)

        self.ds_ic_set_phase = QDoubleSpinBox(self.tab_calibration)
        self.ds_ic_set_phase.setObjectName(u"ds_ic_set_phase")
        self.ds_ic_set_phase.setFont(font)
        self.ds_ic_set_phase.setAlignment(Qt.AlignmentFlag.AlignRight|Qt.AlignmentFlag.AlignTrailing|Qt.AlignmentFlag.AlignVCenter)
        self.ds_ic_set_phase.setDecimals(4)
        self.ds_ic_set_phase.setMinimum(-180.000000000000000)
        self.ds_ic_set_phase.setMaximum(180.000000000000000)
        self.ds_ic_set_phase.setSingleStep(0.001000000000000)
        self.ds_ic_set_phase.setValue(120.000000000000000)

        self.grid_channels.addWidget(self.ds_ic_set_phase, 6, 5, 1, 1)

        self.lbl_vb_ref_phase = QLabel(self.tab_calibration)
        self.lbl_vb_ref_phase.setObjectName(u"lbl_vb_ref_phase")
        self.lbl_vb_ref_phase.setFont(font)
        self.lbl_vb_ref_phase.setAlignment(Qt.AlignmentFlag.AlignCenter)

        self.grid_channels.addWidget(self.lbl_vb_ref_phase, 2, 4, 1, 1)

        self.ds_ib_set_val = QDoubleSpinBox(self.tab_calibration)
        self.ds_ib_set_val.setObjectName(u"ds_ib_set_val")
        self.ds_ib_set_val.setFont(font)
        self.ds_ib_set_val.setAlignment(Qt.AlignmentFlag.AlignRight|Qt.AlignmentFlag.AlignTrailing|Qt.AlignmentFlag.AlignVCenter)
        self.ds_ib_set_val.setDecimals(4)
        self.ds_ib_set_val.setMinimum(0.000000000000000)
        self.ds_ib_set_val.setMaximum(99.989999999999995)
        self.ds_ib_set_val.setSingleStep(0.001000000000000)
        self.ds_ib_set_val.setValue(5.000000000000000)

        self.grid_channels.addWidget(self.ds_ib_set_val, 5, 2, 1, 1)

        self.lbl_ib_meas_val = QLabel(self.tab_calibration)
        self.lbl_ib_meas_val.setObjectName(u"lbl_ib_meas_val")
        self.lbl_ib_meas_val.setFont(font)
        self.lbl_ib_meas_val.setAlignment(Qt.AlignmentFlag.AlignCenter)

        self.grid_channels.addWidget(self.lbl_ib_meas_val, 5, 3, 1, 1)

        self.lbl_ib_meas_phase = QLabel(self.tab_calibration)
        self.lbl_ib_meas_phase.setObjectName(u"lbl_ib_meas_phase")
        self.lbl_ib_meas_phase.setFont(font)
        self.lbl_ib_meas_phase.setAlignment(Qt.AlignmentFlag.AlignCenter)

        self.grid_channels.addWidget(self.lbl_ib_meas_phase, 5, 6, 1, 1)

        self.label10 = QLabel(self.tab_calibration)
        self.label10.setObjectName(u"label10")
        self.label10.setFont(font)
        self.label10.setAlignment(Qt.AlignmentFlag.AlignCenter)

        self.grid_channels.addWidget(self.label10, 1, 0, 1, 1)

        self.ds_va_set_phase = QDoubleSpinBox(self.tab_calibration)
        self.ds_va_set_phase.setObjectName(u"ds_va_set_phase")
        self.ds_va_set_phase.setFont(font)
        self.ds_va_set_phase.setAlignment(Qt.AlignmentFlag.AlignRight|Qt.AlignmentFlag.AlignTrailing|Qt.AlignmentFlag.AlignVCenter)
        self.ds_va_set_phase.setDecimals(4)
        self.ds_va_set_phase.setMinimum(-180.000000000000000)
        self.ds_va_set_phase.setMaximum(180.000000000000000)
        self.ds_va_set_phase.setSingleStep(0.001000000000000)

        self.grid_channels.addWidget(self.ds_va_set_phase, 1, 5, 1, 1)

        self.lbl_vc_meas_phase = QLabel(self.tab_calibration)
        self.lbl_vc_meas_phase.setObjectName(u"lbl_vc_meas_phase")
        self.lbl_vc_meas_phase.setFont(font)
        self.lbl_vc_meas_phase.setAlignment(Qt.AlignmentFlag.AlignCenter)

        self.grid_channels.addWidget(self.lbl_vc_meas_phase, 3, 6, 1, 1)

        self.label11 = QLabel(self.tab_calibration)
        self.label11.setObjectName(u"label11")
        self.label11.setFont(font)
        self.label11.setAlignment(Qt.AlignmentFlag.AlignCenter)

        self.grid_channels.addWidget(self.label11, 0, 6, 1, 1)

        self.lbl_ia_ref_val = QLabel(self.tab_calibration)
        self.lbl_ia_ref_val.setObjectName(u"lbl_ia_ref_val")
        self.lbl_ia_ref_val.setFont(font)
        self.lbl_ia_ref_val.setAlignment(Qt.AlignmentFlag.AlignCenter)

        self.grid_channels.addWidget(self.lbl_ia_ref_val, 4, 1, 1, 1)

        self.lbl_ic_ref_phase = QLabel(self.tab_calibration)
        self.lbl_ic_ref_phase.setObjectName(u"lbl_ic_ref_phase")
        self.lbl_ic_ref_phase.setFont(font)
        self.lbl_ic_ref_phase.setAlignment(Qt.AlignmentFlag.AlignCenter)

        self.grid_channels.addWidget(self.lbl_ic_ref_phase, 6, 4, 1, 1)

        self.ds_vb_set_phase = QDoubleSpinBox(self.tab_calibration)
        self.ds_vb_set_phase.setObjectName(u"ds_vb_set_phase")
        self.ds_vb_set_phase.setFont(font)
        self.ds_vb_set_phase.setAlignment(Qt.AlignmentFlag.AlignRight|Qt.AlignmentFlag.AlignTrailing|Qt.AlignmentFlag.AlignVCenter)
        self.ds_vb_set_phase.setDecimals(4)
        self.ds_vb_set_phase.setMinimum(-180.000000000000000)
        self.ds_vb_set_phase.setMaximum(180.000000000000000)
        self.ds_vb_set_phase.setSingleStep(0.001000000000000)
        self.ds_vb_set_phase.setValue(-120.000000000000000)

        self.grid_channels.addWidget(self.ds_vb_set_phase, 2, 5, 1, 1)

        self.lbl_ic_meas_phase = QLabel(self.tab_calibration)
        self.lbl_ic_meas_phase.setObjectName(u"lbl_ic_meas_phase")
        self.lbl_ic_meas_phase.setFont(font)
        self.lbl_ic_meas_phase.setAlignment(Qt.AlignmentFlag.AlignCenter)

        self.grid_channels.addWidget(self.lbl_ic_meas_phase, 6, 6, 1, 1)

        self.lbl_ic_meas_val = QLabel(self.tab_calibration)
        self.lbl_ic_meas_val.setObjectName(u"lbl_ic_meas_val")
        self.lbl_ic_meas_val.setFont(font)
        self.lbl_ic_meas_val.setAlignment(Qt.AlignmentFlag.AlignCenter)

        self.grid_channels.addWidget(self.lbl_ic_meas_val, 6, 3, 1, 1)

        self.lbl_ia_meas_val = QLabel(self.tab_calibration)
        self.lbl_ia_meas_val.setObjectName(u"lbl_ia_meas_val")
        self.lbl_ia_meas_val.setFont(font)
        self.lbl_ia_meas_val.setAlignment(Qt.AlignmentFlag.AlignCenter)

        self.grid_channels.addWidget(self.lbl_ia_meas_val, 4, 3, 1, 1)

        self.ds_ib_set_phase = QDoubleSpinBox(self.tab_calibration)
        self.ds_ib_set_phase.setObjectName(u"ds_ib_set_phase")
        self.ds_ib_set_phase.setFont(font)
        self.ds_ib_set_phase.setAlignment(Qt.AlignmentFlag.AlignRight|Qt.AlignmentFlag.AlignTrailing|Qt.AlignmentFlag.AlignVCenter)
        self.ds_ib_set_phase.setDecimals(4)
        self.ds_ib_set_phase.setMinimum(-180.000000000000000)
        self.ds_ib_set_phase.setMaximum(180.000000000000000)
        self.ds_ib_set_phase.setSingleStep(0.001000000000000)
        self.ds_ib_set_phase.setValue(-120.000000000000000)

        self.grid_channels.addWidget(self.ds_ib_set_phase, 5, 5, 1, 1)

        self.label12 = QLabel(self.tab_calibration)
        self.label12.setObjectName(u"label12")
        self.label12.setFont(font)
        self.label12.setAlignment(Qt.AlignmentFlag.AlignCenter)

        self.grid_channels.addWidget(self.label12, 0, 3, 1, 1)

        self.btn_vb_cal = QPushButton(self.tab_calibration)
        self.btn_vb_cal.setObjectName(u"btn_vb_cal")
        self.btn_vb_cal.setFont(font)

        self.grid_channels.addWidget(self.btn_vb_cal, 2, 7, 1, 1)

        self.lbl_vb_meas_val = QLabel(self.tab_calibration)
        self.lbl_vb_meas_val.setObjectName(u"lbl_vb_meas_val")
        self.lbl_vb_meas_val.setFont(font)
        self.lbl_vb_meas_val.setAlignment(Qt.AlignmentFlag.AlignCenter)

        self.grid_channels.addWidget(self.lbl_vb_meas_val, 2, 3, 1, 1)

        self.btn_auto_all = QPushButton(self.tab_calibration)
        self.btn_auto_all.setObjectName(u"btn_auto_all")
        self.btn_auto_all.setFont(font)

        self.grid_channels.addWidget(self.btn_auto_all, 0, 7, 1, 1)


        self.vboxLayout1.addLayout(self.grid_channels)

        self.tabWidget.addTab(self.tab_calibration, "")
        self.tab_log = QWidget()
        self.tab_log.setObjectName(u"tab_log")
        self.vboxLayout2 = QVBoxLayout(self.tab_log)
        self.vboxLayout2.setObjectName(u"vboxLayout2")
        self.te_log = QTextEdit(self.tab_log)
        self.te_log.setObjectName(u"te_log")
        self.te_log.setReadOnly(True)

        self.vboxLayout2.addWidget(self.te_log)

        self.tabWidget.addTab(self.tab_log, "")

        self.vboxLayout.addWidget(self.tabWidget)

        MainWindow.setCentralWidget(self.centralwidget)
        self.statusbar = QStatusBar(MainWindow)
        self.statusbar.setObjectName(u"statusbar")
        MainWindow.setStatusBar(self.statusbar)

        self.retranslateUi(MainWindow)

        self.tabWidget.setCurrentIndex(0)


        QMetaObject.connectSlotsByName(MainWindow)
    # setupUi

    def retranslateUi(self, MainWindow):
        MainWindow.setWindowTitle(QCoreApplication.translate("MainWindow", u"\u4e09\u76f8\u7535\u677f\u5361\u6821\u51c6\u5de5\u5177", None))
        self.le_ip.setText(QCoreApplication.translate("MainWindow", u"192.168.64.229", None))
        self.le_ip.setPlaceholderText(QCoreApplication.translate("MainWindow", u"IP", None))
        self.le_username.setText(QCoreApplication.translate("MainWindow", u"root", None))
        self.le_username.setPlaceholderText(QCoreApplication.translate("MainWindow", u"\u7528\u6237\u540d", None))
        self.le_password.setText(QCoreApplication.translate("MainWindow", u"ht123", None))
        self.le_password.setPlaceholderText(QCoreApplication.translate("MainWindow", u"\u5bc6\u7801", None))
        self.btn_connect.setText(QCoreApplication.translate("MainWindow", u"\u8fde\u63a5", None))
        self.btn_disconnect.setText(QCoreApplication.translate("MainWindow", u"\u65ad\u5f00", None))
        self.lbl_vc_ref_val.setText(QCoreApplication.translate("MainWindow", u"57.7350 V", None))
        self.label.setText(QCoreApplication.translate("MainWindow", u"\u8bbe\u7f6e\u503c", None))
        self.btn_ia_cal.setText(QCoreApplication.translate("MainWindow", u"\u6821\u51c6", None))
        self.lbl_ib_ref_val.setText(QCoreApplication.translate("MainWindow", u"5.0000 A", None))
        self.label1.setText(QCoreApplication.translate("MainWindow", u"Ib", None))
        self.label2.setText(QCoreApplication.translate("MainWindow", u"Ic", None))
        self.label3.setText(QCoreApplication.translate("MainWindow", u"\u8bbe\u7f6e\u76f8\u4f4d(\u00b0)", None))
        self.label4.setText(QCoreApplication.translate("MainWindow", u"\u901a\u9053", None))
        self.lbl_ia_ref_phase.setText(QCoreApplication.translate("MainWindow", u"0.0000 \u00b0", None))
        self.lbl_ib_ref_phase.setText(QCoreApplication.translate("MainWindow", u"-120.0000 \u00b0", None))
        self.label5.setText(QCoreApplication.translate("MainWindow", u"\u53c2\u8003\u76f8\u4f4d(\u00b0)", None))
        self.lbl_vc_ref_phase.setText(QCoreApplication.translate("MainWindow", u"120.0000 \u00b0", None))
        self.btn_vc_cal.setText(QCoreApplication.translate("MainWindow", u"\u6821\u51c6", None))
        self.label6.setText(QCoreApplication.translate("MainWindow", u"\u53c2\u8003\u503c", None))
        self.lbl_va_ref_phase.setText(QCoreApplication.translate("MainWindow", u"0.0000 \u00b0", None))
        self.lbl_ic_ref_val.setText(QCoreApplication.translate("MainWindow", u"5.0000 A", None))
        self.btn_ic_cal.setText(QCoreApplication.translate("MainWindow", u"\u6821\u51c6", None))
        self.label7.setText(QCoreApplication.translate("MainWindow", u"Uc", None))
        self.btn_ib_cal.setText(QCoreApplication.translate("MainWindow", u"\u6821\u51c6", None))
        self.lbl_vb_ref_val.setText(QCoreApplication.translate("MainWindow", u"57.7350 V", None))
        self.btn_va_cal.setText(QCoreApplication.translate("MainWindow", u"\u6821\u51c6", None))
        self.label8.setText(QCoreApplication.translate("MainWindow", u"Ub", None))
        self.label9.setText(QCoreApplication.translate("MainWindow", u"Ia", None))
        self.lbl_va_ref_val.setText(QCoreApplication.translate("MainWindow", u"57.7350 V", None))
        self.lbl_vb_ref_phase.setText(QCoreApplication.translate("MainWindow", u"-120.0000 \u00b0", None))
        self.label10.setText(QCoreApplication.translate("MainWindow", u"Ua", None))
        self.label11.setText(QCoreApplication.translate("MainWindow", u"\u5b9e\u9645\u76f8\u4f4d(\u00b0)", None))
        self.lbl_ia_ref_val.setText(QCoreApplication.translate("MainWindow", u"5.0000 A", None))
        self.lbl_ic_ref_phase.setText(QCoreApplication.translate("MainWindow", u"120.0000 \u00b0", None))
        self.label12.setText(QCoreApplication.translate("MainWindow", u"\u5b9e\u9645\u503c", None))
        self.btn_vb_cal.setText(QCoreApplication.translate("MainWindow", u"\u6821\u51c6", None))
        self.btn_auto_all.setText(QCoreApplication.translate("MainWindow", u"\u6821\u51c6\u5168\u90e8", None))
        self.tabWidget.setTabText(self.tabWidget.indexOf(self.tab_calibration), QCoreApplication.translate("MainWindow", u"\u6821\u51c6", None))
        self.tabWidget.setTabText(self.tabWidget.indexOf(self.tab_log), QCoreApplication.translate("MainWindow", u"\u65e5\u5fd7", None))
    # retranslateUi

