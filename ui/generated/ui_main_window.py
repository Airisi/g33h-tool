# -*- coding: utf-8 -*-

################################################################################
## Form generated from reading UI file 'main_window.ui'
##
## Created by: Qt User Interface Compiler version 6.10.1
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
from PySide6.QtWidgets import (QApplication, QComboBox, QDoubleSpinBox, QGridLayout,
    QHBoxLayout, QLabel, QLayout, QLineEdit,
    QMainWindow, QProgressBar, QPushButton, QSizePolicy,
    QSpacerItem, QStatusBar, QTabWidget, QTextBrowser,
    QVBoxLayout, QWidget)

class Ui_MainWindow(object):
    def setupUi(self, MainWindow):
        if not MainWindow.objectName():
            MainWindow.setObjectName(u"MainWindow")
        MainWindow.resize(861, 678)
        self.centralwidget = QWidget(MainWindow)
        self.centralwidget.setObjectName(u"centralwidget")
        self.vboxLayout = QVBoxLayout(self.centralwidget)
        self.vboxLayout.setObjectName(u"vboxLayout")
        self.hl_ssh = QHBoxLayout()
        self.hl_ssh.setObjectName(u"hl_ssh")
        self.hl_ssh.setSizeConstraint(QLayout.SizeConstraint.SetMinimumSize)
        self.lbl_ssh = QLabel(self.centralwidget)
        self.lbl_ssh.setObjectName(u"lbl_ssh")
        font = QFont()
        font.setPointSize(11)
        self.lbl_ssh.setFont(font)

        self.hl_ssh.addWidget(self.lbl_ssh)

        self.le_ip = QLineEdit(self.centralwidget)
        self.le_ip.setObjectName(u"le_ip")
        self.le_ip.setMinimumSize(QSize(130, 0))
        self.le_ip.setFont(font)

        self.hl_ssh.addWidget(self.le_ip)

        self.le_username = QLineEdit(self.centralwidget)
        self.le_username.setObjectName(u"le_username")
        self.le_username.setMinimumSize(QSize(80, 0))
        self.le_username.setFont(font)

        self.hl_ssh.addWidget(self.le_username)

        self.le_password = QLineEdit(self.centralwidget)
        self.le_password.setObjectName(u"le_password")
        self.le_password.setMinimumSize(QSize(80, 0))
        self.le_password.setFont(font)
        self.le_password.setEchoMode(QLineEdit.EchoMode.Password)

        self.hl_ssh.addWidget(self.le_password)

        self.lbl_ssh_status = QLabel(self.centralwidget)
        self.lbl_ssh_status.setObjectName(u"lbl_ssh_status")
        sizePolicy = QSizePolicy(QSizePolicy.Policy.Fixed, QSizePolicy.Policy.Fixed)
        sizePolicy.setHorizontalStretch(0)
        sizePolicy.setVerticalStretch(0)
        sizePolicy.setHeightForWidth(self.lbl_ssh_status.sizePolicy().hasHeightForWidth())
        self.lbl_ssh_status.setSizePolicy(sizePolicy)
        self.lbl_ssh_status.setMinimumSize(QSize(80, 25))
        font1 = QFont()
        font1.setPointSize(9)
        self.lbl_ssh_status.setFont(font1)
        self.lbl_ssh_status.setStyleSheet(u"QLabel {\n"
"	background-color: #9e9e9e;\n"
"    color: white;\n"
"    padding: 4px;\n"
"    border-radius: 3px;\n"
"}\n"
"")
        self.lbl_ssh_status.setAlignment(Qt.AlignmentFlag.AlignCenter)

        self.hl_ssh.addWidget(self.lbl_ssh_status)

        self.btn_connect = QPushButton(self.centralwidget)
        self.btn_connect.setObjectName(u"btn_connect")
        self.btn_connect.setFont(font)

        self.hl_ssh.addWidget(self.btn_connect)

        self.btn_disconnect = QPushButton(self.centralwidget)
        self.btn_disconnect.setObjectName(u"btn_disconnect")
        self.btn_disconnect.setEnabled(False)
        self.btn_disconnect.setFont(font)

        self.hl_ssh.addWidget(self.btn_disconnect)


        self.vboxLayout.addLayout(self.hl_ssh)

        self.horizontalLayout_3 = QHBoxLayout()
        self.horizontalLayout_3.setObjectName(u"horizontalLayout_3")
        self.horizontalLayout_3.setSizeConstraint(QLayout.SizeConstraint.SetDefaultConstraint)
        self.lbl_OTService = QLabel(self.centralwidget)
        self.lbl_OTService.setObjectName(u"lbl_OTService")
        self.lbl_OTService.setFont(font)

        self.horizontalLayout_3.addWidget(self.lbl_OTService)

        self.le_OTService = QLineEdit(self.centralwidget)
        self.le_OTService.setObjectName(u"le_OTService")
        self.le_OTService.setMinimumSize(QSize(130, 0))
        self.le_OTService.setFont(font)

        self.horizontalLayout_3.addWidget(self.le_OTService)

        self.lbl_DevID = QLabel(self.centralwidget)
        self.lbl_DevID.setObjectName(u"lbl_DevID")
        self.lbl_DevID.setFont(font)

        self.horizontalLayout_3.addWidget(self.lbl_DevID)

        self.le_DevID = QLineEdit(self.centralwidget)
        self.le_DevID.setObjectName(u"le_DevID")
        self.le_DevID.setMinimumSize(QSize(130, 0))
        self.le_DevID.setFont(font)
        self.le_DevID.setReadOnly(True)

        self.horizontalLayout_3.addWidget(self.le_DevID)

        self.lbl_OTStatus = QLabel(self.centralwidget)
        self.lbl_OTStatus.setObjectName(u"lbl_OTStatus")
        sizePolicy.setHeightForWidth(self.lbl_OTStatus.sizePolicy().hasHeightForWidth())
        self.lbl_OTStatus.setSizePolicy(sizePolicy)
        self.lbl_OTStatus.setMinimumSize(QSize(80, 25))
        self.lbl_OTStatus.setFont(font1)
        self.lbl_OTStatus.setStyleSheet(u"QLabel {\n"
"	background-color: #9e9e9e;\n"
"    color: white;\n"
"    padding: 4px;\n"
"    border-radius: 3px;\n"
"}\n"
"")
        self.lbl_OTStatus.setAlignment(Qt.AlignmentFlag.AlignCenter)

        self.horizontalLayout_3.addWidget(self.lbl_OTStatus)

        self.btn_OTConnect = QPushButton(self.centralwidget)
        self.btn_OTConnect.setObjectName(u"btn_OTConnect")
        self.btn_OTConnect.setFont(font)

        self.horizontalLayout_3.addWidget(self.btn_OTConnect)

        self.btn_OTDisconnect = QPushButton(self.centralwidget)
        self.btn_OTDisconnect.setObjectName(u"btn_OTDisconnect")
        self.btn_OTDisconnect.setEnabled(False)
        self.btn_OTDisconnect.setFont(font)

        self.horizontalLayout_3.addWidget(self.btn_OTDisconnect)


        self.vboxLayout.addLayout(self.horizontalLayout_3)

        self.widget_info = QWidget(self.centralwidget)
        self.widget_info.setObjectName(u"widget_info")
        sizePolicy1 = QSizePolicy(QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Fixed)
        sizePolicy1.setHorizontalStretch(0)
        sizePolicy1.setVerticalStretch(0)
        sizePolicy1.setHeightForWidth(self.widget_info.sizePolicy().hasHeightForWidth())
        self.widget_info.setSizePolicy(sizePolicy1)
        self.widget_info.setMinimumSize(QSize(0, 80))
        self.gridLayout = QGridLayout(self.widget_info)
        self.gridLayout.setObjectName(u"gridLayout")
        self.lbl_cal_state_val = QLabel(self.widget_info)
        self.lbl_cal_state_val.setObjectName(u"lbl_cal_state_val")
        sizePolicy2 = QSizePolicy(QSizePolicy.Policy.Minimum, QSizePolicy.Policy.Preferred)
        sizePolicy2.setHorizontalStretch(0)
        sizePolicy2.setVerticalStretch(0)
        sizePolicy2.setHeightForWidth(self.lbl_cal_state_val.sizePolicy().hasHeightForWidth())
        self.lbl_cal_state_val.setSizePolicy(sizePolicy2)
        self.lbl_cal_state_val.setMinimumSize(QSize(80, 0))
        self.lbl_cal_state_val.setMaximumSize(QSize(16777215, 16777215))
        self.lbl_cal_state_val.setFont(font)
        self.lbl_cal_state_val.setStyleSheet(u"QLabel {\n"
"           background-color: #9e9e9e;\n"
"           color: white;\n"
"           padding: 4px;\n"
"           border-radius: 3px;\n"
"           }\n"
"          ")
        self.lbl_cal_state_val.setAlignment(Qt.AlignmentFlag.AlignCenter)

        self.gridLayout.addWidget(self.lbl_cal_state_val, 0, 10, 1, 1)

        self.le_lib_version = QLineEdit(self.widget_info)
        self.le_lib_version.setObjectName(u"le_lib_version")
        sizePolicy1.setHeightForWidth(self.le_lib_version.sizePolicy().hasHeightForWidth())
        self.le_lib_version.setSizePolicy(sizePolicy1)
        self.le_lib_version.setMinimumSize(QSize(80, 30))
        self.le_lib_version.setMaximumSize(QSize(16777215, 16777215))
        self.le_lib_version.setFont(font)
        self.le_lib_version.setAlignment(Qt.AlignmentFlag.AlignCenter)
        self.le_lib_version.setReadOnly(True)

        self.gridLayout.addWidget(self.le_lib_version, 1, 1, 1, 1)

        self.lbl_cal_state = QLabel(self.widget_info)
        self.lbl_cal_state.setObjectName(u"lbl_cal_state")
        self.lbl_cal_state.setFont(font)
        self.lbl_cal_state.setAlignment(Qt.AlignmentFlag.AlignCenter)

        self.gridLayout.addWidget(self.lbl_cal_state, 0, 9, 1, 1)

        self.lbl_board_select = QLabel(self.widget_info)
        self.lbl_board_select.setObjectName(u"lbl_board_select")
        sizePolicy3 = QSizePolicy(QSizePolicy.Policy.Preferred, QSizePolicy.Policy.Preferred)
        sizePolicy3.setHorizontalStretch(0)
        sizePolicy3.setVerticalStretch(0)
        sizePolicy3.setHeightForWidth(self.lbl_board_select.sizePolicy().hasHeightForWidth())
        self.lbl_board_select.setSizePolicy(sizePolicy3)
        font2 = QFont()
        font2.setFamilies([u"\u5fae\u8f6f\u96c5\u9ed1"])
        font2.setPointSize(11)
        self.lbl_board_select.setFont(font2)
        self.lbl_board_select.setAlignment(Qt.AlignmentFlag.AlignLeading|Qt.AlignmentFlag.AlignLeft|Qt.AlignmentFlag.AlignVCenter)

        self.gridLayout.addWidget(self.lbl_board_select, 0, 6, 1, 1)

        self.le_board_num = QLineEdit(self.widget_info)
        self.le_board_num.setObjectName(u"le_board_num")
        sizePolicy4 = QSizePolicy(QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Preferred)
        sizePolicy4.setHorizontalStretch(0)
        sizePolicy4.setVerticalStretch(0)
        sizePolicy4.setHeightForWidth(self.le_board_num.sizePolicy().hasHeightForWidth())
        self.le_board_num.setSizePolicy(sizePolicy4)
        self.le_board_num.setMinimumSize(QSize(80, 30))
        self.le_board_num.setMaximumSize(QSize(16777215, 16777215))
        self.le_board_num.setFont(font)
        self.le_board_num.setAlignment(Qt.AlignmentFlag.AlignCenter)
        self.le_board_num.setReadOnly(True)

        self.gridLayout.addWidget(self.le_board_num, 0, 5, 1, 1)

        self.btn_refresh_module_info = QPushButton(self.widget_info)
        self.btn_refresh_module_info.setObjectName(u"btn_refresh_module_info")
        sizePolicy5 = QSizePolicy(QSizePolicy.Policy.Minimum, QSizePolicy.Policy.Fixed)
        sizePolicy5.setHorizontalStretch(0)
        sizePolicy5.setVerticalStretch(0)
        sizePolicy5.setHeightForWidth(self.btn_refresh_module_info.sizePolicy().hasHeightForWidth())
        self.btn_refresh_module_info.setSizePolicy(sizePolicy5)
        self.btn_refresh_module_info.setMinimumSize(QSize(0, 30))
        self.btn_refresh_module_info.setMaximumSize(QSize(16777215, 16777215))
        self.btn_refresh_module_info.setFont(font)
        self.btn_refresh_module_info.setStyleSheet(u"QPushButton {\n"
"    background-color: #A3B6C4;\n"
"    border-radius: 6px;\n"
"    padding: 6px 12px;\n"
"    border: 1px solid #8497A8;\n"
"    color: #FFFFFF;\n"
"}\n"
"\n"
"QPushButton:hover {\n"
"    background-color: #8FA4B3;\n"
"}\n"
"\n"
"QPushButton:pressed {\n"
"    background-color: #7B899F;\n"
"    border: 1px solid #647183;\n"
"    padding-top: 7px;\n"
"    padding-bottom: 5px;\n"
"}")
        icon = QIcon(QIcon.fromTheme(QIcon.ThemeIcon.ViewRefresh))
        self.btn_refresh_module_info.setIcon(icon)
        self.btn_refresh_module_info.setIconSize(QSize(16, 16))

        self.gridLayout.addWidget(self.btn_refresh_module_info, 1, 9, 1, 2)

        self.le_demo_version = QLineEdit(self.widget_info)
        self.le_demo_version.setObjectName(u"le_demo_version")
        self.le_demo_version.setMinimumSize(QSize(80, 30))
        self.le_demo_version.setFont(font1)
        self.le_demo_version.setAlignment(Qt.AlignmentFlag.AlignCenter)
        self.le_demo_version.setReadOnly(True)

        self.gridLayout.addWidget(self.le_demo_version, 0, 1, 1, 1)

        self.lbl_demo_version = QLabel(self.widget_info)
        self.lbl_demo_version.setObjectName(u"lbl_demo_version")
        self.lbl_demo_version.setFont(font)

        self.gridLayout.addWidget(self.lbl_demo_version, 0, 0, 1, 1)

        self.lbl_board_resource = QLabel(self.widget_info)
        self.lbl_board_resource.setObjectName(u"lbl_board_resource")
        sizePolicy3.setHeightForWidth(self.lbl_board_resource.sizePolicy().hasHeightForWidth())
        self.lbl_board_resource.setSizePolicy(sizePolicy3)
        self.lbl_board_resource.setFont(font2)
        self.lbl_board_resource.setAlignment(Qt.AlignmentFlag.AlignLeading|Qt.AlignmentFlag.AlignLeft|Qt.AlignmentFlag.AlignVCenter)

        self.gridLayout.addWidget(self.lbl_board_resource, 1, 4, 1, 1)

        self.cmb_board_type = QComboBox(self.widget_info)
        self.cmb_board_type.setObjectName(u"cmb_board_type")
        sizePolicy1.setHeightForWidth(self.cmb_board_type.sizePolicy().hasHeightForWidth())
        self.cmb_board_type.setSizePolicy(sizePolicy1)
        self.cmb_board_type.setMinimumSize(QSize(130, 30))
        self.cmb_board_type.setMaximumSize(QSize(16777215, 16777215))
        self.cmb_board_type.setFont(font2)

        self.gridLayout.addWidget(self.cmb_board_type, 0, 7, 1, 2)

        self.lbl_board_num = QLabel(self.widget_info)
        self.lbl_board_num.setObjectName(u"lbl_board_num")
        sizePolicy3.setHeightForWidth(self.lbl_board_num.sizePolicy().hasHeightForWidth())
        self.lbl_board_num.setSizePolicy(sizePolicy3)
        self.lbl_board_num.setFont(font2)
        self.lbl_board_num.setAlignment(Qt.AlignmentFlag.AlignLeading|Qt.AlignmentFlag.AlignLeft|Qt.AlignmentFlag.AlignVCenter)

        self.gridLayout.addWidget(self.lbl_board_num, 0, 4, 1, 1)

        self.lbl_lib_version = QLabel(self.widget_info)
        self.lbl_lib_version.setObjectName(u"lbl_lib_version")
        sizePolicy3.setHeightForWidth(self.lbl_lib_version.sizePolicy().hasHeightForWidth())
        self.lbl_lib_version.setSizePolicy(sizePolicy3)
        self.lbl_lib_version.setFont(font2)
        self.lbl_lib_version.setAlignment(Qt.AlignmentFlag.AlignLeading|Qt.AlignmentFlag.AlignLeft|Qt.AlignmentFlag.AlignVCenter)

        self.gridLayout.addWidget(self.lbl_lib_version, 1, 0, 1, 1)

        self.le_board_resource = QLineEdit(self.widget_info)
        self.le_board_resource.setObjectName(u"le_board_resource")
        sizePolicy6 = QSizePolicy(QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Maximum)
        sizePolicy6.setHorizontalStretch(0)
        sizePolicy6.setVerticalStretch(0)
        sizePolicy6.setHeightForWidth(self.le_board_resource.sizePolicy().hasHeightForWidth())
        self.le_board_resource.setSizePolicy(sizePolicy6)
        self.le_board_resource.setMinimumSize(QSize(340, 30))
        self.le_board_resource.setFont(font)
        self.le_board_resource.setReadOnly(True)

        self.gridLayout.addWidget(self.le_board_resource, 1, 5, 1, 4)


        self.vboxLayout.addWidget(self.widget_info)

        self.tabWidget = QTabWidget(self.centralwidget)
        self.tabWidget.setObjectName(u"tabWidget")
        sizePolicy3.setHeightForWidth(self.tabWidget.sizePolicy().hasHeightForWidth())
        self.tabWidget.setSizePolicy(sizePolicy3)
        self.tabWidget.setFont(font)
        self.tabWidget.setStyleSheet(u"QTabWidget {\n"
"    background: transparent;\n"
"}\n"
"\n"
"QTabWidget::pane {\n"
"    background: transparent;\n"
"    border: 1px solid rgba(0, 0, 0, 60);\n"
"    border-radius: 6px;\n"
"}\n"
"\n"
"QTabBar::tab {\n"
"    background: rgba(255, 255, 255, 30);\n"
"}\n"
"\n"
"QTabBar::tab:selected {\n"
"    background: rgba(255, 255, 255, 60);\n"
"}")
        self.tab_cal_manual = QWidget()
        self.tab_cal_manual.setObjectName(u"tab_cal_manual")
        self.vboxLayout1 = QVBoxLayout(self.tab_cal_manual)
        self.vboxLayout1.setObjectName(u"vboxLayout1")
        self.widget_cal_manual = QWidget(self.tab_cal_manual)
        self.widget_cal_manual.setObjectName(u"widget_cal_manual")
        self.verticalLayout = QVBoxLayout(self.widget_cal_manual)
        self.verticalLayout.setObjectName(u"verticalLayout")
        self.grid_cal_manual = QGridLayout()
        self.grid_cal_manual.setSpacing(6)
        self.grid_cal_manual.setObjectName(u"grid_cal_manual")
        self.grid_cal_manual.setSizeConstraint(QLayout.SizeConstraint.SetNoConstraint)
        self.lbl_hdr_uc = QLabel(self.widget_cal_manual)
        self.lbl_hdr_uc.setObjectName(u"lbl_hdr_uc")
        self.lbl_hdr_uc.setFont(font)
        self.lbl_hdr_uc.setAlignment(Qt.AlignmentFlag.AlignCenter)

        self.grid_cal_manual.addWidget(self.lbl_hdr_uc, 3, 0, 1, 1)

        self.dsb_ib = QDoubleSpinBox(self.widget_cal_manual)
        self.dsb_ib.setObjectName(u"dsb_ib")
        self.dsb_ib.setFont(font)
        self.dsb_ib.setAlignment(Qt.AlignmentFlag.AlignRight|Qt.AlignmentFlag.AlignTrailing|Qt.AlignmentFlag.AlignVCenter)
        self.dsb_ib.setDecimals(4)
        self.dsb_ib.setMaximum(7.000000000000000)
        self.dsb_ib.setValue(5.000000000000000)

        self.grid_cal_manual.addWidget(self.dsb_ib, 5, 2, 1, 1)

        self.le_ic_ph = QLineEdit(self.widget_cal_manual)
        self.le_ic_ph.setObjectName(u"le_ic_ph")
        sizePolicy7 = QSizePolicy(QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Minimum)
        sizePolicy7.setHorizontalStretch(0)
        sizePolicy7.setVerticalStretch(0)
        sizePolicy7.setHeightForWidth(self.le_ic_ph.sizePolicy().hasHeightForWidth())
        self.le_ic_ph.setSizePolicy(sizePolicy7)
        self.le_ic_ph.setMinimumSize(QSize(100, 0))
        self.le_ic_ph.setFont(font)
        self.le_ic_ph.setAlignment(Qt.AlignmentFlag.AlignRight|Qt.AlignmentFlag.AlignTrailing|Qt.AlignmentFlag.AlignVCenter)
        self.le_ic_ph.setReadOnly(True)

        self.grid_cal_manual.addWidget(self.le_ic_ph, 6, 8, 1, 1)

        self.dsb_ua_ph = QDoubleSpinBox(self.widget_cal_manual)
        self.dsb_ua_ph.setObjectName(u"dsb_ua_ph")
        self.dsb_ua_ph.setFont(font)
        self.dsb_ua_ph.setAlignment(Qt.AlignmentFlag.AlignRight|Qt.AlignmentFlag.AlignTrailing|Qt.AlignmentFlag.AlignVCenter)
        self.dsb_ua_ph.setDecimals(4)
        self.dsb_ua_ph.setMinimum(-360.000000000000000)
        self.dsb_ua_ph.setMaximum(360.000000000000000)
        self.dsb_ua_ph.setValue(0.000000000000000)

        self.grid_cal_manual.addWidget(self.dsb_ua_ph, 1, 6, 1, 1)

        self.horizontalSpacer_4 = QSpacerItem(40, 20, QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Minimum)

        self.grid_cal_manual.addItem(self.horizontalSpacer_4, 3, 7, 1, 1)

        self.le_ib_ph = QLineEdit(self.widget_cal_manual)
        self.le_ib_ph.setObjectName(u"le_ib_ph")
        sizePolicy7.setHeightForWidth(self.le_ib_ph.sizePolicy().hasHeightForWidth())
        self.le_ib_ph.setSizePolicy(sizePolicy7)
        self.le_ib_ph.setMinimumSize(QSize(100, 0))
        self.le_ib_ph.setFont(font)
        self.le_ib_ph.setAlignment(Qt.AlignmentFlag.AlignRight|Qt.AlignmentFlag.AlignTrailing|Qt.AlignmentFlag.AlignVCenter)
        self.le_ib_ph.setReadOnly(True)

        self.grid_cal_manual.addWidget(self.le_ib_ph, 5, 8, 1, 1)

        self.lbl_hdr_channel = QLabel(self.widget_cal_manual)
        self.lbl_hdr_channel.setObjectName(u"lbl_hdr_channel")
        self.lbl_hdr_channel.setMinimumSize(QSize(40, 0))
        self.lbl_hdr_channel.setFont(font)
        self.lbl_hdr_channel.setAlignment(Qt.AlignmentFlag.AlignCenter)

        self.grid_cal_manual.addWidget(self.lbl_hdr_channel, 0, 0, 1, 1)

        self.le_ib = QLineEdit(self.widget_cal_manual)
        self.le_ib.setObjectName(u"le_ib")
        sizePolicy7.setHeightForWidth(self.le_ib.sizePolicy().hasHeightForWidth())
        self.le_ib.setSizePolicy(sizePolicy7)
        self.le_ib.setMinimumSize(QSize(100, 0))
        self.le_ib.setFont(font)
        self.le_ib.setAlignment(Qt.AlignmentFlag.AlignRight|Qt.AlignmentFlag.AlignTrailing|Qt.AlignmentFlag.AlignVCenter)
        self.le_ib.setReadOnly(True)

        self.grid_cal_manual.addWidget(self.le_ib, 5, 4, 1, 1)

        self.dsb_ub_ph = QDoubleSpinBox(self.widget_cal_manual)
        self.dsb_ub_ph.setObjectName(u"dsb_ub_ph")
        self.dsb_ub_ph.setFont(font)
        self.dsb_ub_ph.setAlignment(Qt.AlignmentFlag.AlignRight|Qt.AlignmentFlag.AlignTrailing|Qt.AlignmentFlag.AlignVCenter)
        self.dsb_ub_ph.setDecimals(4)
        self.dsb_ub_ph.setMinimum(-360.000000000000000)
        self.dsb_ub_ph.setMaximum(360.000000000000000)
        self.dsb_ub_ph.setValue(-120.000000000000000)

        self.grid_cal_manual.addWidget(self.dsb_ub_ph, 2, 6, 1, 1)

        self.le_ub_ph = QLineEdit(self.widget_cal_manual)
        self.le_ub_ph.setObjectName(u"le_ub_ph")
        sizePolicy7.setHeightForWidth(self.le_ub_ph.sizePolicy().hasHeightForWidth())
        self.le_ub_ph.setSizePolicy(sizePolicy7)
        self.le_ub_ph.setMinimumSize(QSize(100, 0))
        self.le_ub_ph.setFont(font)
        self.le_ub_ph.setAlignment(Qt.AlignmentFlag.AlignRight|Qt.AlignmentFlag.AlignTrailing|Qt.AlignmentFlag.AlignVCenter)
        self.le_ub_ph.setReadOnly(True)

        self.grid_cal_manual.addWidget(self.le_ub_ph, 2, 8, 1, 1)

        self.dsb_uc = QDoubleSpinBox(self.widget_cal_manual)
        self.dsb_uc.setObjectName(u"dsb_uc")
        self.dsb_uc.setFont(font)
        self.dsb_uc.setAlignment(Qt.AlignmentFlag.AlignRight|Qt.AlignmentFlag.AlignTrailing|Qt.AlignmentFlag.AlignVCenter)
        self.dsb_uc.setDecimals(4)
        self.dsb_uc.setMaximum(60.000000000000000)
        self.dsb_uc.setSingleStep(11.547000000000001)
        self.dsb_uc.setValue(57.734999999999999)

        self.grid_cal_manual.addWidget(self.dsb_uc, 3, 2, 1, 1)

        self.le_ia_ph = QLineEdit(self.widget_cal_manual)
        self.le_ia_ph.setObjectName(u"le_ia_ph")
        sizePolicy7.setHeightForWidth(self.le_ia_ph.sizePolicy().hasHeightForWidth())
        self.le_ia_ph.setSizePolicy(sizePolicy7)
        self.le_ia_ph.setMinimumSize(QSize(100, 0))
        self.le_ia_ph.setFont(font)
        self.le_ia_ph.setAlignment(Qt.AlignmentFlag.AlignRight|Qt.AlignmentFlag.AlignTrailing|Qt.AlignmentFlag.AlignVCenter)
        self.le_ia_ph.setReadOnly(True)

        self.grid_cal_manual.addWidget(self.le_ia_ph, 4, 8, 1, 1)

        self.lbl_hdr_ua = QLabel(self.widget_cal_manual)
        self.lbl_hdr_ua.setObjectName(u"lbl_hdr_ua")
        self.lbl_hdr_ua.setFont(font)
        self.lbl_hdr_ua.setAlignment(Qt.AlignmentFlag.AlignCenter)

        self.grid_cal_manual.addWidget(self.lbl_hdr_ua, 1, 0, 1, 1)

        self.le_ua_ph = QLineEdit(self.widget_cal_manual)
        self.le_ua_ph.setObjectName(u"le_ua_ph")
        sizePolicy7.setHeightForWidth(self.le_ua_ph.sizePolicy().hasHeightForWidth())
        self.le_ua_ph.setSizePolicy(sizePolicy7)
        self.le_ua_ph.setMinimumSize(QSize(100, 0))
        self.le_ua_ph.setFont(font)
        self.le_ua_ph.setAlignment(Qt.AlignmentFlag.AlignRight|Qt.AlignmentFlag.AlignTrailing|Qt.AlignmentFlag.AlignVCenter)
        self.le_ua_ph.setReadOnly(True)

        self.grid_cal_manual.addWidget(self.le_ua_ph, 1, 8, 1, 1)

        self.horizontalSpacer_2 = QSpacerItem(40, 20, QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Minimum)

        self.grid_cal_manual.addItem(self.horizontalSpacer_2, 3, 3, 1, 1)

        self.lbl_hdr_ib = QLabel(self.widget_cal_manual)
        self.lbl_hdr_ib.setObjectName(u"lbl_hdr_ib")
        self.lbl_hdr_ib.setFont(font)
        self.lbl_hdr_ib.setAlignment(Qt.AlignmentFlag.AlignCenter)

        self.grid_cal_manual.addWidget(self.lbl_hdr_ib, 5, 0, 1, 1)

        self.dsb_ic_ph = QDoubleSpinBox(self.widget_cal_manual)
        self.dsb_ic_ph.setObjectName(u"dsb_ic_ph")
        self.dsb_ic_ph.setFont(font)
        self.dsb_ic_ph.setAlignment(Qt.AlignmentFlag.AlignRight|Qt.AlignmentFlag.AlignTrailing|Qt.AlignmentFlag.AlignVCenter)
        self.dsb_ic_ph.setDecimals(4)
        self.dsb_ic_ph.setMinimum(-360.000000000000000)
        self.dsb_ic_ph.setMaximum(360.000000000000000)
        self.dsb_ic_ph.setValue(120.000000000000000)

        self.grid_cal_manual.addWidget(self.dsb_ic_ph, 6, 6, 1, 1)

        self.lbl_hdr_cal_ph = QLabel(self.widget_cal_manual)
        self.lbl_hdr_cal_ph.setObjectName(u"lbl_hdr_cal_ph")
        self.lbl_hdr_cal_ph.setFont(font)
        self.lbl_hdr_cal_ph.setAlignment(Qt.AlignmentFlag.AlignCenter)

        self.grid_cal_manual.addWidget(self.lbl_hdr_cal_ph, 0, 8, 1, 1)

        self.dsb_ic = QDoubleSpinBox(self.widget_cal_manual)
        self.dsb_ic.setObjectName(u"dsb_ic")
        self.dsb_ic.setFont(font)
        self.dsb_ic.setAlignment(Qt.AlignmentFlag.AlignRight|Qt.AlignmentFlag.AlignTrailing|Qt.AlignmentFlag.AlignVCenter)
        self.dsb_ic.setDecimals(4)
        self.dsb_ic.setMaximum(7.000000000000000)
        self.dsb_ic.setValue(5.000000000000000)

        self.grid_cal_manual.addWidget(self.dsb_ic, 6, 2, 1, 1)

        self.horizontalSpacer_3 = QSpacerItem(40, 20, QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Minimum)

        self.grid_cal_manual.addItem(self.horizontalSpacer_3, 3, 5, 1, 1)

        self.btn_ot_start_stop = QPushButton(self.widget_cal_manual)
        self.btn_ot_start_stop.setObjectName(u"btn_ot_start_stop")
        self.btn_ot_start_stop.setMinimumSize(QSize(0, 30))
        self.btn_ot_start_stop.setFont(font)
        self.btn_ot_start_stop.setStyleSheet(u"QPushButton {\n"
"    background-color: #A3B6C4;\n"
"    border-radius: 6px;\n"
"    padding: 6px 12px;\n"
"    border: 1px solid #8497A8;\n"
"    color: #FFFFFF;\n"
"}\n"
"\n"
"QPushButton:hover {\n"
"    background-color: #8FA4B3;\n"
"}\n"
"\n"
"QPushButton:pressed {\n"
"    background-color: #7B899F;\n"
"    border: 1px solid #647183;\n"
"    padding-top: 7px;\n"
"    padding-bottom: 5px;\n"
"}\n"
"\n"
"QPushButton[state=\"start\"] {\n"
"    background-color: #A3B6C4;\n"
"    border-radius: 6px;\n"
"    padding: 6px 12px;\n"
"    border: 1px solid #8497A8;\n"
"    color: #FFFFFF;\n"
"}\n"
"\n"
"QPushButton[state=\"start\"]:hover {\n"
"    background-color: #8FA4B3;\n"
"}\n"
"\n"
"QPushButton[state=\"start\"]:pressed {\n"
"    background-color: #7B899F;\n"
"    border: 1px solid #647183;\n"
"    padding-top: 7px;\n"
"    padding-bottom: 5px;\n"
"}\n"
"\n"
"QPushButton[state=\"stop\"] {\n"
"    background-color: #FF9800;\n"
"    border-radius: 6px;\n"
"    padding: 6px 12px;\n"
"    border: 1px solid #F57C00;"
                        "\n"
"    color: #FFFFFF;\n"
"}\n"
"\n"
"QPushButton[state=\"stop\"]:hover {\n"
"    background-color: #FB8C00;\n"
"}\n"
"\n"
"QPushButton[state=\"stop\"]:pressed {\n"
"    background-color: #E68900;\n"
"    border: 1px solid #D97C00;\n"
"    padding-top: 7px;\n"
"    padding-bottom: 5px;\n"
"}")
        icon1 = QIcon(QIcon.fromTheme(QIcon.ThemeIcon.MediaPlaybackStart))
        self.btn_ot_start_stop.setIcon(icon1)

        self.grid_cal_manual.addWidget(self.btn_ot_start_stop, 7, 4, 1, 1)

        self.lbl_hdr_cal_val = QLabel(self.widget_cal_manual)
        self.lbl_hdr_cal_val.setObjectName(u"lbl_hdr_cal_val")
        self.lbl_hdr_cal_val.setFont(font)
        self.lbl_hdr_cal_val.setAlignment(Qt.AlignmentFlag.AlignCenter)

        self.grid_cal_manual.addWidget(self.lbl_hdr_cal_val, 0, 4, 1, 1)

        self.le_ia = QLineEdit(self.widget_cal_manual)
        self.le_ia.setObjectName(u"le_ia")
        sizePolicy7.setHeightForWidth(self.le_ia.sizePolicy().hasHeightForWidth())
        self.le_ia.setSizePolicy(sizePolicy7)
        self.le_ia.setMinimumSize(QSize(100, 0))
        self.le_ia.setFont(font)
        self.le_ia.setAlignment(Qt.AlignmentFlag.AlignRight|Qt.AlignmentFlag.AlignTrailing|Qt.AlignmentFlag.AlignVCenter)
        self.le_ia.setReadOnly(True)

        self.grid_cal_manual.addWidget(self.le_ia, 4, 4, 1, 1)

        self.lbl_hdr_ia = QLabel(self.widget_cal_manual)
        self.lbl_hdr_ia.setObjectName(u"lbl_hdr_ia")
        self.lbl_hdr_ia.setFont(font)
        self.lbl_hdr_ia.setAlignment(Qt.AlignmentFlag.AlignCenter)

        self.grid_cal_manual.addWidget(self.lbl_hdr_ia, 4, 0, 1, 1)

        self.dsb_ia_ph = QDoubleSpinBox(self.widget_cal_manual)
        self.dsb_ia_ph.setObjectName(u"dsb_ia_ph")
        self.dsb_ia_ph.setFont(font)
        self.dsb_ia_ph.setAlignment(Qt.AlignmentFlag.AlignRight|Qt.AlignmentFlag.AlignTrailing|Qt.AlignmentFlag.AlignVCenter)
        self.dsb_ia_ph.setDecimals(4)
        self.dsb_ia_ph.setMinimum(-360.000000000000000)
        self.dsb_ia_ph.setMaximum(360.000000000000000)
        self.dsb_ia_ph.setValue(0.000000000000000)

        self.grid_cal_manual.addWidget(self.dsb_ia_ph, 4, 6, 1, 1)

        self.le_ua = QLineEdit(self.widget_cal_manual)
        self.le_ua.setObjectName(u"le_ua")
        sizePolicy7.setHeightForWidth(self.le_ua.sizePolicy().hasHeightForWidth())
        self.le_ua.setSizePolicy(sizePolicy7)
        self.le_ua.setMinimumSize(QSize(100, 0))
        self.le_ua.setFont(font)
        self.le_ua.setAlignment(Qt.AlignmentFlag.AlignRight|Qt.AlignmentFlag.AlignTrailing|Qt.AlignmentFlag.AlignVCenter)
        self.le_ua.setReadOnly(True)

        self.grid_cal_manual.addWidget(self.le_ua, 1, 4, 1, 1)

        self.dsb_ub = QDoubleSpinBox(self.widget_cal_manual)
        self.dsb_ub.setObjectName(u"dsb_ub")
        self.dsb_ub.setFont(font)
        self.dsb_ub.setAlignment(Qt.AlignmentFlag.AlignRight|Qt.AlignmentFlag.AlignTrailing|Qt.AlignmentFlag.AlignVCenter)
        self.dsb_ub.setDecimals(4)
        self.dsb_ub.setMaximum(60.000000000000000)
        self.dsb_ub.setSingleStep(11.547000000000001)
        self.dsb_ub.setValue(57.734999999999999)

        self.grid_cal_manual.addWidget(self.dsb_ub, 2, 2, 1, 1)

        self.le_ic = QLineEdit(self.widget_cal_manual)
        self.le_ic.setObjectName(u"le_ic")
        sizePolicy7.setHeightForWidth(self.le_ic.sizePolicy().hasHeightForWidth())
        self.le_ic.setSizePolicy(sizePolicy7)
        self.le_ic.setMinimumSize(QSize(100, 0))
        self.le_ic.setFont(font)
        self.le_ic.setAlignment(Qt.AlignmentFlag.AlignRight|Qt.AlignmentFlag.AlignTrailing|Qt.AlignmentFlag.AlignVCenter)
        self.le_ic.setReadOnly(True)

        self.grid_cal_manual.addWidget(self.le_ic, 6, 4, 1, 1)

        self.lbl_hdr_ic = QLabel(self.widget_cal_manual)
        self.lbl_hdr_ic.setObjectName(u"lbl_hdr_ic")
        self.lbl_hdr_ic.setFont(font)
        self.lbl_hdr_ic.setAlignment(Qt.AlignmentFlag.AlignCenter)

        self.grid_cal_manual.addWidget(self.lbl_hdr_ic, 6, 0, 1, 1)

        self.lbl_hdr_ref_val = QLabel(self.widget_cal_manual)
        self.lbl_hdr_ref_val.setObjectName(u"lbl_hdr_ref_val")
        self.lbl_hdr_ref_val.setMinimumSize(QSize(150, 0))
        self.lbl_hdr_ref_val.setFont(font)
        self.lbl_hdr_ref_val.setAlignment(Qt.AlignmentFlag.AlignCenter)

        self.grid_cal_manual.addWidget(self.lbl_hdr_ref_val, 0, 2, 1, 1)

        self.dsb_ia = QDoubleSpinBox(self.widget_cal_manual)
        self.dsb_ia.setObjectName(u"dsb_ia")
        self.dsb_ia.setFont(font)
        self.dsb_ia.setAlignment(Qt.AlignmentFlag.AlignRight|Qt.AlignmentFlag.AlignTrailing|Qt.AlignmentFlag.AlignVCenter)
        self.dsb_ia.setDecimals(4)
        self.dsb_ia.setMaximum(7.000000000000000)
        self.dsb_ia.setValue(5.000000000000000)

        self.grid_cal_manual.addWidget(self.dsb_ia, 4, 2, 1, 1)

        self.lbl_hdr_ub = QLabel(self.widget_cal_manual)
        self.lbl_hdr_ub.setObjectName(u"lbl_hdr_ub")
        self.lbl_hdr_ub.setFont(font)
        self.lbl_hdr_ub.setAlignment(Qt.AlignmentFlag.AlignCenter)

        self.grid_cal_manual.addWidget(self.lbl_hdr_ub, 2, 0, 1, 1)

        self.lbl_hdr_ref_ph = QLabel(self.widget_cal_manual)
        self.lbl_hdr_ref_ph.setObjectName(u"lbl_hdr_ref_ph")
        self.lbl_hdr_ref_ph.setMinimumSize(QSize(150, 0))
        self.lbl_hdr_ref_ph.setFont(font)
        self.lbl_hdr_ref_ph.setAlignment(Qt.AlignmentFlag.AlignCenter)

        self.grid_cal_manual.addWidget(self.lbl_hdr_ref_ph, 0, 6, 1, 1)

        self.le_uc_ph = QLineEdit(self.widget_cal_manual)
        self.le_uc_ph.setObjectName(u"le_uc_ph")
        sizePolicy7.setHeightForWidth(self.le_uc_ph.sizePolicy().hasHeightForWidth())
        self.le_uc_ph.setSizePolicy(sizePolicy7)
        self.le_uc_ph.setMinimumSize(QSize(100, 0))
        self.le_uc_ph.setFont(font)
        self.le_uc_ph.setAlignment(Qt.AlignmentFlag.AlignRight|Qt.AlignmentFlag.AlignTrailing|Qt.AlignmentFlag.AlignVCenter)
        self.le_uc_ph.setReadOnly(True)

        self.grid_cal_manual.addWidget(self.le_uc_ph, 3, 8, 1, 1)

        self.dsb_uc_ph = QDoubleSpinBox(self.widget_cal_manual)
        self.dsb_uc_ph.setObjectName(u"dsb_uc_ph")
        self.dsb_uc_ph.setFont(font)
        self.dsb_uc_ph.setAlignment(Qt.AlignmentFlag.AlignRight|Qt.AlignmentFlag.AlignTrailing|Qt.AlignmentFlag.AlignVCenter)
        self.dsb_uc_ph.setDecimals(4)
        self.dsb_uc_ph.setMinimum(-360.000000000000000)
        self.dsb_uc_ph.setMaximum(360.000000000000000)
        self.dsb_uc_ph.setValue(120.000000000000000)

        self.grid_cal_manual.addWidget(self.dsb_uc_ph, 3, 6, 1, 1)

        self.dsb_ib_ph = QDoubleSpinBox(self.widget_cal_manual)
        self.dsb_ib_ph.setObjectName(u"dsb_ib_ph")
        self.dsb_ib_ph.setFont(font)
        self.dsb_ib_ph.setAlignment(Qt.AlignmentFlag.AlignRight|Qt.AlignmentFlag.AlignTrailing|Qt.AlignmentFlag.AlignVCenter)
        self.dsb_ib_ph.setDecimals(4)
        self.dsb_ib_ph.setMinimum(-360.000000000000000)
        self.dsb_ib_ph.setMaximum(360.000000000000000)
        self.dsb_ib_ph.setValue(-120.000000000000000)

        self.grid_cal_manual.addWidget(self.dsb_ib_ph, 5, 6, 1, 1)

        self.le_ub = QLineEdit(self.widget_cal_manual)
        self.le_ub.setObjectName(u"le_ub")
        sizePolicy7.setHeightForWidth(self.le_ub.sizePolicy().hasHeightForWidth())
        self.le_ub.setSizePolicy(sizePolicy7)
        self.le_ub.setMinimumSize(QSize(100, 0))
        self.le_ub.setFont(font)
        self.le_ub.setAlignment(Qt.AlignmentFlag.AlignRight|Qt.AlignmentFlag.AlignTrailing|Qt.AlignmentFlag.AlignVCenter)
        self.le_ub.setReadOnly(True)

        self.grid_cal_manual.addWidget(self.le_ub, 2, 4, 1, 1)

        self.le_uc = QLineEdit(self.widget_cal_manual)
        self.le_uc.setObjectName(u"le_uc")
        sizePolicy7.setHeightForWidth(self.le_uc.sizePolicy().hasHeightForWidth())
        self.le_uc.setSizePolicy(sizePolicy7)
        self.le_uc.setMinimumSize(QSize(100, 0))
        self.le_uc.setFont(font)
        self.le_uc.setAlignment(Qt.AlignmentFlag.AlignRight|Qt.AlignmentFlag.AlignTrailing|Qt.AlignmentFlag.AlignVCenter)
        self.le_uc.setReadOnly(True)

        self.grid_cal_manual.addWidget(self.le_uc, 3, 4, 1, 1)

        self.dsb_ua = QDoubleSpinBox(self.widget_cal_manual)
        self.dsb_ua.setObjectName(u"dsb_ua")
        self.dsb_ua.setFont(font)
        self.dsb_ua.setAlignment(Qt.AlignmentFlag.AlignRight|Qt.AlignmentFlag.AlignTrailing|Qt.AlignmentFlag.AlignVCenter)
        self.dsb_ua.setReadOnly(False)
        self.dsb_ua.setDecimals(4)
        self.dsb_ua.setMaximum(60.000000000000000)
        self.dsb_ua.setSingleStep(11.547000000000001)
        self.dsb_ua.setValue(57.734999999999999)

        self.grid_cal_manual.addWidget(self.dsb_ua, 1, 2, 1, 1)

        self.horizontalSpacer_5 = QSpacerItem(40, 20, QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Minimum)

        self.grid_cal_manual.addItem(self.horizontalSpacer_5, 3, 1, 1, 1)

        self.btn_refresh_3phase = QPushButton(self.widget_cal_manual)
        self.btn_refresh_3phase.setObjectName(u"btn_refresh_3phase")
        self.btn_refresh_3phase.setMinimumSize(QSize(0, 30))
        self.btn_refresh_3phase.setFont(font)
        self.btn_refresh_3phase.setStyleSheet(u"QPushButton {\n"
"    background-color: #A3B6C4;\n"
"    border-radius: 6px;\n"
"    padding: 6px 12px;\n"
"    border: 1px solid #8497A8;\n"
"    color: #FFFFFF;\n"
"}\n"
"\n"
"QPushButton:hover {\n"
"    background-color: #8FA4B3;\n"
"}\n"
"\n"
"QPushButton:pressed {\n"
"    background-color: #7B899F;\n"
"    border: 1px solid #647183;\n"
"    padding-top: 7px;\n"
"    padding-bottom: 5px;\n"
"}")
        self.btn_refresh_3phase.setIcon(icon)

        self.grid_cal_manual.addWidget(self.btn_refresh_3phase, 7, 8, 1, 1)

        self.btn_cal_all = QPushButton(self.widget_cal_manual)
        self.btn_cal_all.setObjectName(u"btn_cal_all")
        self.btn_cal_all.setMinimumSize(QSize(0, 30))
        self.btn_cal_all.setFont(font)
        self.btn_cal_all.setStyleSheet(u"QPushButton {\n"
"    background-color: #A3B6C4;\n"
"    border-radius: 6px;\n"
"    padding: 6px 12px;\n"
"    border: 1px solid #8497A8;\n"
"    color: #FFFFFF;\n"
"}\n"
"\n"
"QPushButton:hover {\n"
"    background-color: #8FA4B3;\n"
"}\n"
"\n"
"QPushButton:pressed {\n"
"    background-color: #7B899F;\n"
"    border: 1px solid #647183;\n"
"    padding-top: 7px;\n"
"    padding-bottom: 5px;\n"
"}")

        self.grid_cal_manual.addWidget(self.btn_cal_all, 7, 6, 1, 1)

        self.progressBar_cal = QProgressBar(self.widget_cal_manual)
        self.progressBar_cal.setObjectName(u"progressBar_cal")
        self.progressBar_cal.setStyleSheet(u"QProgressBar {\n"
"                 border: 1px solid #CCCCCC;     /* \u7ec6\u8fb9\u6846 */\n"
"                 border-radius: 8px;            /* \u5706\u89d2 */\n"
"                 text-align: center;            /* \u5c45\u4e2d\u663e\u793a\u6587\u5b57 */\n"
"                 background-color: #F0F0F0;     /* \u6d45\u7070\u80cc\u666f */\n"
"                 color: #333333;                /* \u6587\u5b57\u989c\u8272 */\n"
"                 font-size: 11pt;\n"
"                 height: 20px;\n"
"                 }\n"
"\n"
"                 QProgressBar::chunk {\n"
"                 border-radius: 8px;             /* \u548c\u6574\u4f53\u5706\u89d2\u4e00\u81f4 */\n"
"                 background-color: #4CAF50;      /* \u7eff\u8272\u5757 */\n"
"                 }\n"
"                ")
        self.progressBar_cal.setValue(0)

        self.grid_cal_manual.addWidget(self.progressBar_cal, 7, 0, 1, 3)


        self.verticalLayout.addLayout(self.grid_cal_manual)


        self.vboxLayout1.addWidget(self.widget_cal_manual)

        self.tabWidget.addTab(self.tab_cal_manual, "")

        self.vboxLayout.addWidget(self.tabWidget)

        self.widget_log = QWidget(self.centralwidget)
        self.widget_log.setObjectName(u"widget_log")
        sizePolicy8 = QSizePolicy(QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Expanding)
        sizePolicy8.setHorizontalStretch(0)
        sizePolicy8.setVerticalStretch(0)
        sizePolicy8.setHeightForWidth(self.widget_log.sizePolicy().hasHeightForWidth())
        self.widget_log.setSizePolicy(sizePolicy8)
        self.gridLayout_2 = QGridLayout(self.widget_log)
        self.gridLayout_2.setObjectName(u"gridLayout_2")
        self.label = QLabel(self.widget_log)
        self.label.setObjectName(u"label")

        self.gridLayout_2.addWidget(self.label, 0, 1, 1, 1)

        self.tb_log = QTextBrowser(self.widget_log)
        self.tb_log.setObjectName(u"tb_log")
        self.tb_log.setMinimumSize(QSize(0, 120))

        self.gridLayout_2.addWidget(self.tb_log, 1, 1, 1, 3)

        self.horizontalSpacer = QSpacerItem(40, 20, QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Minimum)

        self.gridLayout_2.addItem(self.horizontalSpacer, 0, 2, 1, 1)


        self.vboxLayout.addWidget(self.widget_log)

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
        self.lbl_ssh.setText(QCoreApplication.translate("MainWindow", u"SSH\uff1a", None))
        self.le_ip.setText(QCoreApplication.translate("MainWindow", u"192.168.64.229", None))
        self.le_ip.setPlaceholderText(QCoreApplication.translate("MainWindow", u"IP", None))
        self.le_username.setText(QCoreApplication.translate("MainWindow", u"root", None))
        self.le_username.setPlaceholderText(QCoreApplication.translate("MainWindow", u"\u7528\u6237\u540d", None))
        self.le_password.setText(QCoreApplication.translate("MainWindow", u"ht123", None))
        self.le_password.setPlaceholderText(QCoreApplication.translate("MainWindow", u"\u5bc6\u7801", None))
        self.lbl_ssh_status.setText(QCoreApplication.translate("MainWindow", u"\u672a\u8fde\u63a5", None))
        self.btn_connect.setText(QCoreApplication.translate("MainWindow", u"\u8fde\u63a5", None))
        self.btn_disconnect.setText(QCoreApplication.translate("MainWindow", u"\u65ad\u5f00", None))
        self.lbl_OTService.setText(QCoreApplication.translate("MainWindow", u"\u6d4b\u8bd5\u4eeaIP\uff1a", None))
        self.le_OTService.setText(QCoreApplication.translate("MainWindow", u"192.168.73.220", None))
        self.le_OTService.setPlaceholderText(QCoreApplication.translate("MainWindow", u"TCP\u670d\u52a1\u5668", None))
        self.lbl_DevID.setText(QCoreApplication.translate("MainWindow", u"\u6d4b\u8bd5\u4eeaID\uff1a", None))
        self.le_DevID.setPlaceholderText("")
        self.lbl_OTStatus.setText(QCoreApplication.translate("MainWindow", u"\u672a\u8fde\u63a5", None))
        self.btn_OTConnect.setText(QCoreApplication.translate("MainWindow", u"\u8fde\u63a5", None))
        self.btn_OTDisconnect.setText(QCoreApplication.translate("MainWindow", u"\u65ad\u5f00", None))
        self.lbl_cal_state_val.setText(QCoreApplication.translate("MainWindow", u"\u672a\u77e5", None))
        self.le_lib_version.setText("")
        self.lbl_cal_state.setText(QCoreApplication.translate("MainWindow", u"\u6821\u51c6\u72b6\u6001\uff1a", None))
        self.lbl_board_select.setText(QCoreApplication.translate("MainWindow", u"\u677f\u5361\u9009\u62e9\uff1a", None))
        self.le_board_num.setText("")
        self.btn_refresh_module_info.setText(QCoreApplication.translate("MainWindow", u"  \u5237\u65b0", None))
        self.lbl_demo_version.setText(QCoreApplication.translate("MainWindow", u"demo-libcmx \u7248\u672c\uff1a", None))
        self.lbl_board_resource.setText(QCoreApplication.translate("MainWindow", u"\u677f\u5361\u8d44\u6e90:", None))
        self.lbl_board_num.setText(QCoreApplication.translate("MainWindow", u"\u677f\u5361\u6570\u91cf\uff1a", None))
        self.lbl_lib_version.setText(QCoreApplication.translate("MainWindow", u"Libcmx \u5e93\u7248\u672c\uff1a", None))
        self.lbl_hdr_uc.setText(QCoreApplication.translate("MainWindow", u"Uc", None))
        self.lbl_hdr_channel.setText(QCoreApplication.translate("MainWindow", u"\u901a\u9053", None))
        self.lbl_hdr_ua.setText(QCoreApplication.translate("MainWindow", u"Ua", None))
        self.lbl_hdr_ib.setText(QCoreApplication.translate("MainWindow", u"Ib", None))
        self.lbl_hdr_cal_ph.setText(QCoreApplication.translate("MainWindow", u" \u677f\u5361\u8bfb\u53d6\u89d2\u5ea6(\u00b0) ", None))
        self.btn_ot_start_stop.setText(QCoreApplication.translate("MainWindow", u"\u542f\u52a8", None))
        self.lbl_hdr_cal_val.setText(QCoreApplication.translate("MainWindow", u"\u677f\u5361\u8bfb\u53d6\u5e45\u503c", None))
        self.lbl_hdr_ia.setText(QCoreApplication.translate("MainWindow", u"Ia", None))
        self.le_ua.setText("")
        self.lbl_hdr_ic.setText(QCoreApplication.translate("MainWindow", u"Ic", None))
        self.lbl_hdr_ref_val.setText(QCoreApplication.translate("MainWindow", u"\u6d4b\u8bd5\u4eea\u8f93\u51fa\u5e45\u503c(V/A)", None))
        self.lbl_hdr_ub.setText(QCoreApplication.translate("MainWindow", u"Ub", None))
        self.lbl_hdr_ref_ph.setText(QCoreApplication.translate("MainWindow", u"\u6d4b\u8bd5\u4eea\u8f93\u51fa\u89d2\u5ea6(\u00b0)", None))
        self.btn_refresh_3phase.setText(QCoreApplication.translate("MainWindow", u" \u5237\u65b0\u8bfb\u53d6\u503c", None))
        self.btn_cal_all.setText(QCoreApplication.translate("MainWindow", u"\u81ea\u52a8\u6821\u51c6", None))
        self.tabWidget.setTabText(self.tabWidget.indexOf(self.tab_cal_manual), QCoreApplication.translate("MainWindow", u"\u6821\u51c6", None))
        self.label.setText(QCoreApplication.translate("MainWindow", u"\u65e5\u5fd7\u7a97\u53e3\uff1a", None))
    # retranslateUi

