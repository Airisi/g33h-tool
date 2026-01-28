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
from PySide6.QtWidgets import (QApplication, QComboBox, QGridLayout, QHBoxLayout,
    QLabel, QLayout, QLineEdit, QMainWindow,
    QProgressBar, QPushButton, QRadioButton, QSizePolicy,
    QSpacerItem, QStatusBar, QTabWidget, QTextBrowser,
    QVBoxLayout, QWidget)

class Ui_MainWindow(object):
    def setupUi(self, MainWindow):
        if not MainWindow.objectName():
            MainWindow.setObjectName(u"MainWindow")
        MainWindow.resize(797, 699)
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
        self.le_ip.setFont(font)

        self.hl_ssh.addWidget(self.le_ip)

        self.le_username = QLineEdit(self.centralwidget)
        self.le_username.setObjectName(u"le_username")
        self.le_username.setFont(font)

        self.hl_ssh.addWidget(self.le_username)

        self.le_password = QLineEdit(self.centralwidget)
        self.le_password.setObjectName(u"le_password")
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
        self.le_OTService.setFont(font)

        self.horizontalLayout_3.addWidget(self.le_OTService)

        self.lbl_DevID = QLabel(self.centralwidget)
        self.lbl_DevID.setObjectName(u"lbl_DevID")
        self.lbl_DevID.setFont(font)

        self.horizontalLayout_3.addWidget(self.lbl_DevID)

        self.le_DevID = QLineEdit(self.centralwidget)
        self.le_DevID.setObjectName(u"le_DevID")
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
        self.lbl_board_resource = QLabel(self.widget_info)
        self.lbl_board_resource.setObjectName(u"lbl_board_resource")
        sizePolicy2 = QSizePolicy(QSizePolicy.Policy.Preferred, QSizePolicy.Policy.Preferred)
        sizePolicy2.setHorizontalStretch(0)
        sizePolicy2.setVerticalStretch(0)
        sizePolicy2.setHeightForWidth(self.lbl_board_resource.sizePolicy().hasHeightForWidth())
        self.lbl_board_resource.setSizePolicy(sizePolicy2)
        font2 = QFont()
        font2.setFamilies([u"\u5fae\u8f6f\u96c5\u9ed1"])
        font2.setPointSize(11)
        self.lbl_board_resource.setFont(font2)
        self.lbl_board_resource.setAlignment(Qt.AlignmentFlag.AlignLeading|Qt.AlignmentFlag.AlignLeft|Qt.AlignmentFlag.AlignVCenter)

        self.gridLayout.addWidget(self.lbl_board_resource, 1, 0, 1, 1)

        self.lbl_lib_version = QLabel(self.widget_info)
        self.lbl_lib_version.setObjectName(u"lbl_lib_version")
        sizePolicy2.setHeightForWidth(self.lbl_lib_version.sizePolicy().hasHeightForWidth())
        self.lbl_lib_version.setSizePolicy(sizePolicy2)
        self.lbl_lib_version.setFont(font2)
        self.lbl_lib_version.setAlignment(Qt.AlignmentFlag.AlignLeading|Qt.AlignmentFlag.AlignLeft|Qt.AlignmentFlag.AlignVCenter)

        self.gridLayout.addWidget(self.lbl_lib_version, 0, 0, 1, 1)

        self.cmb_board_type = QComboBox(self.widget_info)
        self.cmb_board_type.setObjectName(u"cmb_board_type")
        sizePolicy1.setHeightForWidth(self.cmb_board_type.sizePolicy().hasHeightForWidth())
        self.cmb_board_type.setSizePolicy(sizePolicy1)
        self.cmb_board_type.setMinimumSize(QSize(200, 30))
        self.cmb_board_type.setMaximumSize(QSize(16777215, 16777215))
        self.cmb_board_type.setFont(font2)

        self.gridLayout.addWidget(self.cmb_board_type, 0, 5, 1, 1)

        self.lbl_board_select = QLabel(self.widget_info)
        self.lbl_board_select.setObjectName(u"lbl_board_select")
        sizePolicy2.setHeightForWidth(self.lbl_board_select.sizePolicy().hasHeightForWidth())
        self.lbl_board_select.setSizePolicy(sizePolicy2)
        self.lbl_board_select.setFont(font2)
        self.lbl_board_select.setAlignment(Qt.AlignmentFlag.AlignLeading|Qt.AlignmentFlag.AlignLeft|Qt.AlignmentFlag.AlignVCenter)

        self.gridLayout.addWidget(self.lbl_board_select, 0, 4, 1, 1)

        self.le_lib_version = QLineEdit(self.widget_info)
        self.le_lib_version.setObjectName(u"le_lib_version")
        sizePolicy1.setHeightForWidth(self.le_lib_version.sizePolicy().hasHeightForWidth())
        self.le_lib_version.setSizePolicy(sizePolicy1)
        self.le_lib_version.setMinimumSize(QSize(70, 30))
        self.le_lib_version.setMaximumSize(QSize(16777215, 16777215))
        self.le_lib_version.setFont(font)
        self.le_lib_version.setAlignment(Qt.AlignmentFlag.AlignCenter)
        self.le_lib_version.setReadOnly(True)

        self.gridLayout.addWidget(self.le_lib_version, 0, 1, 1, 1)

        self.le_board_num = QLineEdit(self.widget_info)
        self.le_board_num.setObjectName(u"le_board_num")
        sizePolicy3 = QSizePolicy(QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Preferred)
        sizePolicy3.setHorizontalStretch(0)
        sizePolicy3.setVerticalStretch(0)
        sizePolicy3.setHeightForWidth(self.le_board_num.sizePolicy().hasHeightForWidth())
        self.le_board_num.setSizePolicy(sizePolicy3)
        self.le_board_num.setMinimumSize(QSize(70, 30))
        self.le_board_num.setMaximumSize(QSize(16777215, 16777215))
        self.le_board_num.setFont(font)
        self.le_board_num.setAlignment(Qt.AlignmentFlag.AlignCenter)
        self.le_board_num.setReadOnly(True)

        self.gridLayout.addWidget(self.le_board_num, 0, 3, 1, 1)

        self.lbl_board_num = QLabel(self.widget_info)
        self.lbl_board_num.setObjectName(u"lbl_board_num")
        sizePolicy2.setHeightForWidth(self.lbl_board_num.sizePolicy().hasHeightForWidth())
        self.lbl_board_num.setSizePolicy(sizePolicy2)
        self.lbl_board_num.setFont(font2)
        self.lbl_board_num.setAlignment(Qt.AlignmentFlag.AlignLeading|Qt.AlignmentFlag.AlignLeft|Qt.AlignmentFlag.AlignVCenter)

        self.gridLayout.addWidget(self.lbl_board_num, 0, 2, 1, 1)

        self.le_board_resource = QLineEdit(self.widget_info)
        self.le_board_resource.setObjectName(u"le_board_resource")
        sizePolicy4 = QSizePolicy(QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Maximum)
        sizePolicy4.setHorizontalStretch(0)
        sizePolicy4.setVerticalStretch(0)
        sizePolicy4.setHeightForWidth(self.le_board_resource.sizePolicy().hasHeightForWidth())
        self.le_board_resource.setSizePolicy(sizePolicy4)
        self.le_board_resource.setMinimumSize(QSize(300, 30))
        self.le_board_resource.setFont(font)
        self.le_board_resource.setReadOnly(True)

        self.gridLayout.addWidget(self.le_board_resource, 1, 1, 1, 5)


        self.vboxLayout.addWidget(self.widget_info)

        self.tabWidget = QTabWidget(self.centralwidget)
        self.tabWidget.setObjectName(u"tabWidget")
        sizePolicy2.setHeightForWidth(self.tabWidget.sizePolicy().hasHeightForWidth())
        self.tabWidget.setSizePolicy(sizePolicy2)
        self.tabWidget.setFont(font)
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
        self.lbl_hdr_cal_val_min = QLabel(self.widget_cal_manual)
        self.lbl_hdr_cal_val_min.setObjectName(u"lbl_hdr_cal_val_min")
        self.lbl_hdr_cal_val_min.setFont(font)
        self.lbl_hdr_cal_val_min.setAlignment(Qt.AlignmentFlag.AlignCenter)

        self.grid_cal_manual.addWidget(self.lbl_hdr_cal_val_min, 0, 4, 1, 1)

        self.lbl_hdr_ref_ph = QLabel(self.widget_cal_manual)
        self.lbl_hdr_ref_ph.setObjectName(u"lbl_hdr_ref_ph")
        self.lbl_hdr_ref_ph.setMinimumSize(QSize(90, 0))
        self.lbl_hdr_ref_ph.setFont(font)
        self.lbl_hdr_ref_ph.setAlignment(Qt.AlignmentFlag.AlignCenter)

        self.grid_cal_manual.addWidget(self.lbl_hdr_ref_ph, 0, 5, 1, 1)

        self.lbl_hdr_ref_val = QLabel(self.widget_cal_manual)
        self.lbl_hdr_ref_val.setObjectName(u"lbl_hdr_ref_val")
        self.lbl_hdr_ref_val.setMinimumSize(QSize(90, 0))
        self.lbl_hdr_ref_val.setFont(font)
        self.lbl_hdr_ref_val.setAlignment(Qt.AlignmentFlag.AlignCenter)

        self.grid_cal_manual.addWidget(self.lbl_hdr_ref_val, 0, 1, 1, 1)

        self.lbl_ref_ph_uc = QLabel(self.widget_cal_manual)
        self.lbl_ref_ph_uc.setObjectName(u"lbl_ref_ph_uc")
        self.lbl_ref_ph_uc.setFont(font)
        self.lbl_ref_ph_uc.setAlignment(Qt.AlignmentFlag.AlignCenter)

        self.grid_cal_manual.addWidget(self.lbl_ref_ph_uc, 3, 5, 1, 1)

        self.le_ib_min = QLineEdit(self.widget_cal_manual)
        self.le_ib_min.setObjectName(u"le_ib_min")
        sizePolicy5 = QSizePolicy(QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Minimum)
        sizePolicy5.setHorizontalStretch(0)
        sizePolicy5.setVerticalStretch(0)
        sizePolicy5.setHeightForWidth(self.le_ib_min.sizePolicy().hasHeightForWidth())
        self.le_ib_min.setSizePolicy(sizePolicy5)
        self.le_ib_min.setMinimumSize(QSize(100, 0))
        self.le_ib_min.setAlignment(Qt.AlignmentFlag.AlignRight|Qt.AlignmentFlag.AlignTrailing|Qt.AlignmentFlag.AlignVCenter)
        self.le_ib_min.setReadOnly(True)

        self.grid_cal_manual.addWidget(self.le_ib_min, 5, 4, 1, 1)

        self.lbl_hdr_ic = QLabel(self.widget_cal_manual)
        self.lbl_hdr_ic.setObjectName(u"lbl_hdr_ic")
        self.lbl_hdr_ic.setFont(font)
        self.lbl_hdr_ic.setAlignment(Qt.AlignmentFlag.AlignCenter)

        self.grid_cal_manual.addWidget(self.lbl_hdr_ic, 6, 0, 1, 1)

        self.lbl_hdr_ref_val_min = QLabel(self.widget_cal_manual)
        self.lbl_hdr_ref_val_min.setObjectName(u"lbl_hdr_ref_val_min")
        self.lbl_hdr_ref_val_min.setMinimumSize(QSize(90, 0))
        self.lbl_hdr_ref_val_min.setFont(font)
        self.lbl_hdr_ref_val_min.setAlignment(Qt.AlignmentFlag.AlignCenter)

        self.grid_cal_manual.addWidget(self.lbl_hdr_ref_val_min, 0, 3, 1, 1)

        self.lbl_hdr_ua = QLabel(self.widget_cal_manual)
        self.lbl_hdr_ua.setObjectName(u"lbl_hdr_ua")
        self.lbl_hdr_ua.setFont(font)
        self.lbl_hdr_ua.setAlignment(Qt.AlignmentFlag.AlignCenter)

        self.grid_cal_manual.addWidget(self.lbl_hdr_ua, 1, 0, 1, 1)

        self.le_ic_max = QLineEdit(self.widget_cal_manual)
        self.le_ic_max.setObjectName(u"le_ic_max")
        sizePolicy5.setHeightForWidth(self.le_ic_max.sizePolicy().hasHeightForWidth())
        self.le_ic_max.setSizePolicy(sizePolicy5)
        self.le_ic_max.setMinimumSize(QSize(100, 0))
        self.le_ic_max.setAlignment(Qt.AlignmentFlag.AlignRight|Qt.AlignmentFlag.AlignTrailing|Qt.AlignmentFlag.AlignVCenter)
        self.le_ic_max.setReadOnly(True)

        self.grid_cal_manual.addWidget(self.le_ic_max, 6, 2, 1, 1)

        self.lbl_hdr_ib = QLabel(self.widget_cal_manual)
        self.lbl_hdr_ib.setObjectName(u"lbl_hdr_ib")
        self.lbl_hdr_ib.setFont(font)
        self.lbl_hdr_ib.setAlignment(Qt.AlignmentFlag.AlignCenter)

        self.grid_cal_manual.addWidget(self.lbl_hdr_ib, 5, 0, 1, 1)

        self.btn_cal_uc = QPushButton(self.widget_cal_manual)
        self.btn_cal_uc.setObjectName(u"btn_cal_uc")
        self.btn_cal_uc.setFont(font)

        self.grid_cal_manual.addWidget(self.btn_cal_uc, 3, 7, 1, 1)

        self.lbl_hdr_cal_single = QLabel(self.widget_cal_manual)
        self.lbl_hdr_cal_single.setObjectName(u"lbl_hdr_cal_single")
        self.lbl_hdr_cal_single.setFont(font)
        self.lbl_hdr_cal_single.setAlignment(Qt.AlignmentFlag.AlignCenter)

        self.grid_cal_manual.addWidget(self.lbl_hdr_cal_single, 0, 7, 1, 1)

        self.btn_cal_ia = QPushButton(self.widget_cal_manual)
        self.btn_cal_ia.setObjectName(u"btn_cal_ia")
        self.btn_cal_ia.setFont(font)

        self.grid_cal_manual.addWidget(self.btn_cal_ia, 4, 7, 1, 1)

        self.le_ub_max = QLineEdit(self.widget_cal_manual)
        self.le_ub_max.setObjectName(u"le_ub_max")
        sizePolicy5.setHeightForWidth(self.le_ub_max.sizePolicy().hasHeightForWidth())
        self.le_ub_max.setSizePolicy(sizePolicy5)
        self.le_ub_max.setMinimumSize(QSize(100, 0))
        self.le_ub_max.setAlignment(Qt.AlignmentFlag.AlignRight|Qt.AlignmentFlag.AlignTrailing|Qt.AlignmentFlag.AlignVCenter)
        self.le_ub_max.setReadOnly(True)

        self.grid_cal_manual.addWidget(self.le_ub_max, 2, 2, 1, 1)

        self.le_ib_max = QLineEdit(self.widget_cal_manual)
        self.le_ib_max.setObjectName(u"le_ib_max")
        sizePolicy5.setHeightForWidth(self.le_ib_max.sizePolicy().hasHeightForWidth())
        self.le_ib_max.setSizePolicy(sizePolicy5)
        self.le_ib_max.setMinimumSize(QSize(100, 0))
        self.le_ib_max.setAlignment(Qt.AlignmentFlag.AlignRight|Qt.AlignmentFlag.AlignTrailing|Qt.AlignmentFlag.AlignVCenter)
        self.le_ib_max.setReadOnly(True)

        self.grid_cal_manual.addWidget(self.le_ib_max, 5, 2, 1, 1)

        self.lbl_ref_val_ua_min = QLabel(self.widget_cal_manual)
        self.lbl_ref_val_ua_min.setObjectName(u"lbl_ref_val_ua_min")
        self.lbl_ref_val_ua_min.setFont(font)
        self.lbl_ref_val_ua_min.setAlignment(Qt.AlignmentFlag.AlignCenter)

        self.grid_cal_manual.addWidget(self.lbl_ref_val_ua_min, 1, 3, 1, 1)

        self.lbl_ref_val_ic = QLabel(self.widget_cal_manual)
        self.lbl_ref_val_ic.setObjectName(u"lbl_ref_val_ic")
        self.lbl_ref_val_ic.setFont(font)
        self.lbl_ref_val_ic.setAlignment(Qt.AlignmentFlag.AlignCenter)

        self.grid_cal_manual.addWidget(self.lbl_ref_val_ic, 6, 1, 1, 1)

        self.le_ub_ph = QLineEdit(self.widget_cal_manual)
        self.le_ub_ph.setObjectName(u"le_ub_ph")
        sizePolicy5.setHeightForWidth(self.le_ub_ph.sizePolicy().hasHeightForWidth())
        self.le_ub_ph.setSizePolicy(sizePolicy5)
        self.le_ub_ph.setMinimumSize(QSize(100, 0))
        self.le_ub_ph.setAlignment(Qt.AlignmentFlag.AlignRight|Qt.AlignmentFlag.AlignTrailing|Qt.AlignmentFlag.AlignVCenter)
        self.le_ub_ph.setReadOnly(True)

        self.grid_cal_manual.addWidget(self.le_ub_ph, 2, 6, 1, 1)

        self.le_ia_max = QLineEdit(self.widget_cal_manual)
        self.le_ia_max.setObjectName(u"le_ia_max")
        sizePolicy5.setHeightForWidth(self.le_ia_max.sizePolicy().hasHeightForWidth())
        self.le_ia_max.setSizePolicy(sizePolicy5)
        self.le_ia_max.setMinimumSize(QSize(100, 0))
        self.le_ia_max.setAlignment(Qt.AlignmentFlag.AlignRight|Qt.AlignmentFlag.AlignTrailing|Qt.AlignmentFlag.AlignVCenter)
        self.le_ia_max.setReadOnly(True)

        self.grid_cal_manual.addWidget(self.le_ia_max, 4, 2, 1, 1)

        self.lbl_ref_val_uc = QLabel(self.widget_cal_manual)
        self.lbl_ref_val_uc.setObjectName(u"lbl_ref_val_uc")
        self.lbl_ref_val_uc.setFont(font)
        self.lbl_ref_val_uc.setAlignment(Qt.AlignmentFlag.AlignCenter)

        self.grid_cal_manual.addWidget(self.lbl_ref_val_uc, 3, 1, 1, 1)

        self.le_ua_ph = QLineEdit(self.widget_cal_manual)
        self.le_ua_ph.setObjectName(u"le_ua_ph")
        sizePolicy5.setHeightForWidth(self.le_ua_ph.sizePolicy().hasHeightForWidth())
        self.le_ua_ph.setSizePolicy(sizePolicy5)
        self.le_ua_ph.setMinimumSize(QSize(100, 0))
        self.le_ua_ph.setAlignment(Qt.AlignmentFlag.AlignRight|Qt.AlignmentFlag.AlignTrailing|Qt.AlignmentFlag.AlignVCenter)
        self.le_ua_ph.setReadOnly(True)

        self.grid_cal_manual.addWidget(self.le_ua_ph, 1, 6, 1, 1)

        self.lbl_hdr_channel = QLabel(self.widget_cal_manual)
        self.lbl_hdr_channel.setObjectName(u"lbl_hdr_channel")
        self.lbl_hdr_channel.setMinimumSize(QSize(40, 0))
        self.lbl_hdr_channel.setFont(font)
        self.lbl_hdr_channel.setAlignment(Qt.AlignmentFlag.AlignCenter)

        self.grid_cal_manual.addWidget(self.lbl_hdr_channel, 0, 0, 1, 1)

        self.lbl_ref_val_ub_min = QLabel(self.widget_cal_manual)
        self.lbl_ref_val_ub_min.setObjectName(u"lbl_ref_val_ub_min")
        self.lbl_ref_val_ub_min.setFont(font)
        self.lbl_ref_val_ub_min.setAlignment(Qt.AlignmentFlag.AlignCenter)

        self.grid_cal_manual.addWidget(self.lbl_ref_val_ub_min, 2, 3, 1, 1)

        self.le_uc_max = QLineEdit(self.widget_cal_manual)
        self.le_uc_max.setObjectName(u"le_uc_max")
        sizePolicy5.setHeightForWidth(self.le_uc_max.sizePolicy().hasHeightForWidth())
        self.le_uc_max.setSizePolicy(sizePolicy5)
        self.le_uc_max.setMinimumSize(QSize(100, 0))
        self.le_uc_max.setAlignment(Qt.AlignmentFlag.AlignRight|Qt.AlignmentFlag.AlignTrailing|Qt.AlignmentFlag.AlignVCenter)
        self.le_uc_max.setReadOnly(True)

        self.grid_cal_manual.addWidget(self.le_uc_max, 3, 2, 1, 1)

        self.le_ub_min = QLineEdit(self.widget_cal_manual)
        self.le_ub_min.setObjectName(u"le_ub_min")
        sizePolicy5.setHeightForWidth(self.le_ub_min.sizePolicy().hasHeightForWidth())
        self.le_ub_min.setSizePolicy(sizePolicy5)
        self.le_ub_min.setMinimumSize(QSize(100, 0))
        self.le_ub_min.setAlignment(Qt.AlignmentFlag.AlignRight|Qt.AlignmentFlag.AlignTrailing|Qt.AlignmentFlag.AlignVCenter)
        self.le_ub_min.setReadOnly(True)

        self.grid_cal_manual.addWidget(self.le_ub_min, 2, 4, 1, 1)

        self.lbl_ref_ph_ia = QLabel(self.widget_cal_manual)
        self.lbl_ref_ph_ia.setObjectName(u"lbl_ref_ph_ia")
        self.lbl_ref_ph_ia.setFont(font)
        self.lbl_ref_ph_ia.setAlignment(Qt.AlignmentFlag.AlignCenter)

        self.grid_cal_manual.addWidget(self.lbl_ref_ph_ia, 4, 5, 1, 1)

        self.lbl_ref_ph_ub = QLabel(self.widget_cal_manual)
        self.lbl_ref_ph_ub.setObjectName(u"lbl_ref_ph_ub")
        self.lbl_ref_ph_ub.setFont(font)
        self.lbl_ref_ph_ub.setAlignment(Qt.AlignmentFlag.AlignCenter)

        self.grid_cal_manual.addWidget(self.lbl_ref_ph_ub, 2, 5, 1, 1)

        self.le_ia_ph = QLineEdit(self.widget_cal_manual)
        self.le_ia_ph.setObjectName(u"le_ia_ph")
        sizePolicy5.setHeightForWidth(self.le_ia_ph.sizePolicy().hasHeightForWidth())
        self.le_ia_ph.setSizePolicy(sizePolicy5)
        self.le_ia_ph.setMinimumSize(QSize(100, 0))
        self.le_ia_ph.setAlignment(Qt.AlignmentFlag.AlignRight|Qt.AlignmentFlag.AlignTrailing|Qt.AlignmentFlag.AlignVCenter)
        self.le_ia_ph.setReadOnly(True)

        self.grid_cal_manual.addWidget(self.le_ia_ph, 4, 6, 1, 1)

        self.lbl_hdr_uc = QLabel(self.widget_cal_manual)
        self.lbl_hdr_uc.setObjectName(u"lbl_hdr_uc")
        self.lbl_hdr_uc.setFont(font)
        self.lbl_hdr_uc.setAlignment(Qt.AlignmentFlag.AlignCenter)

        self.grid_cal_manual.addWidget(self.lbl_hdr_uc, 3, 0, 1, 1)

        self.lbl_ref_ph_ua = QLabel(self.widget_cal_manual)
        self.lbl_ref_ph_ua.setObjectName(u"lbl_ref_ph_ua")
        self.lbl_ref_ph_ua.setFont(font)
        self.lbl_ref_ph_ua.setAlignment(Qt.AlignmentFlag.AlignCenter)

        self.grid_cal_manual.addWidget(self.lbl_ref_ph_ua, 1, 5, 1, 1)

        self.lbl_ref_val_ib = QLabel(self.widget_cal_manual)
        self.lbl_ref_val_ib.setObjectName(u"lbl_ref_val_ib")
        self.lbl_ref_val_ib.setFont(font)
        self.lbl_ref_val_ib.setAlignment(Qt.AlignmentFlag.AlignCenter)

        self.grid_cal_manual.addWidget(self.lbl_ref_val_ib, 5, 1, 1, 1)

        self.lbl_hdr_cal_val = QLabel(self.widget_cal_manual)
        self.lbl_hdr_cal_val.setObjectName(u"lbl_hdr_cal_val")
        self.lbl_hdr_cal_val.setFont(font)
        self.lbl_hdr_cal_val.setAlignment(Qt.AlignmentFlag.AlignCenter)

        self.grid_cal_manual.addWidget(self.lbl_hdr_cal_val, 0, 2, 1, 1)

        self.btn_cal_ua = QPushButton(self.widget_cal_manual)
        self.btn_cal_ua.setObjectName(u"btn_cal_ua")
        self.btn_cal_ua.setFont(font)

        self.grid_cal_manual.addWidget(self.btn_cal_ua, 1, 7, 1, 1)

        self.lbl_ref_val_ua = QLabel(self.widget_cal_manual)
        self.lbl_ref_val_ua.setObjectName(u"lbl_ref_val_ua")
        self.lbl_ref_val_ua.setFont(font)
        self.lbl_ref_val_ua.setAlignment(Qt.AlignmentFlag.AlignCenter)

        self.grid_cal_manual.addWidget(self.lbl_ref_val_ua, 1, 1, 1, 1)

        self.lbl_hdr_ia = QLabel(self.widget_cal_manual)
        self.lbl_hdr_ia.setObjectName(u"lbl_hdr_ia")
        self.lbl_hdr_ia.setFont(font)
        self.lbl_hdr_ia.setAlignment(Qt.AlignmentFlag.AlignCenter)

        self.grid_cal_manual.addWidget(self.lbl_hdr_ia, 4, 0, 1, 1)

        self.lbl_ref_val_ub = QLabel(self.widget_cal_manual)
        self.lbl_ref_val_ub.setObjectName(u"lbl_ref_val_ub")
        self.lbl_ref_val_ub.setFont(font)
        self.lbl_ref_val_ub.setAlignment(Qt.AlignmentFlag.AlignCenter)

        self.grid_cal_manual.addWidget(self.lbl_ref_val_ub, 2, 1, 1, 1)

        self.le_ua_min = QLineEdit(self.widget_cal_manual)
        self.le_ua_min.setObjectName(u"le_ua_min")
        sizePolicy5.setHeightForWidth(self.le_ua_min.sizePolicy().hasHeightForWidth())
        self.le_ua_min.setSizePolicy(sizePolicy5)
        self.le_ua_min.setMinimumSize(QSize(100, 0))
        self.le_ua_min.setAlignment(Qt.AlignmentFlag.AlignRight|Qt.AlignmentFlag.AlignTrailing|Qt.AlignmentFlag.AlignVCenter)
        self.le_ua_min.setReadOnly(True)

        self.grid_cal_manual.addWidget(self.le_ua_min, 1, 4, 1, 1)

        self.le_ia_min = QLineEdit(self.widget_cal_manual)
        self.le_ia_min.setObjectName(u"le_ia_min")
        sizePolicy5.setHeightForWidth(self.le_ia_min.sizePolicy().hasHeightForWidth())
        self.le_ia_min.setSizePolicy(sizePolicy5)
        self.le_ia_min.setMinimumSize(QSize(100, 0))
        self.le_ia_min.setAlignment(Qt.AlignmentFlag.AlignRight|Qt.AlignmentFlag.AlignTrailing|Qt.AlignmentFlag.AlignVCenter)
        self.le_ia_min.setReadOnly(True)

        self.grid_cal_manual.addWidget(self.le_ia_min, 4, 4, 1, 1)

        self.le_ic_ph = QLineEdit(self.widget_cal_manual)
        self.le_ic_ph.setObjectName(u"le_ic_ph")
        sizePolicy5.setHeightForWidth(self.le_ic_ph.sizePolicy().hasHeightForWidth())
        self.le_ic_ph.setSizePolicy(sizePolicy5)
        self.le_ic_ph.setMinimumSize(QSize(100, 0))
        self.le_ic_ph.setAlignment(Qt.AlignmentFlag.AlignRight|Qt.AlignmentFlag.AlignTrailing|Qt.AlignmentFlag.AlignVCenter)
        self.le_ic_ph.setReadOnly(True)

        self.grid_cal_manual.addWidget(self.le_ic_ph, 6, 6, 1, 1)

        self.btn_refresh_3phase = QPushButton(self.widget_cal_manual)
        self.btn_refresh_3phase.setObjectName(u"btn_refresh_3phase")

        self.grid_cal_manual.addWidget(self.btn_refresh_3phase, 7, 6, 1, 1)

        self.lbl_ref_val_uc_min = QLabel(self.widget_cal_manual)
        self.lbl_ref_val_uc_min.setObjectName(u"lbl_ref_val_uc_min")
        self.lbl_ref_val_uc_min.setFont(font)
        self.lbl_ref_val_uc_min.setAlignment(Qt.AlignmentFlag.AlignCenter)

        self.grid_cal_manual.addWidget(self.lbl_ref_val_uc_min, 3, 3, 1, 1)

        self.btn_cal_all = QPushButton(self.widget_cal_manual)
        self.btn_cal_all.setObjectName(u"btn_cal_all")
        self.btn_cal_all.setFont(font)

        self.grid_cal_manual.addWidget(self.btn_cal_all, 7, 7, 1, 1)

        self.le_ua_max = QLineEdit(self.widget_cal_manual)
        self.le_ua_max.setObjectName(u"le_ua_max")
        sizePolicy5.setHeightForWidth(self.le_ua_max.sizePolicy().hasHeightForWidth())
        self.le_ua_max.setSizePolicy(sizePolicy5)
        self.le_ua_max.setMinimumSize(QSize(100, 0))
        self.le_ua_max.setAlignment(Qt.AlignmentFlag.AlignRight|Qt.AlignmentFlag.AlignTrailing|Qt.AlignmentFlag.AlignVCenter)
        self.le_ua_max.setReadOnly(True)

        self.grid_cal_manual.addWidget(self.le_ua_max, 1, 2, 1, 1)

        self.lbl_ref_val_ib_min = QLabel(self.widget_cal_manual)
        self.lbl_ref_val_ib_min.setObjectName(u"lbl_ref_val_ib_min")
        self.lbl_ref_val_ib_min.setFont(font)
        self.lbl_ref_val_ib_min.setAlignment(Qt.AlignmentFlag.AlignCenter)

        self.grid_cal_manual.addWidget(self.lbl_ref_val_ib_min, 5, 3, 1, 1)

        self.lbl_hdr_ub = QLabel(self.widget_cal_manual)
        self.lbl_hdr_ub.setObjectName(u"lbl_hdr_ub")
        self.lbl_hdr_ub.setFont(font)
        self.lbl_hdr_ub.setAlignment(Qt.AlignmentFlag.AlignCenter)

        self.grid_cal_manual.addWidget(self.lbl_hdr_ub, 2, 0, 1, 1)

        self.le_uc_min = QLineEdit(self.widget_cal_manual)
        self.le_uc_min.setObjectName(u"le_uc_min")
        sizePolicy5.setHeightForWidth(self.le_uc_min.sizePolicy().hasHeightForWidth())
        self.le_uc_min.setSizePolicy(sizePolicy5)
        self.le_uc_min.setMinimumSize(QSize(100, 0))
        self.le_uc_min.setAlignment(Qt.AlignmentFlag.AlignRight|Qt.AlignmentFlag.AlignTrailing|Qt.AlignmentFlag.AlignVCenter)
        self.le_uc_min.setReadOnly(True)

        self.grid_cal_manual.addWidget(self.le_uc_min, 3, 4, 1, 1)

        self.btn_cal_ub = QPushButton(self.widget_cal_manual)
        self.btn_cal_ub.setObjectName(u"btn_cal_ub")
        self.btn_cal_ub.setFont(font)

        self.grid_cal_manual.addWidget(self.btn_cal_ub, 2, 7, 1, 1)

        self.lbl_hdr_cal_ph = QLabel(self.widget_cal_manual)
        self.lbl_hdr_cal_ph.setObjectName(u"lbl_hdr_cal_ph")
        self.lbl_hdr_cal_ph.setFont(font)
        self.lbl_hdr_cal_ph.setAlignment(Qt.AlignmentFlag.AlignCenter)

        self.grid_cal_manual.addWidget(self.lbl_hdr_cal_ph, 0, 6, 1, 1)

        self.btn_cal_ic = QPushButton(self.widget_cal_manual)
        self.btn_cal_ic.setObjectName(u"btn_cal_ic")
        self.btn_cal_ic.setFont(font)

        self.grid_cal_manual.addWidget(self.btn_cal_ic, 6, 7, 1, 1)

        self.lbl_ref_ph_ic = QLabel(self.widget_cal_manual)
        self.lbl_ref_ph_ic.setObjectName(u"lbl_ref_ph_ic")
        self.lbl_ref_ph_ic.setFont(font)
        self.lbl_ref_ph_ic.setAlignment(Qt.AlignmentFlag.AlignCenter)

        self.grid_cal_manual.addWidget(self.lbl_ref_ph_ic, 6, 5, 1, 1)

        self.lbl_ref_val_ic_min = QLabel(self.widget_cal_manual)
        self.lbl_ref_val_ic_min.setObjectName(u"lbl_ref_val_ic_min")
        self.lbl_ref_val_ic_min.setFont(font)
        self.lbl_ref_val_ic_min.setAlignment(Qt.AlignmentFlag.AlignCenter)

        self.grid_cal_manual.addWidget(self.lbl_ref_val_ic_min, 6, 3, 1, 1)

        self.lbl_ref_ph_ib = QLabel(self.widget_cal_manual)
        self.lbl_ref_ph_ib.setObjectName(u"lbl_ref_ph_ib")
        self.lbl_ref_ph_ib.setFont(font)
        self.lbl_ref_ph_ib.setAlignment(Qt.AlignmentFlag.AlignCenter)

        self.grid_cal_manual.addWidget(self.lbl_ref_ph_ib, 5, 5, 1, 1)

        self.le_ic_min = QLineEdit(self.widget_cal_manual)
        self.le_ic_min.setObjectName(u"le_ic_min")
        sizePolicy5.setHeightForWidth(self.le_ic_min.sizePolicy().hasHeightForWidth())
        self.le_ic_min.setSizePolicy(sizePolicy5)
        self.le_ic_min.setMinimumSize(QSize(100, 0))
        self.le_ic_min.setAlignment(Qt.AlignmentFlag.AlignRight|Qt.AlignmentFlag.AlignTrailing|Qt.AlignmentFlag.AlignVCenter)
        self.le_ic_min.setReadOnly(True)

        self.grid_cal_manual.addWidget(self.le_ic_min, 6, 4, 1, 1)

        self.le_ib_ph = QLineEdit(self.widget_cal_manual)
        self.le_ib_ph.setObjectName(u"le_ib_ph")
        sizePolicy5.setHeightForWidth(self.le_ib_ph.sizePolicy().hasHeightForWidth())
        self.le_ib_ph.setSizePolicy(sizePolicy5)
        self.le_ib_ph.setMinimumSize(QSize(100, 0))
        self.le_ib_ph.setAlignment(Qt.AlignmentFlag.AlignRight|Qt.AlignmentFlag.AlignTrailing|Qt.AlignmentFlag.AlignVCenter)
        self.le_ib_ph.setReadOnly(True)

        self.grid_cal_manual.addWidget(self.le_ib_ph, 5, 6, 1, 1)

        self.lbl_ref_val_ia_min = QLabel(self.widget_cal_manual)
        self.lbl_ref_val_ia_min.setObjectName(u"lbl_ref_val_ia_min")
        self.lbl_ref_val_ia_min.setFont(font)
        self.lbl_ref_val_ia_min.setAlignment(Qt.AlignmentFlag.AlignCenter)

        self.grid_cal_manual.addWidget(self.lbl_ref_val_ia_min, 4, 3, 1, 1)

        self.progressBar_cal = QProgressBar(self.widget_cal_manual)
        self.progressBar_cal.setObjectName(u"progressBar_cal")
        self.progressBar_cal.setStyleSheet(u"QProgressBar {\n"
"    border: 1px solid #CCCCCC;     /* \u7ec6\u8fb9\u6846 */\n"
"    border-radius: 8px;            /* \u5706\u89d2 */\n"
"    text-align: center;            /* \u5c45\u4e2d\u663e\u793a\u6587\u5b57 */\n"
"    background-color: #F0F0F0;     /* \u6d45\u7070\u80cc\u666f */\n"
"    color: #333333;                /* \u6587\u5b57\u989c\u8272 */\n"
"    font-size: 11pt;\n"
"    height: 20px;\n"
"}\n"
"\n"
"QProgressBar::chunk {\n"
"    border-radius: 8px;             /* \u548c\u6574\u4f53\u5706\u89d2\u4e00\u81f4 */\n"
"    background-color: #4CAF50;      /* \u7eff\u8272\u5757 */\n"
"}\n"
"")
        self.progressBar_cal.setValue(0)

        self.grid_cal_manual.addWidget(self.progressBar_cal, 7, 0, 1, 4)

        self.btn_cal_ib = QPushButton(self.widget_cal_manual)
        self.btn_cal_ib.setObjectName(u"btn_cal_ib")
        self.btn_cal_ib.setFont(font)

        self.grid_cal_manual.addWidget(self.btn_cal_ib, 5, 7, 1, 1)

        self.lbl_ref_val_ia = QLabel(self.widget_cal_manual)
        self.lbl_ref_val_ia.setObjectName(u"lbl_ref_val_ia")
        self.lbl_ref_val_ia.setFont(font)
        self.lbl_ref_val_ia.setAlignment(Qt.AlignmentFlag.AlignCenter)

        self.grid_cal_manual.addWidget(self.lbl_ref_val_ia, 4, 1, 1, 1)

        self.le_uc_ph = QLineEdit(self.widget_cal_manual)
        self.le_uc_ph.setObjectName(u"le_uc_ph")
        sizePolicy5.setHeightForWidth(self.le_uc_ph.sizePolicy().hasHeightForWidth())
        self.le_uc_ph.setSizePolicy(sizePolicy5)
        self.le_uc_ph.setMinimumSize(QSize(100, 0))
        self.le_uc_ph.setAlignment(Qt.AlignmentFlag.AlignRight|Qt.AlignmentFlag.AlignTrailing|Qt.AlignmentFlag.AlignVCenter)
        self.le_uc_ph.setReadOnly(True)

        self.grid_cal_manual.addWidget(self.le_uc_ph, 3, 6, 1, 1)

        self.rb_range_max = QRadioButton(self.widget_cal_manual)
        self.rb_range_max.setObjectName(u"rb_range_max")
        self.rb_range_max.setChecked(True)

        self.grid_cal_manual.addWidget(self.rb_range_max, 7, 4, 1, 1)

        self.rb_range_min = QRadioButton(self.widget_cal_manual)
        self.rb_range_min.setObjectName(u"rb_range_min")

        self.grid_cal_manual.addWidget(self.rb_range_min, 7, 5, 1, 1)


        self.verticalLayout.addLayout(self.grid_cal_manual)


        self.vboxLayout1.addWidget(self.widget_cal_manual)

        self.tabWidget.addTab(self.tab_cal_manual, "")
        self.tab = QWidget()
        self.tab.setObjectName(u"tab")
        self.tabWidget.addTab(self.tab, "")

        self.vboxLayout.addWidget(self.tabWidget)

        self.widget_log = QWidget(self.centralwidget)
        self.widget_log.setObjectName(u"widget_log")
        sizePolicy6 = QSizePolicy(QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Expanding)
        sizePolicy6.setHorizontalStretch(0)
        sizePolicy6.setVerticalStretch(0)
        sizePolicy6.setHeightForWidth(self.widget_log.sizePolicy().hasHeightForWidth())
        self.widget_log.setSizePolicy(sizePolicy6)
        self.gridLayout_2 = QGridLayout(self.widget_log)
        self.gridLayout_2.setObjectName(u"gridLayout_2")
        self.label = QLabel(self.widget_log)
        self.label.setObjectName(u"label")

        self.gridLayout_2.addWidget(self.label, 0, 1, 1, 1)

        self.tb_log = QTextBrowser(self.widget_log)
        self.tb_log.setObjectName(u"tb_log")
        self.tb_log.setMinimumSize(QSize(0, 0))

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
        self.le_ip.setText("")
        self.le_ip.setPlaceholderText(QCoreApplication.translate("MainWindow", u"IP", None))
        self.le_username.setText("")
        self.le_username.setPlaceholderText(QCoreApplication.translate("MainWindow", u"\u7528\u6237\u540d", None))
        self.le_password.setText("")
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
        self.lbl_board_resource.setText(QCoreApplication.translate("MainWindow", u"\u677f\u5361\u8d44\u6e90:", None))
        self.lbl_lib_version.setText(QCoreApplication.translate("MainWindow", u"Libcmx \u5e93\u7248\u672c\uff1a", None))
        self.lbl_board_select.setText(QCoreApplication.translate("MainWindow", u"\u677f\u5361\u9009\u62e9\uff1a", None))
        self.le_lib_version.setText("")
        self.le_board_num.setText("")
        self.lbl_board_num.setText(QCoreApplication.translate("MainWindow", u"\u677f\u5361\u6570\u91cf\uff1a", None))
        self.lbl_hdr_cal_val_min.setText(QCoreApplication.translate("MainWindow", u"\u8bfb\u53d6\u503c", None))
        self.lbl_hdr_ref_ph.setText(QCoreApplication.translate("MainWindow", u"\u53c2\u8003\u76f8\u4f4d(\u00b0)", None))
        self.lbl_hdr_ref_val.setText(QCoreApplication.translate("MainWindow", u"\u6700\u5927\u91cf\u7a0b", None))
        self.lbl_ref_ph_uc.setText(QCoreApplication.translate("MainWindow", u"120.0000 \u00b0", None))
        self.lbl_hdr_ic.setText(QCoreApplication.translate("MainWindow", u"Ic", None))
        self.lbl_hdr_ref_val_min.setText(QCoreApplication.translate("MainWindow", u"\u6700\u5c0f\u91cf\u7a0b", None))
        self.lbl_hdr_ua.setText(QCoreApplication.translate("MainWindow", u"Ua", None))
        self.lbl_hdr_ib.setText(QCoreApplication.translate("MainWindow", u"Ib", None))
        self.btn_cal_uc.setText(QCoreApplication.translate("MainWindow", u"\u6821\u51c6", None))
        self.lbl_hdr_cal_single.setText(QCoreApplication.translate("MainWindow", u"\u5355\u72ec\u6821\u51c6", None))
        self.btn_cal_ia.setText(QCoreApplication.translate("MainWindow", u"\u6821\u51c6", None))
        self.lbl_ref_val_ua_min.setText(QCoreApplication.translate("MainWindow", u"11.5470 V", None))
        self.lbl_ref_val_ic.setText(QCoreApplication.translate("MainWindow", u"5.0000 A", None))
        self.lbl_ref_val_uc.setText(QCoreApplication.translate("MainWindow", u"57.7350 V", None))
        self.lbl_hdr_channel.setText(QCoreApplication.translate("MainWindow", u"\u901a\u9053", None))
        self.lbl_ref_val_ub_min.setText(QCoreApplication.translate("MainWindow", u"11.5470 V", None))
        self.lbl_ref_ph_ia.setText(QCoreApplication.translate("MainWindow", u"0.0000 \u00b0", None))
        self.lbl_ref_ph_ub.setText(QCoreApplication.translate("MainWindow", u"-120.0000 \u00b0", None))
        self.lbl_hdr_uc.setText(QCoreApplication.translate("MainWindow", u"Uc", None))
        self.lbl_ref_ph_ua.setText(QCoreApplication.translate("MainWindow", u"0.0000 \u00b0", None))
        self.lbl_ref_val_ib.setText(QCoreApplication.translate("MainWindow", u"5.0000 A", None))
        self.lbl_hdr_cal_val.setText(QCoreApplication.translate("MainWindow", u"\u8bfb\u53d6\u503c", None))
        self.btn_cal_ua.setText(QCoreApplication.translate("MainWindow", u"\u6821\u51c6", None))
        self.lbl_ref_val_ua.setText(QCoreApplication.translate("MainWindow", u"57.7350 V", None))
        self.lbl_hdr_ia.setText(QCoreApplication.translate("MainWindow", u"Ia", None))
        self.lbl_ref_val_ub.setText(QCoreApplication.translate("MainWindow", u"57.7350 V", None))
        self.btn_refresh_3phase.setText(QCoreApplication.translate("MainWindow", u"\u5237\u65b0\u8bfb\u53d6\u503c", None))
        self.lbl_ref_val_uc_min.setText(QCoreApplication.translate("MainWindow", u"11.5470 V", None))
        self.btn_cal_all.setText(QCoreApplication.translate("MainWindow", u"\u6821\u51c6\u5168\u90e8", None))
        self.le_ua_max.setText("")
        self.lbl_ref_val_ib_min.setText(QCoreApplication.translate("MainWindow", u"1.0000 A", None))
        self.lbl_hdr_ub.setText(QCoreApplication.translate("MainWindow", u"Ub", None))
        self.btn_cal_ub.setText(QCoreApplication.translate("MainWindow", u"\u6821\u51c6", None))
        self.lbl_hdr_cal_ph.setText(QCoreApplication.translate("MainWindow", u" \u6821\u51c6\u76f8\u4f4d(\u00b0) ", None))
        self.btn_cal_ic.setText(QCoreApplication.translate("MainWindow", u"\u6821\u51c6", None))
        self.lbl_ref_ph_ic.setText(QCoreApplication.translate("MainWindow", u"120.0000 \u00b0", None))
        self.lbl_ref_val_ic_min.setText(QCoreApplication.translate("MainWindow", u"1.0000 A", None))
        self.lbl_ref_ph_ib.setText(QCoreApplication.translate("MainWindow", u"-120.0000 \u00b0", None))
        self.lbl_ref_val_ia_min.setText(QCoreApplication.translate("MainWindow", u"1.0000 A", None))
        self.btn_cal_ib.setText(QCoreApplication.translate("MainWindow", u"\u6821\u51c6", None))
        self.lbl_ref_val_ia.setText(QCoreApplication.translate("MainWindow", u"5.0000 A", None))
        self.rb_range_max.setText(QCoreApplication.translate("MainWindow", u"\u6700\u5927\u91cf\u7a0b", None))
        self.rb_range_min.setText(QCoreApplication.translate("MainWindow", u"\u6700\u5c0f\u91cf\u7a0b", None))
        self.tabWidget.setTabText(self.tabWidget.indexOf(self.tab_cal_manual), QCoreApplication.translate("MainWindow", u"\u6821\u51c6", None))
        self.tabWidget.setTabText(self.tabWidget.indexOf(self.tab), QCoreApplication.translate("MainWindow", u"\u9875", None))
        self.label.setText(QCoreApplication.translate("MainWindow", u"\u65e5\u5fd7\u7a97\u53e3\uff1a", None))
    # retranslateUi

