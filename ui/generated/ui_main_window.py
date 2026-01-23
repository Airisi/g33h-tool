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
    QMainWindow, QPushButton, QRadioButton, QSizePolicy,
    QStatusBar, QTabWidget, QTextBrowser, QVBoxLayout,
    QWidget)

class Ui_MainWindow(object):
    def setupUi(self, MainWindow):
        if not MainWindow.objectName():
            MainWindow.setObjectName(u"MainWindow")
        MainWindow.resize(1075, 674)
        self.centralwidget = QWidget(MainWindow)
        self.centralwidget.setObjectName(u"centralwidget")
        self.vboxLayout = QVBoxLayout(self.centralwidget)
        self.vboxLayout.setObjectName(u"vboxLayout")
        self.hl_ssh = QHBoxLayout()
        self.hl_ssh.setObjectName(u"hl_ssh")
        self.hl_ssh.setSizeConstraint(QLayout.SizeConstraint.SetMinimumSize)
        self.le_ip = QLineEdit(self.centralwidget)
        self.le_ip.setObjectName(u"le_ip")
        font = QFont()
        font.setPointSize(11)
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

        self.widget_info = QWidget(self.centralwidget)
        self.widget_info.setObjectName(u"widget_info")
        sizePolicy1 = QSizePolicy(QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Fixed)
        sizePolicy1.setHorizontalStretch(0)
        sizePolicy1.setVerticalStretch(0)
        sizePolicy1.setHeightForWidth(self.widget_info.sizePolicy().hasHeightForWidth())
        self.widget_info.setSizePolicy(sizePolicy1)
        self.widget_info.setMinimumSize(QSize(0, 50))
        self.horizontalLayout_2 = QHBoxLayout(self.widget_info)
        self.horizontalLayout_2.setObjectName(u"horizontalLayout_2")
        self.lbl_lib_version = QLabel(self.widget_info)
        self.lbl_lib_version.setObjectName(u"lbl_lib_version")
        sizePolicy2 = QSizePolicy(QSizePolicy.Policy.Preferred, QSizePolicy.Policy.Preferred)
        sizePolicy2.setHorizontalStretch(0)
        sizePolicy2.setVerticalStretch(0)
        sizePolicy2.setHeightForWidth(self.lbl_lib_version.sizePolicy().hasHeightForWidth())
        self.lbl_lib_version.setSizePolicy(sizePolicy2)
        font1 = QFont()
        font1.setFamilies([u"\u5fae\u8f6f\u96c5\u9ed1"])
        font1.setPointSize(11)
        self.lbl_lib_version.setFont(font1)
        self.lbl_lib_version.setAlignment(Qt.AlignmentFlag.AlignLeading|Qt.AlignmentFlag.AlignLeft|Qt.AlignmentFlag.AlignVCenter)

        self.horizontalLayout_2.addWidget(self.lbl_lib_version)

        self.le_lib_version = QLineEdit(self.widget_info)
        self.le_lib_version.setObjectName(u"le_lib_version")
        sizePolicy.setHeightForWidth(self.le_lib_version.sizePolicy().hasHeightForWidth())
        self.le_lib_version.setSizePolicy(sizePolicy)
        self.le_lib_version.setMinimumSize(QSize(70, 30))
        self.le_lib_version.setMaximumSize(QSize(70, 25))
        self.le_lib_version.setFont(font)
        self.le_lib_version.setAlignment(Qt.AlignmentFlag.AlignCenter)
        self.le_lib_version.setReadOnly(True)

        self.horizontalLayout_2.addWidget(self.le_lib_version)

        self.lbl_board_num = QLabel(self.widget_info)
        self.lbl_board_num.setObjectName(u"lbl_board_num")
        sizePolicy2.setHeightForWidth(self.lbl_board_num.sizePolicy().hasHeightForWidth())
        self.lbl_board_num.setSizePolicy(sizePolicy2)
        self.lbl_board_num.setFont(font1)
        self.lbl_board_num.setAlignment(Qt.AlignmentFlag.AlignLeading|Qt.AlignmentFlag.AlignLeft|Qt.AlignmentFlag.AlignVCenter)

        self.horizontalLayout_2.addWidget(self.lbl_board_num)

        self.le_board_num = QLineEdit(self.widget_info)
        self.le_board_num.setObjectName(u"le_board_num")
        sizePolicy2.setHeightForWidth(self.le_board_num.sizePolicy().hasHeightForWidth())
        self.le_board_num.setSizePolicy(sizePolicy2)
        self.le_board_num.setMinimumSize(QSize(70, 30))
        self.le_board_num.setMaximumSize(QSize(70, 25))
        self.le_board_num.setFont(font)
        self.le_board_num.setAlignment(Qt.AlignmentFlag.AlignCenter)
        self.le_board_num.setReadOnly(True)

        self.horizontalLayout_2.addWidget(self.le_board_num)

        self.lbl_board_slot_2 = QLabel(self.widget_info)
        self.lbl_board_slot_2.setObjectName(u"lbl_board_slot_2")
        sizePolicy2.setHeightForWidth(self.lbl_board_slot_2.sizePolicy().hasHeightForWidth())
        self.lbl_board_slot_2.setSizePolicy(sizePolicy2)
        self.lbl_board_slot_2.setFont(font1)
        self.lbl_board_slot_2.setAlignment(Qt.AlignmentFlag.AlignLeading|Qt.AlignmentFlag.AlignLeft|Qt.AlignmentFlag.AlignVCenter)

        self.horizontalLayout_2.addWidget(self.lbl_board_slot_2)

        self.cmb_board_type = QComboBox(self.widget_info)
        self.cmb_board_type.setObjectName(u"cmb_board_type")
        sizePolicy.setHeightForWidth(self.cmb_board_type.sizePolicy().hasHeightForWidth())
        self.cmb_board_type.setSizePolicy(sizePolicy)
        self.cmb_board_type.setMinimumSize(QSize(120, 30))
        self.cmb_board_type.setMaximumSize(QSize(120, 30))
        self.cmb_board_type.setFont(font1)

        self.horizontalLayout_2.addWidget(self.cmb_board_type)

        self.lbl_board_resource = QLabel(self.widget_info)
        self.lbl_board_resource.setObjectName(u"lbl_board_resource")
        sizePolicy2.setHeightForWidth(self.lbl_board_resource.sizePolicy().hasHeightForWidth())
        self.lbl_board_resource.setSizePolicy(sizePolicy2)
        self.lbl_board_resource.setFont(font1)
        self.lbl_board_resource.setAlignment(Qt.AlignmentFlag.AlignLeading|Qt.AlignmentFlag.AlignLeft|Qt.AlignmentFlag.AlignVCenter)

        self.horizontalLayout_2.addWidget(self.lbl_board_resource)

        self.le_board_resource = QLineEdit(self.widget_info)
        self.le_board_resource.setObjectName(u"le_board_resource")
        sizePolicy3 = QSizePolicy(QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Maximum)
        sizePolicy3.setHorizontalStretch(0)
        sizePolicy3.setVerticalStretch(0)
        sizePolicy3.setHeightForWidth(self.le_board_resource.sizePolicy().hasHeightForWidth())
        self.le_board_resource.setSizePolicy(sizePolicy3)
        self.le_board_resource.setMinimumSize(QSize(0, 30))
        self.le_board_resource.setFont(font)
        self.le_board_resource.setReadOnly(True)

        self.horizontalLayout_2.addWidget(self.le_board_resource)


        self.vboxLayout.addWidget(self.widget_info)

        self.tabWidget = QTabWidget(self.centralwidget)
        self.tabWidget.setObjectName(u"tabWidget")
        sizePolicy2.setHeightForWidth(self.tabWidget.sizePolicy().hasHeightForWidth())
        self.tabWidget.setSizePolicy(sizePolicy2)
        self.tabWidget.setFont(font)
        self.tab_cal_auto = QWidget()
        self.tab_cal_auto.setObjectName(u"tab_cal_auto")
        self.vboxLayout1 = QVBoxLayout(self.tab_cal_auto)
        self.vboxLayout1.setObjectName(u"vboxLayout1")
        self.widget_cal_auto = QWidget(self.tab_cal_auto)
        self.widget_cal_auto.setObjectName(u"widget_cal_auto")
        self.verticalLayout_2 = QVBoxLayout(self.widget_cal_auto)
        self.verticalLayout_2.setObjectName(u"verticalLayout_2")
        self.grid_cal_auto = QGridLayout()
        self.grid_cal_auto.setSpacing(6)
        self.grid_cal_auto.setObjectName(u"grid_cal_auto")
        self.grid_cal_auto.setSizeConstraint(QLayout.SizeConstraint.SetNoConstraint)
        self.lbl_hdr_ia_auto = QLabel(self.widget_cal_auto)
        self.lbl_hdr_ia_auto.setObjectName(u"lbl_hdr_ia_auto")
        self.lbl_hdr_ia_auto.setFont(font)
        self.lbl_hdr_ia_auto.setAlignment(Qt.AlignmentFlag.AlignCenter)

        self.grid_cal_auto.addWidget(self.lbl_hdr_ia_auto, 4, 0, 1, 1)

        self.lbl_ref_ph_ub_auto = QLabel(self.widget_cal_auto)
        self.lbl_ref_ph_ub_auto.setObjectName(u"lbl_ref_ph_ub_auto")
        self.lbl_ref_ph_ub_auto.setFont(font)
        self.lbl_ref_ph_ub_auto.setAlignment(Qt.AlignmentFlag.AlignCenter)

        self.grid_cal_auto.addWidget(self.lbl_ref_ph_ub_auto, 2, 7, 1, 1)

        self.lbl_ref_val_uc_auto = QLabel(self.widget_cal_auto)
        self.lbl_ref_val_uc_auto.setObjectName(u"lbl_ref_val_uc_auto")
        self.lbl_ref_val_uc_auto.setFont(font)
        self.lbl_ref_val_uc_auto.setAlignment(Qt.AlignmentFlag.AlignCenter)

        self.grid_cal_auto.addWidget(self.lbl_ref_val_uc_auto, 3, 1, 1, 1)

        self.lbl_cal_val_ib_auto = QLabel(self.widget_cal_auto)
        self.lbl_cal_val_ib_auto.setObjectName(u"lbl_cal_val_ib_auto")
        self.lbl_cal_val_ib_auto.setFont(font)
        self.lbl_cal_val_ib_auto.setStyleSheet(u"QLabel {\n"
"    border: 1px solid #90CAF9;\n"
"    padding: 8px;\n"
"    background-color: #E3F2FD;\n"
"    color: #0D47A1;\n"
"}\n"
"")
        self.lbl_cal_val_ib_auto.setAlignment(Qt.AlignmentFlag.AlignCenter)

        self.grid_cal_auto.addWidget(self.lbl_cal_val_ib_auto, 5, 3, 1, 1)

        self.btn_cal_ic_auto = QPushButton(self.widget_cal_auto)
        self.btn_cal_ic_auto.setObjectName(u"btn_cal_ic_auto")
        self.btn_cal_ic_auto.setFont(font)

        self.grid_cal_auto.addWidget(self.btn_cal_ic_auto, 6, 10, 1, 1)

        self.lbl_cal_ph_uc_auto = QLabel(self.widget_cal_auto)
        self.lbl_cal_ph_uc_auto.setObjectName(u"lbl_cal_ph_uc_auto")
        self.lbl_cal_ph_uc_auto.setFont(font)
        self.lbl_cal_ph_uc_auto.setStyleSheet(u"QLabel {\n"
"    border: 1px solid #90CAF9;\n"
"    padding: 8px;\n"
"    background-color: #E3F2FD;\n"
"    color: #0D47A1;\n"
"}\n"
"")
        self.lbl_cal_ph_uc_auto.setAlignment(Qt.AlignmentFlag.AlignCenter)

        self.grid_cal_auto.addWidget(self.lbl_cal_ph_uc_auto, 3, 9, 1, 1)

        self.lbl_hdr_ref_val_auto = QLabel(self.widget_cal_auto)
        self.lbl_hdr_ref_val_auto.setObjectName(u"lbl_hdr_ref_val_auto")
        self.lbl_hdr_ref_val_auto.setFont(font)
        self.lbl_hdr_ref_val_auto.setAlignment(Qt.AlignmentFlag.AlignCenter)

        self.grid_cal_auto.addWidget(self.lbl_hdr_ref_val_auto, 0, 1, 1, 1)

        self.lbl_cal_val_ib_min_auto = QLabel(self.widget_cal_auto)
        self.lbl_cal_val_ib_min_auto.setObjectName(u"lbl_cal_val_ib_min_auto")
        self.lbl_cal_val_ib_min_auto.setFont(font)
        self.lbl_cal_val_ib_min_auto.setStyleSheet(u"QLabel {\n"
"    border: 1px solid #90CAF9;\n"
"    padding: 8px;\n"
"    background-color: #E3F2FD;\n"
"    color: #0D47A1;\n"
"}\n"
"")
        self.lbl_cal_val_ib_min_auto.setAlignment(Qt.AlignmentFlag.AlignCenter)

        self.grid_cal_auto.addWidget(self.lbl_cal_val_ib_min_auto, 5, 6, 1, 1)

        self.lbl_ref_val_ua_auto = QLabel(self.widget_cal_auto)
        self.lbl_ref_val_ua_auto.setObjectName(u"lbl_ref_val_ua_auto")
        self.lbl_ref_val_ua_auto.setFont(font)
        self.lbl_ref_val_ua_auto.setAlignment(Qt.AlignmentFlag.AlignCenter)

        self.grid_cal_auto.addWidget(self.lbl_ref_val_ua_auto, 1, 1, 1, 1)

        self.lbl_hdr_cal_single_auto = QLabel(self.widget_cal_auto)
        self.lbl_hdr_cal_single_auto.setObjectName(u"lbl_hdr_cal_single_auto")
        self.lbl_hdr_cal_single_auto.setFont(font)
        self.lbl_hdr_cal_single_auto.setAlignment(Qt.AlignmentFlag.AlignCenter)

        self.grid_cal_auto.addWidget(self.lbl_hdr_cal_single_auto, 0, 10, 1, 1)

        self.lbl_orig_val_uc_min_auto = QLabel(self.widget_cal_auto)
        self.lbl_orig_val_uc_min_auto.setObjectName(u"lbl_orig_val_uc_min_auto")
        self.lbl_orig_val_uc_min_auto.setFont(font)
        self.lbl_orig_val_uc_min_auto.setStyleSheet(u"QLabel {\n"
"    border: 1px solid #BDBDBD;\n"
"    padding: 8px;\n"
"    background-color: #F7F7F7;\n"
"    color: #333333;\n"
"}\n"
"\n"
"")
        self.lbl_orig_val_uc_min_auto.setAlignment(Qt.AlignmentFlag.AlignCenter)

        self.grid_cal_auto.addWidget(self.lbl_orig_val_uc_min_auto, 3, 5, 1, 1)

        self.lbl_ref_ph_ic_auto = QLabel(self.widget_cal_auto)
        self.lbl_ref_ph_ic_auto.setObjectName(u"lbl_ref_ph_ic_auto")
        self.lbl_ref_ph_ic_auto.setFont(font)
        self.lbl_ref_ph_ic_auto.setAlignment(Qt.AlignmentFlag.AlignCenter)

        self.grid_cal_auto.addWidget(self.lbl_ref_ph_ic_auto, 6, 7, 1, 1)

        self.lbl_orig_ph_ic_auto = QLabel(self.widget_cal_auto)
        self.lbl_orig_ph_ic_auto.setObjectName(u"lbl_orig_ph_ic_auto")
        self.lbl_orig_ph_ic_auto.setFont(font)
        self.lbl_orig_ph_ic_auto.setStyleSheet(u"QLabel {\n"
"    border: 1px solid #BDBDBD;\n"
"    padding: 8px;\n"
"    background-color: #F7F7F7;\n"
"    color: #333333;\n"
"}\n"
"")
        self.lbl_orig_ph_ic_auto.setAlignment(Qt.AlignmentFlag.AlignCenter)

        self.grid_cal_auto.addWidget(self.lbl_orig_ph_ic_auto, 6, 8, 1, 1)

        self.lbl_ref_val_ib_min_auto = QLabel(self.widget_cal_auto)
        self.lbl_ref_val_ib_min_auto.setObjectName(u"lbl_ref_val_ib_min_auto")
        self.lbl_ref_val_ib_min_auto.setFont(font)
        self.lbl_ref_val_ib_min_auto.setAlignment(Qt.AlignmentFlag.AlignCenter)

        self.grid_cal_auto.addWidget(self.lbl_ref_val_ib_min_auto, 5, 4, 1, 1)

        self.rb_range_min_auto = QRadioButton(self.widget_cal_auto)
        self.rb_range_min_auto.setObjectName(u"rb_range_min_auto")
        self.rb_range_min_auto.setChecked(False)

        self.grid_cal_auto.addWidget(self.rb_range_min_auto, 7, 9, 1, 1)

        self.lbl_hdr_cal_val_auto = QLabel(self.widget_cal_auto)
        self.lbl_hdr_cal_val_auto.setObjectName(u"lbl_hdr_cal_val_auto")
        self.lbl_hdr_cal_val_auto.setFont(font)
        self.lbl_hdr_cal_val_auto.setAlignment(Qt.AlignmentFlag.AlignCenter)

        self.grid_cal_auto.addWidget(self.lbl_hdr_cal_val_auto, 0, 3, 1, 1)

        self.lbl_ref_val_ub_min_auto = QLabel(self.widget_cal_auto)
        self.lbl_ref_val_ub_min_auto.setObjectName(u"lbl_ref_val_ub_min_auto")
        self.lbl_ref_val_ub_min_auto.setFont(font)
        self.lbl_ref_val_ub_min_auto.setAlignment(Qt.AlignmentFlag.AlignCenter)

        self.grid_cal_auto.addWidget(self.lbl_ref_val_ub_min_auto, 2, 4, 1, 1)

        self.lbl_hdr_uc_auto = QLabel(self.widget_cal_auto)
        self.lbl_hdr_uc_auto.setObjectName(u"lbl_hdr_uc_auto")
        self.lbl_hdr_uc_auto.setFont(font)
        self.lbl_hdr_uc_auto.setAlignment(Qt.AlignmentFlag.AlignCenter)

        self.grid_cal_auto.addWidget(self.lbl_hdr_uc_auto, 3, 0, 1, 1)

        self.btn_cal_all_auto = QPushButton(self.widget_cal_auto)
        self.btn_cal_all_auto.setObjectName(u"btn_cal_all_auto")
        self.btn_cal_all_auto.setFont(font)

        self.grid_cal_auto.addWidget(self.btn_cal_all_auto, 7, 10, 1, 1)

        self.lbl_ref_val_ia_auto = QLabel(self.widget_cal_auto)
        self.lbl_ref_val_ia_auto.setObjectName(u"lbl_ref_val_ia_auto")
        self.lbl_ref_val_ia_auto.setFont(font)
        self.lbl_ref_val_ia_auto.setAlignment(Qt.AlignmentFlag.AlignCenter)

        self.grid_cal_auto.addWidget(self.lbl_ref_val_ia_auto, 4, 1, 1, 1)

        self.lbl_hdr_ua_auto = QLabel(self.widget_cal_auto)
        self.lbl_hdr_ua_auto.setObjectName(u"lbl_hdr_ua_auto")
        self.lbl_hdr_ua_auto.setFont(font)
        self.lbl_hdr_ua_auto.setAlignment(Qt.AlignmentFlag.AlignCenter)

        self.grid_cal_auto.addWidget(self.lbl_hdr_ua_auto, 1, 0, 1, 1)

        self.lbl_hdr_orig_val_auto = QLabel(self.widget_cal_auto)
        self.lbl_hdr_orig_val_auto.setObjectName(u"lbl_hdr_orig_val_auto")
        self.lbl_hdr_orig_val_auto.setFont(font)
        self.lbl_hdr_orig_val_auto.setAlignment(Qt.AlignmentFlag.AlignCenter)

        self.grid_cal_auto.addWidget(self.lbl_hdr_orig_val_auto, 0, 2, 1, 1)

        self.lbl_cal_ph_ua_auto = QLabel(self.widget_cal_auto)
        self.lbl_cal_ph_ua_auto.setObjectName(u"lbl_cal_ph_ua_auto")
        self.lbl_cal_ph_ua_auto.setFont(font)
        self.lbl_cal_ph_ua_auto.setStyleSheet(u"QLabel {\n"
"    border: 1px solid #90CAF9;\n"
"    padding: 8px;\n"
"    background-color: #E3F2FD;\n"
"    color: #0D47A1;\n"
"}\n"
"")
        self.lbl_cal_ph_ua_auto.setAlignment(Qt.AlignmentFlag.AlignCenter)

        self.grid_cal_auto.addWidget(self.lbl_cal_ph_ua_auto, 1, 9, 1, 1)

        self.lbl_ref_val_ia_min_auto = QLabel(self.widget_cal_auto)
        self.lbl_ref_val_ia_min_auto.setObjectName(u"lbl_ref_val_ia_min_auto")
        self.lbl_ref_val_ia_min_auto.setFont(font)
        self.lbl_ref_val_ia_min_auto.setAlignment(Qt.AlignmentFlag.AlignCenter)

        self.grid_cal_auto.addWidget(self.lbl_ref_val_ia_min_auto, 4, 4, 1, 1)

        self.lbl_orig_ph_ia_auto = QLabel(self.widget_cal_auto)
        self.lbl_orig_ph_ia_auto.setObjectName(u"lbl_orig_ph_ia_auto")
        self.lbl_orig_ph_ia_auto.setFont(font)
        self.lbl_orig_ph_ia_auto.setStyleSheet(u"QLabel {\n"
"    border: 1px solid #BDBDBD;\n"
"    padding: 8px;\n"
"    background-color: #F7F7F7;\n"
"    color: #333333;\n"
"}\n"
"")
        self.lbl_orig_ph_ia_auto.setAlignment(Qt.AlignmentFlag.AlignCenter)

        self.grid_cal_auto.addWidget(self.lbl_orig_ph_ia_auto, 4, 8, 1, 1)

        self.lbl_cal_ph_ib_auto = QLabel(self.widget_cal_auto)
        self.lbl_cal_ph_ib_auto.setObjectName(u"lbl_cal_ph_ib_auto")
        self.lbl_cal_ph_ib_auto.setFont(font)
        self.lbl_cal_ph_ib_auto.setStyleSheet(u"QLabel {\n"
"    border: 1px solid #90CAF9;\n"
"    padding: 8px;\n"
"    background-color: #E3F2FD;\n"
"    color: #0D47A1;\n"
"}\n"
"")
        self.lbl_cal_ph_ib_auto.setAlignment(Qt.AlignmentFlag.AlignCenter)

        self.grid_cal_auto.addWidget(self.lbl_cal_ph_ib_auto, 5, 9, 1, 1)

        self.lbl_ref_val_ib_auto = QLabel(self.widget_cal_auto)
        self.lbl_ref_val_ib_auto.setObjectName(u"lbl_ref_val_ib_auto")
        self.lbl_ref_val_ib_auto.setFont(font)
        self.lbl_ref_val_ib_auto.setAlignment(Qt.AlignmentFlag.AlignCenter)

        self.grid_cal_auto.addWidget(self.lbl_ref_val_ib_auto, 5, 1, 1, 1)

        self.lbl_orig_ph_ua_auto = QLabel(self.widget_cal_auto)
        self.lbl_orig_ph_ua_auto.setObjectName(u"lbl_orig_ph_ua_auto")
        self.lbl_orig_ph_ua_auto.setFont(font)
        self.lbl_orig_ph_ua_auto.setStyleSheet(u"QLabel {\n"
"    border: 1px solid #BDBDBD;\n"
"    padding: 8px;\n"
"    background-color: #F7F7F7;\n"
"    color: #333333;\n"
"}\n"
"")
        self.lbl_orig_ph_ua_auto.setAlignment(Qt.AlignmentFlag.AlignCenter)

        self.grid_cal_auto.addWidget(self.lbl_orig_ph_ua_auto, 1, 8, 1, 1)

        self.lbl_orig_ph_ub_auto = QLabel(self.widget_cal_auto)
        self.lbl_orig_ph_ub_auto.setObjectName(u"lbl_orig_ph_ub_auto")
        self.lbl_orig_ph_ub_auto.setFont(font)
        self.lbl_orig_ph_ub_auto.setStyleSheet(u"QLabel {\n"
"    border: 1px solid #BDBDBD;\n"
"    padding: 8px;\n"
"    background-color: #F7F7F7;\n"
"    color: #333333;\n"
"}\n"
"")
        self.lbl_orig_ph_ub_auto.setAlignment(Qt.AlignmentFlag.AlignCenter)

        self.grid_cal_auto.addWidget(self.lbl_orig_ph_ub_auto, 2, 8, 1, 1)

        self.lbl_hdr_ref_ph_auto = QLabel(self.widget_cal_auto)
        self.lbl_hdr_ref_ph_auto.setObjectName(u"lbl_hdr_ref_ph_auto")
        self.lbl_hdr_ref_ph_auto.setFont(font)
        self.lbl_hdr_ref_ph_auto.setAlignment(Qt.AlignmentFlag.AlignCenter)

        self.grid_cal_auto.addWidget(self.lbl_hdr_ref_ph_auto, 0, 7, 1, 1)

        self.lbl_cal_ph_ia_auto = QLabel(self.widget_cal_auto)
        self.lbl_cal_ph_ia_auto.setObjectName(u"lbl_cal_ph_ia_auto")
        self.lbl_cal_ph_ia_auto.setFont(font)
        self.lbl_cal_ph_ia_auto.setStyleSheet(u"QLabel {\n"
"    border: 1px solid #90CAF9;\n"
"    padding: 8px;\n"
"    background-color: #E3F2FD;\n"
"    color: #0D47A1;\n"
"}\n"
"")
        self.lbl_cal_ph_ia_auto.setAlignment(Qt.AlignmentFlag.AlignCenter)

        self.grid_cal_auto.addWidget(self.lbl_cal_ph_ia_auto, 4, 9, 1, 1)

        self.lbl_hdr_ib_auto = QLabel(self.widget_cal_auto)
        self.lbl_hdr_ib_auto.setObjectName(u"lbl_hdr_ib_auto")
        self.lbl_hdr_ib_auto.setFont(font)
        self.lbl_hdr_ib_auto.setAlignment(Qt.AlignmentFlag.AlignCenter)

        self.grid_cal_auto.addWidget(self.lbl_hdr_ib_auto, 5, 0, 1, 1)

        self.lbl_orig_val_uc_auto = QLabel(self.widget_cal_auto)
        self.lbl_orig_val_uc_auto.setObjectName(u"lbl_orig_val_uc_auto")
        self.lbl_orig_val_uc_auto.setFont(font)
        self.lbl_orig_val_uc_auto.setStyleSheet(u"QLabel {\n"
"    border: 1px solid #BDBDBD;\n"
"    padding: 8px;\n"
"    background-color: #F7F7F7;\n"
"    color: #333333;\n"
"}\n"
"\n"
"")
        self.lbl_orig_val_uc_auto.setAlignment(Qt.AlignmentFlag.AlignCenter)

        self.grid_cal_auto.addWidget(self.lbl_orig_val_uc_auto, 3, 2, 1, 1)

        self.lbl_hdr_ub_auto = QLabel(self.widget_cal_auto)
        self.lbl_hdr_ub_auto.setObjectName(u"lbl_hdr_ub_auto")
        self.lbl_hdr_ub_auto.setFont(font)
        self.lbl_hdr_ub_auto.setAlignment(Qt.AlignmentFlag.AlignCenter)

        self.grid_cal_auto.addWidget(self.lbl_hdr_ub_auto, 2, 0, 1, 1)

        self.lbl_ref_val_ic_auto = QLabel(self.widget_cal_auto)
        self.lbl_ref_val_ic_auto.setObjectName(u"lbl_ref_val_ic_auto")
        self.lbl_ref_val_ic_auto.setFont(font)
        self.lbl_ref_val_ic_auto.setAlignment(Qt.AlignmentFlag.AlignCenter)

        self.grid_cal_auto.addWidget(self.lbl_ref_val_ic_auto, 6, 1, 1, 1)

        self.lbl_cal_val_uc_min_auto = QLabel(self.widget_cal_auto)
        self.lbl_cal_val_uc_min_auto.setObjectName(u"lbl_cal_val_uc_min_auto")
        self.lbl_cal_val_uc_min_auto.setFont(font)
        self.lbl_cal_val_uc_min_auto.setStyleSheet(u"QLabel {\n"
"    border: 1px solid #90CAF9;\n"
"    padding: 8px;\n"
"    background-color: #E3F2FD;\n"
"    color: #0D47A1;\n"
"}\n"
"")
        self.lbl_cal_val_uc_min_auto.setAlignment(Qt.AlignmentFlag.AlignCenter)

        self.grid_cal_auto.addWidget(self.lbl_cal_val_uc_min_auto, 3, 6, 1, 1)

        self.lbl_cal_val_ua_min_auto = QLabel(self.widget_cal_auto)
        self.lbl_cal_val_ua_min_auto.setObjectName(u"lbl_cal_val_ua_min_auto")
        self.lbl_cal_val_ua_min_auto.setFont(font)
        self.lbl_cal_val_ua_min_auto.setStyleSheet(u"QLabel {\n"
"    border: 1px solid #90CAF9;\n"
"    padding: 8px;\n"
"    background-color: #E3F2FD;\n"
"    color: #0D47A1;\n"
"}\n"
"")
        self.lbl_cal_val_ua_min_auto.setAlignment(Qt.AlignmentFlag.AlignCenter)

        self.grid_cal_auto.addWidget(self.lbl_cal_val_ua_min_auto, 1, 6, 1, 1)

        self.lbl_cal_val_ub_min_auto = QLabel(self.widget_cal_auto)
        self.lbl_cal_val_ub_min_auto.setObjectName(u"lbl_cal_val_ub_min_auto")
        self.lbl_cal_val_ub_min_auto.setFont(font)
        self.lbl_cal_val_ub_min_auto.setStyleSheet(u"QLabel {\n"
"    border: 1px solid #90CAF9;\n"
"    padding: 8px;\n"
"    background-color: #E3F2FD;\n"
"    color: #0D47A1;\n"
"}\n"
"")
        self.lbl_cal_val_ub_min_auto.setAlignment(Qt.AlignmentFlag.AlignCenter)

        self.grid_cal_auto.addWidget(self.lbl_cal_val_ub_min_auto, 2, 6, 1, 1)

        self.btn_cal_ua_auto = QPushButton(self.widget_cal_auto)
        self.btn_cal_ua_auto.setObjectName(u"btn_cal_ua_auto")
        self.btn_cal_ua_auto.setFont(font)

        self.grid_cal_auto.addWidget(self.btn_cal_ua_auto, 1, 10, 1, 1)

        self.lbl_cal_val_ub_auto = QLabel(self.widget_cal_auto)
        self.lbl_cal_val_ub_auto.setObjectName(u"lbl_cal_val_ub_auto")
        self.lbl_cal_val_ub_auto.setFont(font)
        self.lbl_cal_val_ub_auto.setStyleSheet(u"QLabel {\n"
"    border: 1px solid #90CAF9;\n"
"    padding: 8px;\n"
"    background-color: #E3F2FD;\n"
"    color: #0D47A1;\n"
"}\n"
"")
        self.lbl_cal_val_ub_auto.setAlignment(Qt.AlignmentFlag.AlignCenter)

        self.grid_cal_auto.addWidget(self.lbl_cal_val_ub_auto, 2, 3, 1, 1)

        self.lbl_cal_val_ua_auto = QLabel(self.widget_cal_auto)
        self.lbl_cal_val_ua_auto.setObjectName(u"lbl_cal_val_ua_auto")
        self.lbl_cal_val_ua_auto.setFont(font)
        self.lbl_cal_val_ua_auto.setStyleSheet(u"QLabel {\n"
"    border: 1px solid #90CAF9;\n"
"    padding: 8px;\n"
"    background-color: #E3F2FD;\n"
"    color: #0D47A1;\n"
"}\n"
"")
        self.lbl_cal_val_ua_auto.setAlignment(Qt.AlignmentFlag.AlignCenter)

        self.grid_cal_auto.addWidget(self.lbl_cal_val_ua_auto, 1, 3, 1, 1)

        self.lbl_cal_val_ia_min_auto = QLabel(self.widget_cal_auto)
        self.lbl_cal_val_ia_min_auto.setObjectName(u"lbl_cal_val_ia_min_auto")
        self.lbl_cal_val_ia_min_auto.setFont(font)
        self.lbl_cal_val_ia_min_auto.setStyleSheet(u"QLabel {\n"
"    border: 1px solid #90CAF9;\n"
"    padding: 8px;\n"
"    background-color: #E3F2FD;\n"
"    color: #0D47A1;\n"
"}\n"
"")
        self.lbl_cal_val_ia_min_auto.setAlignment(Qt.AlignmentFlag.AlignCenter)

        self.grid_cal_auto.addWidget(self.lbl_cal_val_ia_min_auto, 4, 6, 1, 1)

        self.lbl_cal_val_ia_auto = QLabel(self.widget_cal_auto)
        self.lbl_cal_val_ia_auto.setObjectName(u"lbl_cal_val_ia_auto")
        self.lbl_cal_val_ia_auto.setFont(font)
        self.lbl_cal_val_ia_auto.setStyleSheet(u"QLabel {\n"
"    border: 1px solid #90CAF9;\n"
"    padding: 8px;\n"
"    background-color: #E3F2FD;\n"
"    color: #0D47A1;\n"
"}\n"
"")
        self.lbl_cal_val_ia_auto.setAlignment(Qt.AlignmentFlag.AlignCenter)

        self.grid_cal_auto.addWidget(self.lbl_cal_val_ia_auto, 4, 3, 1, 1)

        self.lbl_cal_ph_ic_auto = QLabel(self.widget_cal_auto)
        self.lbl_cal_ph_ic_auto.setObjectName(u"lbl_cal_ph_ic_auto")
        self.lbl_cal_ph_ic_auto.setFont(font)
        self.lbl_cal_ph_ic_auto.setStyleSheet(u"QLabel {\n"
"    border: 1px solid #90CAF9;\n"
"    padding: 8px;\n"
"    background-color: #E3F2FD;\n"
"    color: #0D47A1;\n"
"}\n"
"")
        self.lbl_cal_ph_ic_auto.setAlignment(Qt.AlignmentFlag.AlignCenter)

        self.grid_cal_auto.addWidget(self.lbl_cal_ph_ic_auto, 6, 9, 1, 1)

        self.rb_range_max_auto = QRadioButton(self.widget_cal_auto)
        self.rb_range_max_auto.setObjectName(u"rb_range_max_auto")
        self.rb_range_max_auto.setChecked(True)

        self.grid_cal_auto.addWidget(self.rb_range_max_auto, 7, 8, 1, 1)

        self.lbl_ref_ph_ib_auto = QLabel(self.widget_cal_auto)
        self.lbl_ref_ph_ib_auto.setObjectName(u"lbl_ref_ph_ib_auto")
        self.lbl_ref_ph_ib_auto.setFont(font)
        self.lbl_ref_ph_ib_auto.setAlignment(Qt.AlignmentFlag.AlignCenter)

        self.grid_cal_auto.addWidget(self.lbl_ref_ph_ib_auto, 5, 7, 1, 1)

        self.lbl_orig_val_ib_min_auto = QLabel(self.widget_cal_auto)
        self.lbl_orig_val_ib_min_auto.setObjectName(u"lbl_orig_val_ib_min_auto")
        self.lbl_orig_val_ib_min_auto.setFont(font)
        self.lbl_orig_val_ib_min_auto.setStyleSheet(u"QLabel {\n"
"    border: 1px solid #BDBDBD;\n"
"    padding: 8px;\n"
"    background-color: #F7F7F7;\n"
"    color: #333333;\n"
"}\n"
"")
        self.lbl_orig_val_ib_min_auto.setAlignment(Qt.AlignmentFlag.AlignCenter)

        self.grid_cal_auto.addWidget(self.lbl_orig_val_ib_min_auto, 5, 5, 1, 1)

        self.lbl_ref_ph_uc_auto = QLabel(self.widget_cal_auto)
        self.lbl_ref_ph_uc_auto.setObjectName(u"lbl_ref_ph_uc_auto")
        self.lbl_ref_ph_uc_auto.setFont(font)
        self.lbl_ref_ph_uc_auto.setAlignment(Qt.AlignmentFlag.AlignCenter)

        self.grid_cal_auto.addWidget(self.lbl_ref_ph_uc_auto, 3, 7, 1, 1)

        self.lbl_orig_ph_uc_auto = QLabel(self.widget_cal_auto)
        self.lbl_orig_ph_uc_auto.setObjectName(u"lbl_orig_ph_uc_auto")
        self.lbl_orig_ph_uc_auto.setFont(font)
        self.lbl_orig_ph_uc_auto.setStyleSheet(u"QLabel {\n"
"    border: 1px solid #BDBDBD;\n"
"    padding: 8px;\n"
"    background-color: #F7F7F7;\n"
"    color: #333333;\n"
"}\n"
"")
        self.lbl_orig_ph_uc_auto.setAlignment(Qt.AlignmentFlag.AlignCenter)

        self.grid_cal_auto.addWidget(self.lbl_orig_ph_uc_auto, 3, 8, 1, 1)

        self.lbl_cal_val_uc_auto = QLabel(self.widget_cal_auto)
        self.lbl_cal_val_uc_auto.setObjectName(u"lbl_cal_val_uc_auto")
        self.lbl_cal_val_uc_auto.setFont(font)
        self.lbl_cal_val_uc_auto.setStyleSheet(u"QLabel {\n"
"    border: 1px solid #90CAF9;\n"
"    padding: 8px;\n"
"    background-color: #E3F2FD;\n"
"    color: #0D47A1;\n"
"}\n"
"")
        self.lbl_cal_val_uc_auto.setAlignment(Qt.AlignmentFlag.AlignCenter)

        self.grid_cal_auto.addWidget(self.lbl_cal_val_uc_auto, 3, 3, 1, 1)

        self.btn_cal_uc_auto = QPushButton(self.widget_cal_auto)
        self.btn_cal_uc_auto.setObjectName(u"btn_cal_uc_auto")
        self.btn_cal_uc_auto.setFont(font)

        self.grid_cal_auto.addWidget(self.btn_cal_uc_auto, 3, 10, 1, 1)

        self.lbl_hdr_ic_auto = QLabel(self.widget_cal_auto)
        self.lbl_hdr_ic_auto.setObjectName(u"lbl_hdr_ic_auto")
        self.lbl_hdr_ic_auto.setFont(font)
        self.lbl_hdr_ic_auto.setAlignment(Qt.AlignmentFlag.AlignCenter)

        self.grid_cal_auto.addWidget(self.lbl_hdr_ic_auto, 6, 0, 1, 1)

        self.btn_cal_ub_auto = QPushButton(self.widget_cal_auto)
        self.btn_cal_ub_auto.setObjectName(u"btn_cal_ub_auto")
        self.btn_cal_ub_auto.setFont(font)

        self.grid_cal_auto.addWidget(self.btn_cal_ub_auto, 2, 10, 1, 1)

        self.lbl_hdr_cal_val_min_auto = QLabel(self.widget_cal_auto)
        self.lbl_hdr_cal_val_min_auto.setObjectName(u"lbl_hdr_cal_val_min_auto")
        self.lbl_hdr_cal_val_min_auto.setFont(font)
        self.lbl_hdr_cal_val_min_auto.setAlignment(Qt.AlignmentFlag.AlignCenter)

        self.grid_cal_auto.addWidget(self.lbl_hdr_cal_val_min_auto, 0, 6, 1, 1)

        self.lbl_cal_val_ic_min_auto = QLabel(self.widget_cal_auto)
        self.lbl_cal_val_ic_min_auto.setObjectName(u"lbl_cal_val_ic_min_auto")
        self.lbl_cal_val_ic_min_auto.setFont(font)
        self.lbl_cal_val_ic_min_auto.setStyleSheet(u"QLabel {\n"
"    border: 1px solid #90CAF9;\n"
"    padding: 8px;\n"
"    background-color: #E3F2FD;\n"
"    color: #0D47A1;\n"
"}\n"
"")
        self.lbl_cal_val_ic_min_auto.setAlignment(Qt.AlignmentFlag.AlignCenter)

        self.grid_cal_auto.addWidget(self.lbl_cal_val_ic_min_auto, 6, 6, 1, 1)

        self.lbl_orig_val_ic_auto = QLabel(self.widget_cal_auto)
        self.lbl_orig_val_ic_auto.setObjectName(u"lbl_orig_val_ic_auto")
        self.lbl_orig_val_ic_auto.setFont(font)
        self.lbl_orig_val_ic_auto.setStyleSheet(u"QLabel {\n"
"    border: 1px solid #BDBDBD;\n"
"    padding: 8px;\n"
"    background-color: #F7F7F7;\n"
"    color: #333333;\n"
"}\n"
"")
        self.lbl_orig_val_ic_auto.setAlignment(Qt.AlignmentFlag.AlignCenter)

        self.grid_cal_auto.addWidget(self.lbl_orig_val_ic_auto, 6, 2, 1, 1)

        self.lbl_hdr_ref_val_min_auto = QLabel(self.widget_cal_auto)
        self.lbl_hdr_ref_val_min_auto.setObjectName(u"lbl_hdr_ref_val_min_auto")
        self.lbl_hdr_ref_val_min_auto.setFont(font)
        self.lbl_hdr_ref_val_min_auto.setAlignment(Qt.AlignmentFlag.AlignCenter)

        self.grid_cal_auto.addWidget(self.lbl_hdr_ref_val_min_auto, 0, 4, 1, 1)

        self.lbl_ref_ph_ua_auto = QLabel(self.widget_cal_auto)
        self.lbl_ref_ph_ua_auto.setObjectName(u"lbl_ref_ph_ua_auto")
        self.lbl_ref_ph_ua_auto.setFont(font)
        self.lbl_ref_ph_ua_auto.setAlignment(Qt.AlignmentFlag.AlignCenter)

        self.grid_cal_auto.addWidget(self.lbl_ref_ph_ua_auto, 1, 7, 1, 1)

        self.lbl_ref_ph_ia_auto = QLabel(self.widget_cal_auto)
        self.lbl_ref_ph_ia_auto.setObjectName(u"lbl_ref_ph_ia_auto")
        self.lbl_ref_ph_ia_auto.setFont(font)
        self.lbl_ref_ph_ia_auto.setAlignment(Qt.AlignmentFlag.AlignCenter)

        self.grid_cal_auto.addWidget(self.lbl_ref_ph_ia_auto, 4, 7, 1, 1)

        self.lbl_hdr_orig_ph_auto = QLabel(self.widget_cal_auto)
        self.lbl_hdr_orig_ph_auto.setObjectName(u"lbl_hdr_orig_ph_auto")
        self.lbl_hdr_orig_ph_auto.setFont(font)
        self.lbl_hdr_orig_ph_auto.setAlignment(Qt.AlignmentFlag.AlignCenter)

        self.grid_cal_auto.addWidget(self.lbl_hdr_orig_ph_auto, 0, 8, 1, 1)

        self.lbl_orig_val_ua_auto = QLabel(self.widget_cal_auto)
        self.lbl_orig_val_ua_auto.setObjectName(u"lbl_orig_val_ua_auto")
        self.lbl_orig_val_ua_auto.setFont(font)
        self.lbl_orig_val_ua_auto.setStyleSheet(u"QLabel {\n"
"    border: 1px solid #BDBDBD;\n"
"    padding: 8px;\n"
"    background-color: #F7F7F7;\n"
"    color: #333333;\n"
"}\n"
"")
        self.lbl_orig_val_ua_auto.setAlignment(Qt.AlignmentFlag.AlignCenter)

        self.grid_cal_auto.addWidget(self.lbl_orig_val_ua_auto, 1, 2, 1, 1)

        self.lbl_ref_val_ub_auto = QLabel(self.widget_cal_auto)
        self.lbl_ref_val_ub_auto.setObjectName(u"lbl_ref_val_ub_auto")
        self.lbl_ref_val_ub_auto.setFont(font)
        self.lbl_ref_val_ub_auto.setAlignment(Qt.AlignmentFlag.AlignCenter)

        self.grid_cal_auto.addWidget(self.lbl_ref_val_ub_auto, 2, 1, 1, 1)

        self.lbl_cal_ph_ub_auto = QLabel(self.widget_cal_auto)
        self.lbl_cal_ph_ub_auto.setObjectName(u"lbl_cal_ph_ub_auto")
        self.lbl_cal_ph_ub_auto.setFont(font)
        self.lbl_cal_ph_ub_auto.setStyleSheet(u"QLabel {\n"
"    border: 1px solid #90CAF9;\n"
"    padding: 8px;\n"
"    background-color: #E3F2FD;\n"
"    color: #0D47A1;\n"
"}\n"
"")
        self.lbl_cal_ph_ub_auto.setAlignment(Qt.AlignmentFlag.AlignCenter)

        self.grid_cal_auto.addWidget(self.lbl_cal_ph_ub_auto, 2, 9, 1, 1)

        self.lbl_orig_val_ia_min_auto = QLabel(self.widget_cal_auto)
        self.lbl_orig_val_ia_min_auto.setObjectName(u"lbl_orig_val_ia_min_auto")
        self.lbl_orig_val_ia_min_auto.setFont(font)
        self.lbl_orig_val_ia_min_auto.setStyleSheet(u"QLabel {\n"
"    border: 1px solid #BDBDBD;\n"
"    padding: 8px;\n"
"    background-color: #F7F7F7;\n"
"    color: #333333;\n"
"}\n"
"")
        self.lbl_orig_val_ia_min_auto.setAlignment(Qt.AlignmentFlag.AlignCenter)

        self.grid_cal_auto.addWidget(self.lbl_orig_val_ia_min_auto, 4, 5, 1, 1)

        self.lbl_hdr_orig_val_min_auto = QLabel(self.widget_cal_auto)
        self.lbl_hdr_orig_val_min_auto.setObjectName(u"lbl_hdr_orig_val_min_auto")
        self.lbl_hdr_orig_val_min_auto.setFont(font)
        self.lbl_hdr_orig_val_min_auto.setAlignment(Qt.AlignmentFlag.AlignCenter)

        self.grid_cal_auto.addWidget(self.lbl_hdr_orig_val_min_auto, 0, 5, 1, 1)

        self.lbl_ref_val_uc_min_auto = QLabel(self.widget_cal_auto)
        self.lbl_ref_val_uc_min_auto.setObjectName(u"lbl_ref_val_uc_min_auto")
        self.lbl_ref_val_uc_min_auto.setFont(font)
        self.lbl_ref_val_uc_min_auto.setAlignment(Qt.AlignmentFlag.AlignCenter)

        self.grid_cal_auto.addWidget(self.lbl_ref_val_uc_min_auto, 3, 4, 1, 1)

        self.lbl_orig_val_ib_auto = QLabel(self.widget_cal_auto)
        self.lbl_orig_val_ib_auto.setObjectName(u"lbl_orig_val_ib_auto")
        self.lbl_orig_val_ib_auto.setFont(font)
        self.lbl_orig_val_ib_auto.setStyleSheet(u"QLabel {\n"
"    border: 1px solid #BDBDBD;\n"
"    padding: 8px;\n"
"    background-color: #F7F7F7;\n"
"    color: #333333;\n"
"}\n"
"")
        self.lbl_orig_val_ib_auto.setAlignment(Qt.AlignmentFlag.AlignCenter)

        self.grid_cal_auto.addWidget(self.lbl_orig_val_ib_auto, 5, 2, 1, 1)

        self.lbl_ref_val_ua_min_auto = QLabel(self.widget_cal_auto)
        self.lbl_ref_val_ua_min_auto.setObjectName(u"lbl_ref_val_ua_min_auto")
        self.lbl_ref_val_ua_min_auto.setFont(font)
        self.lbl_ref_val_ua_min_auto.setAlignment(Qt.AlignmentFlag.AlignCenter)

        self.grid_cal_auto.addWidget(self.lbl_ref_val_ua_min_auto, 1, 4, 1, 1)

        self.btn_cal_ib_auto = QPushButton(self.widget_cal_auto)
        self.btn_cal_ib_auto.setObjectName(u"btn_cal_ib_auto")
        self.btn_cal_ib_auto.setFont(font)

        self.grid_cal_auto.addWidget(self.btn_cal_ib_auto, 5, 10, 1, 1)

        self.lbl_orig_val_ub_auto = QLabel(self.widget_cal_auto)
        self.lbl_orig_val_ub_auto.setObjectName(u"lbl_orig_val_ub_auto")
        self.lbl_orig_val_ub_auto.setFont(font)
        self.lbl_orig_val_ub_auto.setStyleSheet(u"QLabel {\n"
"    border: 1px solid #BDBDBD;\n"
"    padding: 8px;\n"
"    background-color: #F7F7F7;\n"
"    color: #333333;\n"
"}\n"
"")
        self.lbl_orig_val_ub_auto.setAlignment(Qt.AlignmentFlag.AlignCenter)

        self.grid_cal_auto.addWidget(self.lbl_orig_val_ub_auto, 2, 2, 1, 1)

        self.btn_cal_ia_auto = QPushButton(self.widget_cal_auto)
        self.btn_cal_ia_auto.setObjectName(u"btn_cal_ia_auto")
        self.btn_cal_ia_auto.setFont(font)

        self.grid_cal_auto.addWidget(self.btn_cal_ia_auto, 4, 10, 1, 1)

        self.lbl_orig_val_ub_min_auto = QLabel(self.widget_cal_auto)
        self.lbl_orig_val_ub_min_auto.setObjectName(u"lbl_orig_val_ub_min_auto")
        self.lbl_orig_val_ub_min_auto.setFont(font)
        self.lbl_orig_val_ub_min_auto.setStyleSheet(u"QLabel {\n"
"    border: 1px solid #BDBDBD;\n"
"    padding: 8px;\n"
"    background-color: #F7F7F7;\n"
"    color: #333333;\n"
"}\n"
"")
        self.lbl_orig_val_ub_min_auto.setAlignment(Qt.AlignmentFlag.AlignCenter)

        self.grid_cal_auto.addWidget(self.lbl_orig_val_ub_min_auto, 2, 5, 1, 1)

        self.lbl_cal_val_ic_auto = QLabel(self.widget_cal_auto)
        self.lbl_cal_val_ic_auto.setObjectName(u"lbl_cal_val_ic_auto")
        self.lbl_cal_val_ic_auto.setFont(font)
        self.lbl_cal_val_ic_auto.setStyleSheet(u"QLabel {\n"
"    border: 1px solid #90CAF9;\n"
"    padding: 8px;\n"
"    background-color: #E3F2FD;\n"
"    color: #0D47A1;\n"
"}\n"
"")
        self.lbl_cal_val_ic_auto.setAlignment(Qt.AlignmentFlag.AlignCenter)

        self.grid_cal_auto.addWidget(self.lbl_cal_val_ic_auto, 6, 3, 1, 1)

        self.lbl_orig_val_ia_auto = QLabel(self.widget_cal_auto)
        self.lbl_orig_val_ia_auto.setObjectName(u"lbl_orig_val_ia_auto")
        self.lbl_orig_val_ia_auto.setFont(font)
        self.lbl_orig_val_ia_auto.setStyleSheet(u"QLabel {\n"
"    border: 1px solid #BDBDBD;\n"
"    padding: 8px;\n"
"    background-color: #F7F7F7;\n"
"    color: #333333;\n"
"}\n"
"")
        self.lbl_orig_val_ia_auto.setAlignment(Qt.AlignmentFlag.AlignCenter)

        self.grid_cal_auto.addWidget(self.lbl_orig_val_ia_auto, 4, 2, 1, 1)

        self.lbl_orig_ph_ib_auto = QLabel(self.widget_cal_auto)
        self.lbl_orig_ph_ib_auto.setObjectName(u"lbl_orig_ph_ib_auto")
        self.lbl_orig_ph_ib_auto.setFont(font)
        self.lbl_orig_ph_ib_auto.setStyleSheet(u"QLabel {\n"
"    border: 1px solid #BDBDBD;\n"
"    padding: 8px;\n"
"    background-color: #F7F7F7;\n"
"    color: #333333;\n"
"}\n"
"")
        self.lbl_orig_ph_ib_auto.setAlignment(Qt.AlignmentFlag.AlignCenter)

        self.grid_cal_auto.addWidget(self.lbl_orig_ph_ib_auto, 5, 8, 1, 1)

        self.lbl_orig_val_ic_min_auto = QLabel(self.widget_cal_auto)
        self.lbl_orig_val_ic_min_auto.setObjectName(u"lbl_orig_val_ic_min_auto")
        self.lbl_orig_val_ic_min_auto.setFont(font)
        self.lbl_orig_val_ic_min_auto.setStyleSheet(u"QLabel {\n"
"    border: 1px solid #BDBDBD;\n"
"    padding: 8px;\n"
"    background-color: #F7F7F7;\n"
"    color: #333333;\n"
"}\n"
"")
        self.lbl_orig_val_ic_min_auto.setAlignment(Qt.AlignmentFlag.AlignCenter)

        self.grid_cal_auto.addWidget(self.lbl_orig_val_ic_min_auto, 6, 5, 1, 1)

        self.lbl_orig_val_ua_min_auto = QLabel(self.widget_cal_auto)
        self.lbl_orig_val_ua_min_auto.setObjectName(u"lbl_orig_val_ua_min_auto")
        self.lbl_orig_val_ua_min_auto.setFont(font)
        self.lbl_orig_val_ua_min_auto.setStyleSheet(u"QLabel {\n"
"    border: 1px solid #BDBDBD;\n"
"    padding: 8px;\n"
"    background-color: #F7F7F7;\n"
"    color: #333333;\n"
"}\n"
"")
        self.lbl_orig_val_ua_min_auto.setAlignment(Qt.AlignmentFlag.AlignCenter)

        self.grid_cal_auto.addWidget(self.lbl_orig_val_ua_min_auto, 1, 5, 1, 1)

        self.lbl_hdr_channel_auto = QLabel(self.widget_cal_auto)
        self.lbl_hdr_channel_auto.setObjectName(u"lbl_hdr_channel_auto")
        self.lbl_hdr_channel_auto.setFont(font)
        self.lbl_hdr_channel_auto.setAlignment(Qt.AlignmentFlag.AlignCenter)

        self.grid_cal_auto.addWidget(self.lbl_hdr_channel_auto, 0, 0, 1, 1)

        self.lbl_hdr_cal_ph_auto = QLabel(self.widget_cal_auto)
        self.lbl_hdr_cal_ph_auto.setObjectName(u"lbl_hdr_cal_ph_auto")
        self.lbl_hdr_cal_ph_auto.setFont(font)
        self.lbl_hdr_cal_ph_auto.setAlignment(Qt.AlignmentFlag.AlignCenter)

        self.grid_cal_auto.addWidget(self.lbl_hdr_cal_ph_auto, 0, 9, 1, 1)

        self.lbl_ref_val_ic_min_auto = QLabel(self.widget_cal_auto)
        self.lbl_ref_val_ic_min_auto.setObjectName(u"lbl_ref_val_ic_min_auto")
        self.lbl_ref_val_ic_min_auto.setFont(font)
        self.lbl_ref_val_ic_min_auto.setAlignment(Qt.AlignmentFlag.AlignCenter)

        self.grid_cal_auto.addWidget(self.lbl_ref_val_ic_min_auto, 6, 4, 1, 1)


        self.verticalLayout_2.addLayout(self.grid_cal_auto)


        self.vboxLayout1.addWidget(self.widget_cal_auto)

        self.tabWidget.addTab(self.tab_cal_auto, "")
        self.tab_cal_manual = QWidget()
        self.tab_cal_manual.setObjectName(u"tab_cal_manual")
        self.vboxLayout2 = QVBoxLayout(self.tab_cal_manual)
        self.vboxLayout2.setObjectName(u"vboxLayout2")
        self.widget_cal_manual = QWidget(self.tab_cal_manual)
        self.widget_cal_manual.setObjectName(u"widget_cal_manual")
        self.verticalLayout = QVBoxLayout(self.widget_cal_manual)
        self.verticalLayout.setObjectName(u"verticalLayout")
        self.grid_cal_manual = QGridLayout()
        self.grid_cal_manual.setSpacing(6)
        self.grid_cal_manual.setObjectName(u"grid_cal_manual")
        self.grid_cal_manual.setSizeConstraint(QLayout.SizeConstraint.SetNoConstraint)
        self.lbl_hdr_ref_val = QLabel(self.widget_cal_manual)
        self.lbl_hdr_ref_val.setObjectName(u"lbl_hdr_ref_val")
        self.lbl_hdr_ref_val.setFont(font)
        self.lbl_hdr_ref_val.setAlignment(Qt.AlignmentFlag.AlignCenter)

        self.grid_cal_manual.addWidget(self.lbl_hdr_ref_val, 1, 1, 1, 1)

        self.lbl_ref_ph_uc = QLabel(self.widget_cal_manual)
        self.lbl_ref_ph_uc.setObjectName(u"lbl_ref_ph_uc")
        self.lbl_ref_ph_uc.setFont(font)
        self.lbl_ref_ph_uc.setAlignment(Qt.AlignmentFlag.AlignCenter)

        self.grid_cal_manual.addWidget(self.lbl_ref_ph_uc, 4, 7, 1, 1)

        self.ds_set_val_ua = QDoubleSpinBox(self.widget_cal_manual)
        self.ds_set_val_ua.setObjectName(u"ds_set_val_ua")
        self.ds_set_val_ua.setFont(font)
        self.ds_set_val_ua.setAlignment(Qt.AlignmentFlag.AlignRight|Qt.AlignmentFlag.AlignTrailing|Qt.AlignmentFlag.AlignVCenter)
        self.ds_set_val_ua.setDecimals(3)
        self.ds_set_val_ua.setMinimum(0.000000000000000)
        self.ds_set_val_ua.setSingleStep(0.001000000000000)
        self.ds_set_val_ua.setValue(57.734999999999999)

        self.grid_cal_manual.addWidget(self.ds_set_val_ua, 2, 2, 1, 1)

        self.ds_set_val_uc = QDoubleSpinBox(self.widget_cal_manual)
        self.ds_set_val_uc.setObjectName(u"ds_set_val_uc")
        self.ds_set_val_uc.setFont(font)
        self.ds_set_val_uc.setAlignment(Qt.AlignmentFlag.AlignRight|Qt.AlignmentFlag.AlignTrailing|Qt.AlignmentFlag.AlignVCenter)
        self.ds_set_val_uc.setDecimals(3)
        self.ds_set_val_uc.setMinimum(0.000000000000000)
        self.ds_set_val_uc.setSingleStep(0.001000000000000)
        self.ds_set_val_uc.setValue(57.734999999999999)

        self.grid_cal_manual.addWidget(self.ds_set_val_uc, 4, 2, 1, 1)

        self.lbl_hdr_ub = QLabel(self.widget_cal_manual)
        self.lbl_hdr_ub.setObjectName(u"lbl_hdr_ub")
        self.lbl_hdr_ub.setFont(font)
        self.lbl_hdr_ub.setAlignment(Qt.AlignmentFlag.AlignCenter)

        self.grid_cal_manual.addWidget(self.lbl_hdr_ub, 3, 0, 1, 1)

        self.lbl_cal_val_uc = QLabel(self.widget_cal_manual)
        self.lbl_cal_val_uc.setObjectName(u"lbl_cal_val_uc")
        self.lbl_cal_val_uc.setFont(font)
        self.lbl_cal_val_uc.setStyleSheet(u"QLabel {\n"
"    border: 1px solid #90CAF9;\n"
"    padding: 8px;\n"
"    background-color: #E3F2FD;\n"
"    color: #0D47A1;\n"
"}\n"
"")
        self.lbl_cal_val_uc.setAlignment(Qt.AlignmentFlag.AlignCenter)

        self.grid_cal_manual.addWidget(self.lbl_cal_val_uc, 4, 3, 1, 1)

        self.ds_set_val_ib_min = QDoubleSpinBox(self.widget_cal_manual)
        self.ds_set_val_ib_min.setObjectName(u"ds_set_val_ib_min")
        self.ds_set_val_ib_min.setFont(font)
        self.ds_set_val_ib_min.setAlignment(Qt.AlignmentFlag.AlignRight|Qt.AlignmentFlag.AlignTrailing|Qt.AlignmentFlag.AlignVCenter)
        self.ds_set_val_ib_min.setDecimals(3)
        self.ds_set_val_ib_min.setMinimum(0.000000000000000)
        self.ds_set_val_ib_min.setMaximum(99.989999999999995)
        self.ds_set_val_ib_min.setSingleStep(0.001000000000000)
        self.ds_set_val_ib_min.setValue(1.000000000000000)

        self.grid_cal_manual.addWidget(self.ds_set_val_ib_min, 6, 5, 1, 1)

        self.lbl_hdr_ref_ph = QLabel(self.widget_cal_manual)
        self.lbl_hdr_ref_ph.setObjectName(u"lbl_hdr_ref_ph")
        self.lbl_hdr_ref_ph.setFont(font)
        self.lbl_hdr_ref_ph.setAlignment(Qt.AlignmentFlag.AlignCenter)

        self.grid_cal_manual.addWidget(self.lbl_hdr_ref_ph, 1, 7, 1, 1)

        self.lbl_ref_val_ib_min = QLabel(self.widget_cal_manual)
        self.lbl_ref_val_ib_min.setObjectName(u"lbl_ref_val_ib_min")
        self.lbl_ref_val_ib_min.setFont(font)
        self.lbl_ref_val_ib_min.setAlignment(Qt.AlignmentFlag.AlignCenter)

        self.grid_cal_manual.addWidget(self.lbl_ref_val_ib_min, 6, 4, 1, 1)

        self.ds_set_val_ia_min = QDoubleSpinBox(self.widget_cal_manual)
        self.ds_set_val_ia_min.setObjectName(u"ds_set_val_ia_min")
        self.ds_set_val_ia_min.setFont(font)
        self.ds_set_val_ia_min.setAlignment(Qt.AlignmentFlag.AlignRight|Qt.AlignmentFlag.AlignTrailing|Qt.AlignmentFlag.AlignVCenter)
        self.ds_set_val_ia_min.setDecimals(3)
        self.ds_set_val_ia_min.setMinimum(0.000000000000000)
        self.ds_set_val_ia_min.setMaximum(99.989999999999995)
        self.ds_set_val_ia_min.setSingleStep(0.001000000000000)
        self.ds_set_val_ia_min.setValue(1.000000000000000)

        self.grid_cal_manual.addWidget(self.ds_set_val_ia_min, 5, 5, 1, 1)

        self.lbl_ref_val_ia_min = QLabel(self.widget_cal_manual)
        self.lbl_ref_val_ia_min.setObjectName(u"lbl_ref_val_ia_min")
        self.lbl_ref_val_ia_min.setFont(font)
        self.lbl_ref_val_ia_min.setAlignment(Qt.AlignmentFlag.AlignCenter)

        self.grid_cal_manual.addWidget(self.lbl_ref_val_ia_min, 5, 4, 1, 1)

        self.lbl_hdr_channel = QLabel(self.widget_cal_manual)
        self.lbl_hdr_channel.setObjectName(u"lbl_hdr_channel")
        self.lbl_hdr_channel.setFont(font)
        self.lbl_hdr_channel.setAlignment(Qt.AlignmentFlag.AlignCenter)

        self.grid_cal_manual.addWidget(self.lbl_hdr_channel, 1, 0, 1, 1)

        self.lbl_cal_val_ib_min = QLabel(self.widget_cal_manual)
        self.lbl_cal_val_ib_min.setObjectName(u"lbl_cal_val_ib_min")
        self.lbl_cal_val_ib_min.setFont(font)
        self.lbl_cal_val_ib_min.setStyleSheet(u"QLabel {\n"
"    border: 1px solid #90CAF9;\n"
"    padding: 8px;\n"
"    background-color: #E3F2FD;\n"
"    color: #0D47A1;\n"
"}\n"
"")
        self.lbl_cal_val_ib_min.setAlignment(Qt.AlignmentFlag.AlignCenter)

        self.grid_cal_manual.addWidget(self.lbl_cal_val_ib_min, 6, 6, 1, 1)

        self.btn_cal_uc = QPushButton(self.widget_cal_manual)
        self.btn_cal_uc.setObjectName(u"btn_cal_uc")
        self.btn_cal_uc.setFont(font)

        self.grid_cal_manual.addWidget(self.btn_cal_uc, 4, 10, 1, 1)

        self.ds_set_val_ia = QDoubleSpinBox(self.widget_cal_manual)
        self.ds_set_val_ia.setObjectName(u"ds_set_val_ia")
        self.ds_set_val_ia.setFont(font)
        self.ds_set_val_ia.setAlignment(Qt.AlignmentFlag.AlignRight|Qt.AlignmentFlag.AlignTrailing|Qt.AlignmentFlag.AlignVCenter)
        self.ds_set_val_ia.setDecimals(3)
        self.ds_set_val_ia.setMinimum(0.000000000000000)
        self.ds_set_val_ia.setMaximum(99.989999999999995)
        self.ds_set_val_ia.setSingleStep(0.001000000000000)
        self.ds_set_val_ia.setValue(5.000000000000000)

        self.grid_cal_manual.addWidget(self.ds_set_val_ia, 5, 2, 1, 1)

        self.lbl_ref_val_ib = QLabel(self.widget_cal_manual)
        self.lbl_ref_val_ib.setObjectName(u"lbl_ref_val_ib")
        self.lbl_ref_val_ib.setFont(font)
        self.lbl_ref_val_ib.setAlignment(Qt.AlignmentFlag.AlignCenter)

        self.grid_cal_manual.addWidget(self.lbl_ref_val_ib, 6, 1, 1, 1)

        self.lbl_ref_val_uc_min = QLabel(self.widget_cal_manual)
        self.lbl_ref_val_uc_min.setObjectName(u"lbl_ref_val_uc_min")
        self.lbl_ref_val_uc_min.setFont(font)
        self.lbl_ref_val_uc_min.setAlignment(Qt.AlignmentFlag.AlignCenter)

        self.grid_cal_manual.addWidget(self.lbl_ref_val_uc_min, 4, 4, 1, 1)

        self.lbl_cal_ph_ib = QLabel(self.widget_cal_manual)
        self.lbl_cal_ph_ib.setObjectName(u"lbl_cal_ph_ib")
        self.lbl_cal_ph_ib.setFont(font)
        self.lbl_cal_ph_ib.setStyleSheet(u"QLabel {\n"
"    border: 1px solid #90CAF9;\n"
"    padding: 8px;\n"
"    background-color: #E3F2FD;\n"
"    color: #0D47A1;\n"
"}\n"
"")
        self.lbl_cal_ph_ib.setAlignment(Qt.AlignmentFlag.AlignCenter)

        self.grid_cal_manual.addWidget(self.lbl_cal_ph_ib, 6, 9, 1, 1)

        self.ds_set_val_ic_min = QDoubleSpinBox(self.widget_cal_manual)
        self.ds_set_val_ic_min.setObjectName(u"ds_set_val_ic_min")
        self.ds_set_val_ic_min.setFont(font)
        self.ds_set_val_ic_min.setAlignment(Qt.AlignmentFlag.AlignRight|Qt.AlignmentFlag.AlignTrailing|Qt.AlignmentFlag.AlignVCenter)
        self.ds_set_val_ic_min.setDecimals(3)
        self.ds_set_val_ic_min.setMinimum(0.000000000000000)
        self.ds_set_val_ic_min.setMaximum(99.989999999999995)
        self.ds_set_val_ic_min.setSingleStep(0.001000000000000)
        self.ds_set_val_ic_min.setValue(1.000000000000000)

        self.grid_cal_manual.addWidget(self.ds_set_val_ic_min, 7, 5, 1, 1)

        self.lbl_hdr_ref_val_min = QLabel(self.widget_cal_manual)
        self.lbl_hdr_ref_val_min.setObjectName(u"lbl_hdr_ref_val_min")
        self.lbl_hdr_ref_val_min.setFont(font)
        self.lbl_hdr_ref_val_min.setAlignment(Qt.AlignmentFlag.AlignCenter)

        self.grid_cal_manual.addWidget(self.lbl_hdr_ref_val_min, 1, 4, 1, 1)

        self.ds_set_ph_ua = QDoubleSpinBox(self.widget_cal_manual)
        self.ds_set_ph_ua.setObjectName(u"ds_set_ph_ua")
        self.ds_set_ph_ua.setFont(font)
        self.ds_set_ph_ua.setAlignment(Qt.AlignmentFlag.AlignRight|Qt.AlignmentFlag.AlignTrailing|Qt.AlignmentFlag.AlignVCenter)
        self.ds_set_ph_ua.setDecimals(3)
        self.ds_set_ph_ua.setMinimum(-180.000000000000000)
        self.ds_set_ph_ua.setMaximum(180.000000000000000)
        self.ds_set_ph_ua.setSingleStep(0.001000000000000)

        self.grid_cal_manual.addWidget(self.ds_set_ph_ua, 2, 8, 1, 1)

        self.lbl_cal_val_ub = QLabel(self.widget_cal_manual)
        self.lbl_cal_val_ub.setObjectName(u"lbl_cal_val_ub")
        self.lbl_cal_val_ub.setFont(font)
        self.lbl_cal_val_ub.setStyleSheet(u"QLabel {\n"
"    border: 1px solid #90CAF9;\n"
"    padding: 8px;\n"
"    background-color: #E3F2FD;\n"
"    color: #0D47A1;\n"
"}\n"
"")
        self.lbl_cal_val_ub.setAlignment(Qt.AlignmentFlag.AlignCenter)

        self.grid_cal_manual.addWidget(self.lbl_cal_val_ub, 3, 3, 1, 1)

        self.lbl_ref_ph_ic = QLabel(self.widget_cal_manual)
        self.lbl_ref_ph_ic.setObjectName(u"lbl_ref_ph_ic")
        self.lbl_ref_ph_ic.setFont(font)
        self.lbl_ref_ph_ic.setAlignment(Qt.AlignmentFlag.AlignCenter)

        self.grid_cal_manual.addWidget(self.lbl_ref_ph_ic, 7, 7, 1, 1)

        self.btn_cal_ub = QPushButton(self.widget_cal_manual)
        self.btn_cal_ub.setObjectName(u"btn_cal_ub")
        self.btn_cal_ub.setFont(font)

        self.grid_cal_manual.addWidget(self.btn_cal_ub, 3, 10, 1, 1)

        self.lbl_ref_val_ua = QLabel(self.widget_cal_manual)
        self.lbl_ref_val_ua.setObjectName(u"lbl_ref_val_ua")
        self.lbl_ref_val_ua.setFont(font)
        self.lbl_ref_val_ua.setAlignment(Qt.AlignmentFlag.AlignCenter)

        self.grid_cal_manual.addWidget(self.lbl_ref_val_ua, 2, 1, 1, 1)

        self.lbl_ref_val_ua_min = QLabel(self.widget_cal_manual)
        self.lbl_ref_val_ua_min.setObjectName(u"lbl_ref_val_ua_min")
        self.lbl_ref_val_ua_min.setFont(font)
        self.lbl_ref_val_ua_min.setAlignment(Qt.AlignmentFlag.AlignCenter)

        self.grid_cal_manual.addWidget(self.lbl_ref_val_ua_min, 2, 4, 1, 1)

        self.lbl_hdr_cal_ph = QLabel(self.widget_cal_manual)
        self.lbl_hdr_cal_ph.setObjectName(u"lbl_hdr_cal_ph")
        self.lbl_hdr_cal_ph.setFont(font)
        self.lbl_hdr_cal_ph.setAlignment(Qt.AlignmentFlag.AlignCenter)

        self.grid_cal_manual.addWidget(self.lbl_hdr_cal_ph, 1, 9, 1, 1)

        self.lbl_hdr_uc = QLabel(self.widget_cal_manual)
        self.lbl_hdr_uc.setObjectName(u"lbl_hdr_uc")
        self.lbl_hdr_uc.setFont(font)
        self.lbl_hdr_uc.setAlignment(Qt.AlignmentFlag.AlignCenter)

        self.grid_cal_manual.addWidget(self.lbl_hdr_uc, 4, 0, 1, 1)

        self.lbl_cal_ph_ia = QLabel(self.widget_cal_manual)
        self.lbl_cal_ph_ia.setObjectName(u"lbl_cal_ph_ia")
        self.lbl_cal_ph_ia.setFont(font)
        self.lbl_cal_ph_ia.setStyleSheet(u"QLabel {\n"
"    border: 1px solid #90CAF9;\n"
"    padding: 8px;\n"
"    background-color: #E3F2FD;\n"
"    color: #0D47A1;\n"
"}\n"
"")
        self.lbl_cal_ph_ia.setAlignment(Qt.AlignmentFlag.AlignCenter)

        self.grid_cal_manual.addWidget(self.lbl_cal_ph_ia, 5, 9, 1, 1)

        self.ds_set_ph_ib = QDoubleSpinBox(self.widget_cal_manual)
        self.ds_set_ph_ib.setObjectName(u"ds_set_ph_ib")
        self.ds_set_ph_ib.setFont(font)
        self.ds_set_ph_ib.setAlignment(Qt.AlignmentFlag.AlignRight|Qt.AlignmentFlag.AlignTrailing|Qt.AlignmentFlag.AlignVCenter)
        self.ds_set_ph_ib.setDecimals(3)
        self.ds_set_ph_ib.setMinimum(-180.000000000000000)
        self.ds_set_ph_ib.setMaximum(180.000000000000000)
        self.ds_set_ph_ib.setSingleStep(0.001000000000000)
        self.ds_set_ph_ib.setValue(-120.000000000000000)

        self.grid_cal_manual.addWidget(self.ds_set_ph_ib, 6, 8, 1, 1)

        self.btn_cal_ua = QPushButton(self.widget_cal_manual)
        self.btn_cal_ua.setObjectName(u"btn_cal_ua")
        self.btn_cal_ua.setFont(font)

        self.grid_cal_manual.addWidget(self.btn_cal_ua, 2, 10, 1, 1)

        self.ds_set_val_ub = QDoubleSpinBox(self.widget_cal_manual)
        self.ds_set_val_ub.setObjectName(u"ds_set_val_ub")
        self.ds_set_val_ub.setFont(font)
        self.ds_set_val_ub.setAlignment(Qt.AlignmentFlag.AlignRight|Qt.AlignmentFlag.AlignTrailing|Qt.AlignmentFlag.AlignVCenter)
        self.ds_set_val_ub.setDecimals(3)
        self.ds_set_val_ub.setMinimum(0.000000000000000)
        self.ds_set_val_ub.setSingleStep(0.001000000000000)
        self.ds_set_val_ub.setValue(57.734999999999999)

        self.grid_cal_manual.addWidget(self.ds_set_val_ub, 3, 2, 1, 1)

        self.lbl_cal_val_ua_min = QLabel(self.widget_cal_manual)
        self.lbl_cal_val_ua_min.setObjectName(u"lbl_cal_val_ua_min")
        self.lbl_cal_val_ua_min.setFont(font)
        self.lbl_cal_val_ua_min.setStyleSheet(u"QLabel {\n"
"    border: 1px solid #90CAF9;\n"
"    padding: 8px;\n"
"    background-color: #E3F2FD;\n"
"    color: #0D47A1;\n"
"}\n"
"")
        self.lbl_cal_val_ua_min.setAlignment(Qt.AlignmentFlag.AlignCenter)

        self.grid_cal_manual.addWidget(self.lbl_cal_val_ua_min, 2, 3, 1, 1)

        self.lbl_hdr_ic = QLabel(self.widget_cal_manual)
        self.lbl_hdr_ic.setObjectName(u"lbl_hdr_ic")
        self.lbl_hdr_ic.setFont(font)
        self.lbl_hdr_ic.setAlignment(Qt.AlignmentFlag.AlignCenter)

        self.grid_cal_manual.addWidget(self.lbl_hdr_ic, 7, 0, 1, 1)

        self.lbl_ref_val_ic = QLabel(self.widget_cal_manual)
        self.lbl_ref_val_ic.setObjectName(u"lbl_ref_val_ic")
        self.lbl_ref_val_ic.setFont(font)
        self.lbl_ref_val_ic.setAlignment(Qt.AlignmentFlag.AlignCenter)

        self.grid_cal_manual.addWidget(self.lbl_ref_val_ic, 7, 1, 1, 1)

        self.lbl_hdr_orig_ph = QLabel(self.widget_cal_manual)
        self.lbl_hdr_orig_ph.setObjectName(u"lbl_hdr_orig_ph")
        self.lbl_hdr_orig_ph.setFont(font)
        self.lbl_hdr_orig_ph.setAlignment(Qt.AlignmentFlag.AlignCenter)

        self.grid_cal_manual.addWidget(self.lbl_hdr_orig_ph, 1, 8, 1, 1)

        self.lbl_cal_val_ib = QLabel(self.widget_cal_manual)
        self.lbl_cal_val_ib.setObjectName(u"lbl_cal_val_ib")
        self.lbl_cal_val_ib.setFont(font)
        self.lbl_cal_val_ib.setStyleSheet(u"QLabel {\n"
"    border: 1px solid #90CAF9;\n"
"    padding: 8px;\n"
"    background-color: #E3F2FD;\n"
"    color: #0D47A1;\n"
"}\n"
"")
        self.lbl_cal_val_ib.setAlignment(Qt.AlignmentFlag.AlignCenter)

        self.grid_cal_manual.addWidget(self.lbl_cal_val_ib, 6, 3, 1, 1)

        self.ds_set_val_ic = QDoubleSpinBox(self.widget_cal_manual)
        self.ds_set_val_ic.setObjectName(u"ds_set_val_ic")
        self.ds_set_val_ic.setFont(font)
        self.ds_set_val_ic.setAlignment(Qt.AlignmentFlag.AlignRight|Qt.AlignmentFlag.AlignTrailing|Qt.AlignmentFlag.AlignVCenter)
        self.ds_set_val_ic.setDecimals(3)
        self.ds_set_val_ic.setMinimum(0.000000000000000)
        self.ds_set_val_ic.setMaximum(99.989999999999995)
        self.ds_set_val_ic.setSingleStep(0.001000000000000)
        self.ds_set_val_ic.setValue(5.000000000000000)

        self.grid_cal_manual.addWidget(self.ds_set_val_ic, 7, 2, 1, 1)

        self.lbl_cal_val_ub_min = QLabel(self.widget_cal_manual)
        self.lbl_cal_val_ub_min.setObjectName(u"lbl_cal_val_ub_min")
        self.lbl_cal_val_ub_min.setFont(font)
        self.lbl_cal_val_ub_min.setStyleSheet(u"QLabel {\n"
"    border: 1px solid #90CAF9;\n"
"    padding: 8px;\n"
"    background-color: #E3F2FD;\n"
"    color: #0D47A1;\n"
"}\n"
"")
        self.lbl_cal_val_ub_min.setAlignment(Qt.AlignmentFlag.AlignCenter)

        self.grid_cal_manual.addWidget(self.lbl_cal_val_ub_min, 3, 6, 1, 1)

        self.btn_cal_ia = QPushButton(self.widget_cal_manual)
        self.btn_cal_ia.setObjectName(u"btn_cal_ia")
        self.btn_cal_ia.setFont(font)

        self.grid_cal_manual.addWidget(self.btn_cal_ia, 5, 10, 1, 1)

        self.lbl_hdr_cal_val = QLabel(self.widget_cal_manual)
        self.lbl_hdr_cal_val.setObjectName(u"lbl_hdr_cal_val")
        self.lbl_hdr_cal_val.setFont(font)
        self.lbl_hdr_cal_val.setAlignment(Qt.AlignmentFlag.AlignCenter)

        self.grid_cal_manual.addWidget(self.lbl_hdr_cal_val, 1, 3, 1, 1)

        self.lbl_cal_val_ic_min = QLabel(self.widget_cal_manual)
        self.lbl_cal_val_ic_min.setObjectName(u"lbl_cal_val_ic_min")
        self.lbl_cal_val_ic_min.setFont(font)
        self.lbl_cal_val_ic_min.setStyleSheet(u"QLabel {\n"
"    border: 1px solid #90CAF9;\n"
"    padding: 8px;\n"
"    background-color: #E3F2FD;\n"
"    color: #0D47A1;\n"
"}\n"
"")
        self.lbl_cal_val_ic_min.setAlignment(Qt.AlignmentFlag.AlignCenter)

        self.grid_cal_manual.addWidget(self.lbl_cal_val_ic_min, 7, 6, 1, 1)

        self.lbl_hdr_ib = QLabel(self.widget_cal_manual)
        self.lbl_hdr_ib.setObjectName(u"lbl_hdr_ib")
        self.lbl_hdr_ib.setFont(font)
        self.lbl_hdr_ib.setAlignment(Qt.AlignmentFlag.AlignCenter)

        self.grid_cal_manual.addWidget(self.lbl_hdr_ib, 6, 0, 1, 1)

        self.lbl_cal_val_ic = QLabel(self.widget_cal_manual)
        self.lbl_cal_val_ic.setObjectName(u"lbl_cal_val_ic")
        self.lbl_cal_val_ic.setFont(font)
        self.lbl_cal_val_ic.setStyleSheet(u"QLabel {\n"
"    border: 1px solid #90CAF9;\n"
"    padding: 8px;\n"
"    background-color: #E3F2FD;\n"
"    color: #0D47A1;\n"
"}\n"
"")
        self.lbl_cal_val_ic.setAlignment(Qt.AlignmentFlag.AlignCenter)

        self.grid_cal_manual.addWidget(self.lbl_cal_val_ic, 7, 3, 1, 1)

        self.lbl_cal_ph_ua = QLabel(self.widget_cal_manual)
        self.lbl_cal_ph_ua.setObjectName(u"lbl_cal_ph_ua")
        self.lbl_cal_ph_ua.setFont(font)
        self.lbl_cal_ph_ua.setStyleSheet(u"QLabel {\n"
"    border: 1px solid #90CAF9;\n"
"    padding: 8px;\n"
"    background-color: #E3F2FD;\n"
"    color: #0D47A1;\n"
"}\n"
"")
        self.lbl_cal_ph_ua.setAlignment(Qt.AlignmentFlag.AlignCenter)

        self.grid_cal_manual.addWidget(self.lbl_cal_ph_ua, 2, 9, 1, 1)

        self.lbl_ref_val_ia = QLabel(self.widget_cal_manual)
        self.lbl_ref_val_ia.setObjectName(u"lbl_ref_val_ia")
        self.lbl_ref_val_ia.setFont(font)
        self.lbl_ref_val_ia.setAlignment(Qt.AlignmentFlag.AlignCenter)

        self.grid_cal_manual.addWidget(self.lbl_ref_val_ia, 5, 1, 1, 1)

        self.lbl_ref_ph_ub = QLabel(self.widget_cal_manual)
        self.lbl_ref_ph_ub.setObjectName(u"lbl_ref_ph_ub")
        self.lbl_ref_ph_ub.setFont(font)
        self.lbl_ref_ph_ub.setAlignment(Qt.AlignmentFlag.AlignCenter)

        self.grid_cal_manual.addWidget(self.lbl_ref_ph_ub, 3, 7, 1, 1)

        self.rb_range_min = QRadioButton(self.widget_cal_manual)
        self.rb_range_min.setObjectName(u"rb_range_min")
        self.rb_range_min.setChecked(False)

        self.grid_cal_manual.addWidget(self.rb_range_min, 8, 9, 1, 1)

        self.lbl_cal_ph_ub = QLabel(self.widget_cal_manual)
        self.lbl_cal_ph_ub.setObjectName(u"lbl_cal_ph_ub")
        self.lbl_cal_ph_ub.setFont(font)
        self.lbl_cal_ph_ub.setStyleSheet(u"QLabel {\n"
"    border: 1px solid #90CAF9;\n"
"    padding: 8px;\n"
"    background-color: #E3F2FD;\n"
"    color: #0D47A1;\n"
"}\n"
"")
        self.lbl_cal_ph_ub.setAlignment(Qt.AlignmentFlag.AlignCenter)

        self.grid_cal_manual.addWidget(self.lbl_cal_ph_ub, 3, 9, 1, 1)

        self.lbl_cal_ph_ic = QLabel(self.widget_cal_manual)
        self.lbl_cal_ph_ic.setObjectName(u"lbl_cal_ph_ic")
        self.lbl_cal_ph_ic.setFont(font)
        self.lbl_cal_ph_ic.setStyleSheet(u"QLabel {\n"
"    border: 1px solid #90CAF9;\n"
"    padding: 8px;\n"
"    background-color: #E3F2FD;\n"
"    color: #0D47A1;\n"
"}\n"
"")
        self.lbl_cal_ph_ic.setAlignment(Qt.AlignmentFlag.AlignCenter)

        self.grid_cal_manual.addWidget(self.lbl_cal_ph_ic, 7, 9, 1, 1)

        self.lbl_hdr_ia = QLabel(self.widget_cal_manual)
        self.lbl_hdr_ia.setObjectName(u"lbl_hdr_ia")
        self.lbl_hdr_ia.setFont(font)
        self.lbl_hdr_ia.setAlignment(Qt.AlignmentFlag.AlignCenter)

        self.grid_cal_manual.addWidget(self.lbl_hdr_ia, 5, 0, 1, 1)

        self.lbl_hdr_cal_val_min = QLabel(self.widget_cal_manual)
        self.lbl_hdr_cal_val_min.setObjectName(u"lbl_hdr_cal_val_min")
        self.lbl_hdr_cal_val_min.setFont(font)
        self.lbl_hdr_cal_val_min.setAlignment(Qt.AlignmentFlag.AlignCenter)

        self.grid_cal_manual.addWidget(self.lbl_hdr_cal_val_min, 1, 6, 1, 1)

        self.ds_set_val_ib = QDoubleSpinBox(self.widget_cal_manual)
        self.ds_set_val_ib.setObjectName(u"ds_set_val_ib")
        self.ds_set_val_ib.setFont(font)
        self.ds_set_val_ib.setAlignment(Qt.AlignmentFlag.AlignRight|Qt.AlignmentFlag.AlignTrailing|Qt.AlignmentFlag.AlignVCenter)
        self.ds_set_val_ib.setDecimals(3)
        self.ds_set_val_ib.setMinimum(0.000000000000000)
        self.ds_set_val_ib.setMaximum(99.989999999999995)
        self.ds_set_val_ib.setSingleStep(0.001000000000000)
        self.ds_set_val_ib.setValue(5.000000000000000)

        self.grid_cal_manual.addWidget(self.ds_set_val_ib, 6, 2, 1, 1)

        self.ds_set_ph_ia = QDoubleSpinBox(self.widget_cal_manual)
        self.ds_set_ph_ia.setObjectName(u"ds_set_ph_ia")
        self.ds_set_ph_ia.setFont(font)
        self.ds_set_ph_ia.setAlignment(Qt.AlignmentFlag.AlignRight|Qt.AlignmentFlag.AlignTrailing|Qt.AlignmentFlag.AlignVCenter)
        self.ds_set_ph_ia.setDecimals(3)
        self.ds_set_ph_ia.setMinimum(-180.000000000000000)
        self.ds_set_ph_ia.setMaximum(180.000000000000000)
        self.ds_set_ph_ia.setSingleStep(0.001000000000000)

        self.grid_cal_manual.addWidget(self.ds_set_ph_ia, 5, 8, 1, 1)

        self.lbl_ref_val_ub_min = QLabel(self.widget_cal_manual)
        self.lbl_ref_val_ub_min.setObjectName(u"lbl_ref_val_ub_min")
        self.lbl_ref_val_ub_min.setFont(font)
        self.lbl_ref_val_ub_min.setAlignment(Qt.AlignmentFlag.AlignCenter)

        self.grid_cal_manual.addWidget(self.lbl_ref_val_ub_min, 3, 4, 1, 1)

        self.ds_set_ph_ub = QDoubleSpinBox(self.widget_cal_manual)
        self.ds_set_ph_ub.setObjectName(u"ds_set_ph_ub")
        self.ds_set_ph_ub.setFont(font)
        self.ds_set_ph_ub.setAlignment(Qt.AlignmentFlag.AlignRight|Qt.AlignmentFlag.AlignTrailing|Qt.AlignmentFlag.AlignVCenter)
        self.ds_set_ph_ub.setDecimals(3)
        self.ds_set_ph_ub.setMinimum(-180.000000000000000)
        self.ds_set_ph_ub.setMaximum(180.000000000000000)
        self.ds_set_ph_ub.setSingleStep(0.001000000000000)
        self.ds_set_ph_ub.setValue(-120.000000000000000)

        self.grid_cal_manual.addWidget(self.ds_set_ph_ub, 3, 8, 1, 1)

        self.lbl_hdr_ua = QLabel(self.widget_cal_manual)
        self.lbl_hdr_ua.setObjectName(u"lbl_hdr_ua")
        self.lbl_hdr_ua.setFont(font)
        self.lbl_hdr_ua.setAlignment(Qt.AlignmentFlag.AlignCenter)

        self.grid_cal_manual.addWidget(self.lbl_hdr_ua, 2, 0, 1, 1)

        self.ds_set_val_uc_min = QDoubleSpinBox(self.widget_cal_manual)
        self.ds_set_val_uc_min.setObjectName(u"ds_set_val_uc_min")
        self.ds_set_val_uc_min.setFont(font)
        self.ds_set_val_uc_min.setAlignment(Qt.AlignmentFlag.AlignRight|Qt.AlignmentFlag.AlignTrailing|Qt.AlignmentFlag.AlignVCenter)
        self.ds_set_val_uc_min.setDecimals(3)
        self.ds_set_val_uc_min.setMinimum(0.000000000000000)
        self.ds_set_val_uc_min.setSingleStep(0.001000000000000)
        self.ds_set_val_uc_min.setValue(11.547000000000001)

        self.grid_cal_manual.addWidget(self.ds_set_val_uc_min, 4, 5, 1, 1)

        self.lbl_ref_ph_ua = QLabel(self.widget_cal_manual)
        self.lbl_ref_ph_ua.setObjectName(u"lbl_ref_ph_ua")
        self.lbl_ref_ph_ua.setFont(font)
        self.lbl_ref_ph_ua.setAlignment(Qt.AlignmentFlag.AlignCenter)

        self.grid_cal_manual.addWidget(self.lbl_ref_ph_ua, 2, 7, 1, 1)

        self.ds_set_val_ua_min = QDoubleSpinBox(self.widget_cal_manual)
        self.ds_set_val_ua_min.setObjectName(u"ds_set_val_ua_min")
        self.ds_set_val_ua_min.setFont(font)
        self.ds_set_val_ua_min.setAlignment(Qt.AlignmentFlag.AlignRight|Qt.AlignmentFlag.AlignTrailing|Qt.AlignmentFlag.AlignVCenter)
        self.ds_set_val_ua_min.setDecimals(3)
        self.ds_set_val_ua_min.setMinimum(0.000000000000000)
        self.ds_set_val_ua_min.setSingleStep(0.001000000000000)
        self.ds_set_val_ua_min.setValue(11.547000000000001)

        self.grid_cal_manual.addWidget(self.ds_set_val_ua_min, 2, 5, 1, 1)

        self.lbl_cal_val_ia = QLabel(self.widget_cal_manual)
        self.lbl_cal_val_ia.setObjectName(u"lbl_cal_val_ia")
        self.lbl_cal_val_ia.setFont(font)
        self.lbl_cal_val_ia.setStyleSheet(u"QLabel {\n"
"    border: 1px solid #90CAF9;\n"
"    padding: 8px;\n"
"    background-color: #E3F2FD;\n"
"    color: #0D47A1;\n"
"}\n"
"")
        self.lbl_cal_val_ia.setAlignment(Qt.AlignmentFlag.AlignCenter)

        self.grid_cal_manual.addWidget(self.lbl_cal_val_ia, 5, 3, 1, 1)

        self.lbl_ref_ph_ib = QLabel(self.widget_cal_manual)
        self.lbl_ref_ph_ib.setObjectName(u"lbl_ref_ph_ib")
        self.lbl_ref_ph_ib.setFont(font)
        self.lbl_ref_ph_ib.setAlignment(Qt.AlignmentFlag.AlignCenter)

        self.grid_cal_manual.addWidget(self.lbl_ref_ph_ib, 6, 7, 1, 1)

        self.lbl_hdr_orig_val = QLabel(self.widget_cal_manual)
        self.lbl_hdr_orig_val.setObjectName(u"lbl_hdr_orig_val")
        self.lbl_hdr_orig_val.setFont(font)
        self.lbl_hdr_orig_val.setAlignment(Qt.AlignmentFlag.AlignCenter)

        self.grid_cal_manual.addWidget(self.lbl_hdr_orig_val, 1, 2, 1, 1)

        self.lbl_ref_val_ub = QLabel(self.widget_cal_manual)
        self.lbl_ref_val_ub.setObjectName(u"lbl_ref_val_ub")
        self.lbl_ref_val_ub.setFont(font)
        self.lbl_ref_val_ub.setAlignment(Qt.AlignmentFlag.AlignCenter)

        self.grid_cal_manual.addWidget(self.lbl_ref_val_ub, 3, 1, 1, 1)

        self.ds_set_val_ub_min = QDoubleSpinBox(self.widget_cal_manual)
        self.ds_set_val_ub_min.setObjectName(u"ds_set_val_ub_min")
        self.ds_set_val_ub_min.setFont(font)
        self.ds_set_val_ub_min.setAlignment(Qt.AlignmentFlag.AlignRight|Qt.AlignmentFlag.AlignTrailing|Qt.AlignmentFlag.AlignVCenter)
        self.ds_set_val_ub_min.setDecimals(3)
        self.ds_set_val_ub_min.setMinimum(0.000000000000000)
        self.ds_set_val_ub_min.setSingleStep(0.001000000000000)
        self.ds_set_val_ub_min.setValue(11.547000000000001)

        self.grid_cal_manual.addWidget(self.ds_set_val_ub_min, 3, 5, 1, 1)

        self.btn_cal_ib = QPushButton(self.widget_cal_manual)
        self.btn_cal_ib.setObjectName(u"btn_cal_ib")
        self.btn_cal_ib.setFont(font)

        self.grid_cal_manual.addWidget(self.btn_cal_ib, 6, 10, 1, 1)

        self.btn_cal_all = QPushButton(self.widget_cal_manual)
        self.btn_cal_all.setObjectName(u"btn_cal_all")
        self.btn_cal_all.setFont(font)

        self.grid_cal_manual.addWidget(self.btn_cal_all, 8, 10, 1, 1)

        self.lbl_ref_val_uc = QLabel(self.widget_cal_manual)
        self.lbl_ref_val_uc.setObjectName(u"lbl_ref_val_uc")
        self.lbl_ref_val_uc.setFont(font)
        self.lbl_ref_val_uc.setAlignment(Qt.AlignmentFlag.AlignCenter)

        self.grid_cal_manual.addWidget(self.lbl_ref_val_uc, 4, 1, 1, 1)

        self.btn_cal_ic = QPushButton(self.widget_cal_manual)
        self.btn_cal_ic.setObjectName(u"btn_cal_ic")
        self.btn_cal_ic.setFont(font)

        self.grid_cal_manual.addWidget(self.btn_cal_ic, 7, 10, 1, 1)

        self.lbl_hdr_orig_val_min = QLabel(self.widget_cal_manual)
        self.lbl_hdr_orig_val_min.setObjectName(u"lbl_hdr_orig_val_min")
        self.lbl_hdr_orig_val_min.setFont(font)
        self.lbl_hdr_orig_val_min.setAlignment(Qt.AlignmentFlag.AlignCenter)

        self.grid_cal_manual.addWidget(self.lbl_hdr_orig_val_min, 1, 5, 1, 1)

        self.lbl_cal_val_uc_min = QLabel(self.widget_cal_manual)
        self.lbl_cal_val_uc_min.setObjectName(u"lbl_cal_val_uc_min")
        self.lbl_cal_val_uc_min.setFont(font)
        self.lbl_cal_val_uc_min.setStyleSheet(u"QLabel {\n"
"    border: 1px solid #90CAF9;\n"
"    padding: 8px;\n"
"    background-color: #E3F2FD;\n"
"    color: #0D47A1;\n"
"}\n"
"")
        self.lbl_cal_val_uc_min.setAlignment(Qt.AlignmentFlag.AlignCenter)

        self.grid_cal_manual.addWidget(self.lbl_cal_val_uc_min, 4, 6, 1, 1)

        self.lbl_hdr_cal_single = QLabel(self.widget_cal_manual)
        self.lbl_hdr_cal_single.setObjectName(u"lbl_hdr_cal_single")
        self.lbl_hdr_cal_single.setFont(font)
        self.lbl_hdr_cal_single.setAlignment(Qt.AlignmentFlag.AlignCenter)

        self.grid_cal_manual.addWidget(self.lbl_hdr_cal_single, 1, 10, 1, 1)

        self.lbl_cal_val_ia_min = QLabel(self.widget_cal_manual)
        self.lbl_cal_val_ia_min.setObjectName(u"lbl_cal_val_ia_min")
        self.lbl_cal_val_ia_min.setFont(font)
        self.lbl_cal_val_ia_min.setStyleSheet(u"QLabel {\n"
"    border: 1px solid #90CAF9;\n"
"    padding: 8px;\n"
"    background-color: #E3F2FD;\n"
"    color: #0D47A1;\n"
"}\n"
"")
        self.lbl_cal_val_ia_min.setAlignment(Qt.AlignmentFlag.AlignCenter)

        self.grid_cal_manual.addWidget(self.lbl_cal_val_ia_min, 5, 6, 1, 1)

        self.lbl_ref_ph_ia = QLabel(self.widget_cal_manual)
        self.lbl_ref_ph_ia.setObjectName(u"lbl_ref_ph_ia")
        self.lbl_ref_ph_ia.setFont(font)
        self.lbl_ref_ph_ia.setAlignment(Qt.AlignmentFlag.AlignCenter)

        self.grid_cal_manual.addWidget(self.lbl_ref_ph_ia, 5, 7, 1, 1)

        self.lbl_ref_val_ic_min = QLabel(self.widget_cal_manual)
        self.lbl_ref_val_ic_min.setObjectName(u"lbl_ref_val_ic_min")
        self.lbl_ref_val_ic_min.setFont(font)
        self.lbl_ref_val_ic_min.setAlignment(Qt.AlignmentFlag.AlignCenter)

        self.grid_cal_manual.addWidget(self.lbl_ref_val_ic_min, 7, 4, 1, 1)

        self.lbl_cal_ph_uc = QLabel(self.widget_cal_manual)
        self.lbl_cal_ph_uc.setObjectName(u"lbl_cal_ph_uc")
        self.lbl_cal_ph_uc.setFont(font)
        self.lbl_cal_ph_uc.setStyleSheet(u"QLabel {\n"
"    border: 1px solid #90CAF9;\n"
"    padding: 8px;\n"
"    background-color: #E3F2FD;\n"
"    color: #0D47A1;\n"
"}\n"
"")
        self.lbl_cal_ph_uc.setAlignment(Qt.AlignmentFlag.AlignCenter)

        self.grid_cal_manual.addWidget(self.lbl_cal_ph_uc, 4, 9, 1, 1)

        self.ds_set_ph_uc = QDoubleSpinBox(self.widget_cal_manual)
        self.ds_set_ph_uc.setObjectName(u"ds_set_ph_uc")
        self.ds_set_ph_uc.setFont(font)
        self.ds_set_ph_uc.setAlignment(Qt.AlignmentFlag.AlignRight|Qt.AlignmentFlag.AlignTrailing|Qt.AlignmentFlag.AlignVCenter)
        self.ds_set_ph_uc.setDecimals(3)
        self.ds_set_ph_uc.setMinimum(-180.000000000000000)
        self.ds_set_ph_uc.setMaximum(180.000000000000000)
        self.ds_set_ph_uc.setSingleStep(0.001000000000000)
        self.ds_set_ph_uc.setValue(120.000000000000000)

        self.grid_cal_manual.addWidget(self.ds_set_ph_uc, 4, 8, 1, 1)

        self.lbl_cal_val_ua = QLabel(self.widget_cal_manual)
        self.lbl_cal_val_ua.setObjectName(u"lbl_cal_val_ua")
        self.lbl_cal_val_ua.setFont(font)
        self.lbl_cal_val_ua.setStyleSheet(u"QLabel {\n"
"    border: 1px solid #90CAF9;\n"
"    padding: 8px;\n"
"    background-color: #E3F2FD;\n"
"    color: #0D47A1;\n"
"}\n"
"")
        self.lbl_cal_val_ua.setAlignment(Qt.AlignmentFlag.AlignCenter)

        self.grid_cal_manual.addWidget(self.lbl_cal_val_ua, 2, 6, 1, 1)

        self.rb_range_max = QRadioButton(self.widget_cal_manual)
        self.rb_range_max.setObjectName(u"rb_range_max")
        self.rb_range_max.setChecked(True)

        self.grid_cal_manual.addWidget(self.rb_range_max, 8, 8, 1, 1)

        self.ds_set_ph_ic = QDoubleSpinBox(self.widget_cal_manual)
        self.ds_set_ph_ic.setObjectName(u"ds_set_ph_ic")
        self.ds_set_ph_ic.setFont(font)
        self.ds_set_ph_ic.setAlignment(Qt.AlignmentFlag.AlignRight|Qt.AlignmentFlag.AlignTrailing|Qt.AlignmentFlag.AlignVCenter)
        self.ds_set_ph_ic.setDecimals(3)
        self.ds_set_ph_ic.setMinimum(-180.000000000000000)
        self.ds_set_ph_ic.setMaximum(180.000000000000000)
        self.ds_set_ph_ic.setSingleStep(0.001000000000000)
        self.ds_set_ph_ic.setValue(120.000000000000000)

        self.grid_cal_manual.addWidget(self.ds_set_ph_ic, 7, 8, 1, 1)


        self.verticalLayout.addLayout(self.grid_cal_manual)


        self.vboxLayout2.addWidget(self.widget_cal_manual)

        self.tabWidget.addTab(self.tab_cal_manual, "")

        self.vboxLayout.addWidget(self.tabWidget)

        self.widget_log = QWidget(self.centralwidget)
        self.widget_log.setObjectName(u"widget_log")
        sizePolicy4 = QSizePolicy(QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Expanding)
        sizePolicy4.setHorizontalStretch(0)
        sizePolicy4.setVerticalStretch(0)
        sizePolicy4.setHeightForWidth(self.widget_log.sizePolicy().hasHeightForWidth())
        self.widget_log.setSizePolicy(sizePolicy4)
        self.horizontalLayout = QHBoxLayout(self.widget_log)
        self.horizontalLayout.setObjectName(u"horizontalLayout")
        self.tb_log = QTextBrowser(self.widget_log)
        self.tb_log.setObjectName(u"tb_log")
        self.tb_log.setMinimumSize(QSize(0, 0))

        self.horizontalLayout.addWidget(self.tb_log)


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
        self.le_ip.setText(QCoreApplication.translate("MainWindow", u"192.168.64.229", None))
        self.le_ip.setPlaceholderText(QCoreApplication.translate("MainWindow", u"IP", None))
        self.le_username.setText(QCoreApplication.translate("MainWindow", u"root", None))
        self.le_username.setPlaceholderText(QCoreApplication.translate("MainWindow", u"\u7528\u6237\u540d", None))
        self.le_password.setText(QCoreApplication.translate("MainWindow", u"ht123", None))
        self.le_password.setPlaceholderText(QCoreApplication.translate("MainWindow", u"\u5bc6\u7801", None))
        self.lbl_ssh_status.setText(QCoreApplication.translate("MainWindow", u"\u672a\u8fde\u63a5", None))
        self.btn_connect.setText(QCoreApplication.translate("MainWindow", u"\u8fde\u63a5", None))
        self.btn_disconnect.setText(QCoreApplication.translate("MainWindow", u"\u65ad\u5f00", None))
        self.lbl_lib_version.setText(QCoreApplication.translate("MainWindow", u"Libcmx \u5e93\u7248\u672c:", None))
        self.le_lib_version.setText("")
        self.lbl_board_num.setText(QCoreApplication.translate("MainWindow", u"\u677f\u5361\u6570\u91cf:", None))
        self.le_board_num.setText("")
        self.lbl_board_slot_2.setText(QCoreApplication.translate("MainWindow", u"\u677f\u5361\u9009\u62e9:", None))
        self.lbl_board_resource.setText(QCoreApplication.translate("MainWindow", u"\u677f\u5361\u8d44\u6e90:", None))
        self.lbl_hdr_ia_auto.setText(QCoreApplication.translate("MainWindow", u"Ia", None))
        self.lbl_ref_ph_ub_auto.setText(QCoreApplication.translate("MainWindow", u"-120.0000 \u00b0", None))
        self.lbl_ref_val_uc_auto.setText(QCoreApplication.translate("MainWindow", u"57.7350 V", None))
        self.btn_cal_ic_auto.setText(QCoreApplication.translate("MainWindow", u"\u6821\u51c6", None))
        self.lbl_hdr_ref_val_auto.setText(QCoreApplication.translate("MainWindow", u"\u6700\u5927\u91cf\u7a0b", None))
        self.lbl_ref_val_ua_auto.setText(QCoreApplication.translate("MainWindow", u"57.7350 V", None))
        self.lbl_hdr_cal_single_auto.setText(QCoreApplication.translate("MainWindow", u"\u5355\u72ec\u6821\u51c6", None))
        self.lbl_ref_ph_ic_auto.setText(QCoreApplication.translate("MainWindow", u"120.0000 \u00b0", None))
        self.lbl_ref_val_ib_min_auto.setText(QCoreApplication.translate("MainWindow", u"1.0000 A", None))
        self.rb_range_min_auto.setText(QCoreApplication.translate("MainWindow", u"\u6700\u5c0f\u91cf\u7a0b", None))
        self.lbl_hdr_cal_val_auto.setText(QCoreApplication.translate("MainWindow", u"      \u6821\u51c6\u503c      ", None))
        self.lbl_ref_val_ub_min_auto.setText(QCoreApplication.translate("MainWindow", u"11.5470 V", None))
        self.lbl_hdr_uc_auto.setText(QCoreApplication.translate("MainWindow", u"Uc", None))
        self.btn_cal_all_auto.setText(QCoreApplication.translate("MainWindow", u"\u6821\u51c6\u5168\u90e8", None))
        self.lbl_ref_val_ia_auto.setText(QCoreApplication.translate("MainWindow", u"5.0000 A", None))
        self.lbl_hdr_ua_auto.setText(QCoreApplication.translate("MainWindow", u"Ua", None))
        self.lbl_hdr_orig_val_auto.setText(QCoreApplication.translate("MainWindow", u"      \u539f\u59cb\u503c      ", None))
        self.lbl_ref_val_ia_min_auto.setText(QCoreApplication.translate("MainWindow", u"1.0000 A", None))
        self.lbl_ref_val_ib_auto.setText(QCoreApplication.translate("MainWindow", u"5.0000 A", None))
        self.lbl_hdr_ref_ph_auto.setText(QCoreApplication.translate("MainWindow", u"\u53c2\u8003\u76f8\u4f4d(\u00b0)", None))
        self.lbl_hdr_ib_auto.setText(QCoreApplication.translate("MainWindow", u"Ib", None))
        self.lbl_hdr_ub_auto.setText(QCoreApplication.translate("MainWindow", u"Ub", None))
        self.lbl_ref_val_ic_auto.setText(QCoreApplication.translate("MainWindow", u"5.0000 A", None))
        self.btn_cal_ua_auto.setText(QCoreApplication.translate("MainWindow", u"\u6821\u51c6", None))
        self.lbl_cal_val_ia_min_auto.setText("")
        self.lbl_cal_val_ia_auto.setText("")
        self.rb_range_max_auto.setText(QCoreApplication.translate("MainWindow", u"\u6700\u5927\u91cf\u7a0b", None))
        self.lbl_ref_ph_ib_auto.setText(QCoreApplication.translate("MainWindow", u"-120.0000 \u00b0", None))
        self.lbl_ref_ph_uc_auto.setText(QCoreApplication.translate("MainWindow", u"120.0000 \u00b0", None))
        self.btn_cal_uc_auto.setText(QCoreApplication.translate("MainWindow", u"\u6821\u51c6", None))
        self.lbl_hdr_ic_auto.setText(QCoreApplication.translate("MainWindow", u"Ic", None))
        self.btn_cal_ub_auto.setText(QCoreApplication.translate("MainWindow", u"\u6821\u51c6", None))
        self.lbl_hdr_cal_val_min_auto.setText(QCoreApplication.translate("MainWindow", u"      \u6821\u51c6\u503c      ", None))
        self.lbl_hdr_ref_val_min_auto.setText(QCoreApplication.translate("MainWindow", u"\u6700\u5c0f\u91cf\u7a0b", None))
        self.lbl_ref_ph_ua_auto.setText(QCoreApplication.translate("MainWindow", u"0.0000 \u00b0", None))
        self.lbl_ref_ph_ia_auto.setText(QCoreApplication.translate("MainWindow", u"0.0000 \u00b0", None))
        self.lbl_hdr_orig_ph_auto.setText(QCoreApplication.translate("MainWindow", u" \u539f\u59cb\u76f8\u4f4d(\u00b0) ", None))
        self.lbl_ref_val_ub_auto.setText(QCoreApplication.translate("MainWindow", u"57.7350 V", None))
        self.lbl_orig_val_ia_min_auto.setText("")
        self.lbl_hdr_orig_val_min_auto.setText(QCoreApplication.translate("MainWindow", u"      \u539f\u59cb\u503c      ", None))
        self.lbl_ref_val_uc_min_auto.setText(QCoreApplication.translate("MainWindow", u"11.5470 V", None))
        self.lbl_ref_val_ua_min_auto.setText(QCoreApplication.translate("MainWindow", u"11.5470 V", None))
        self.btn_cal_ib_auto.setText(QCoreApplication.translate("MainWindow", u"\u6821\u51c6", None))
        self.btn_cal_ia_auto.setText(QCoreApplication.translate("MainWindow", u"\u6821\u51c6", None))
        self.lbl_orig_val_ia_auto.setText("")
        self.lbl_hdr_channel_auto.setText(QCoreApplication.translate("MainWindow", u"\u901a\u9053", None))
        self.lbl_hdr_cal_ph_auto.setText(QCoreApplication.translate("MainWindow", u" \u6821\u51c6\u76f8\u4f4d(\u00b0) ", None))
        self.lbl_ref_val_ic_min_auto.setText(QCoreApplication.translate("MainWindow", u"1.0000 A", None))
        self.tabWidget.setTabText(self.tabWidget.indexOf(self.tab_cal_auto), QCoreApplication.translate("MainWindow", u"\u81ea\u52a8\u6821\u51c6", None))
        self.lbl_hdr_ref_val.setText(QCoreApplication.translate("MainWindow", u"\u6700\u5927\u91cf\u7a0b", None))
        self.lbl_ref_ph_uc.setText(QCoreApplication.translate("MainWindow", u"120.0000 \u00b0", None))
        self.lbl_hdr_ub.setText(QCoreApplication.translate("MainWindow", u"Ub", None))
        self.lbl_hdr_ref_ph.setText(QCoreApplication.translate("MainWindow", u"\u53c2\u8003\u76f8\u4f4d(\u00b0)", None))
        self.lbl_ref_val_ib_min.setText(QCoreApplication.translate("MainWindow", u"1.0000 A", None))
        self.lbl_ref_val_ia_min.setText(QCoreApplication.translate("MainWindow", u"1.0000 A", None))
        self.lbl_hdr_channel.setText(QCoreApplication.translate("MainWindow", u"\u901a\u9053", None))
        self.btn_cal_uc.setText(QCoreApplication.translate("MainWindow", u"\u6821\u51c6", None))
        self.lbl_ref_val_ib.setText(QCoreApplication.translate("MainWindow", u"5.0000 A", None))
        self.lbl_ref_val_uc_min.setText(QCoreApplication.translate("MainWindow", u"11.5470 V", None))
        self.lbl_hdr_ref_val_min.setText(QCoreApplication.translate("MainWindow", u"\u6700\u5927\u91cf\u7a0b", None))
        self.lbl_ref_ph_ic.setText(QCoreApplication.translate("MainWindow", u"120.0000 \u00b0", None))
        self.btn_cal_ub.setText(QCoreApplication.translate("MainWindow", u"\u6821\u51c6", None))
        self.lbl_ref_val_ua.setText(QCoreApplication.translate("MainWindow", u"57.7350 V", None))
        self.lbl_ref_val_ua_min.setText(QCoreApplication.translate("MainWindow", u"11.5470 V", None))
        self.lbl_hdr_cal_ph.setText(QCoreApplication.translate("MainWindow", u" \u6821\u51c6\u76f8\u4f4d(\u00b0) ", None))
        self.lbl_hdr_uc.setText(QCoreApplication.translate("MainWindow", u"Uc", None))
        self.btn_cal_ua.setText(QCoreApplication.translate("MainWindow", u"\u6821\u51c6", None))
        self.lbl_hdr_ic.setText(QCoreApplication.translate("MainWindow", u"Ic", None))
        self.lbl_ref_val_ic.setText(QCoreApplication.translate("MainWindow", u"5.0000 A", None))
        self.lbl_hdr_orig_ph.setText(QCoreApplication.translate("MainWindow", u" \u539f\u59cb\u76f8\u4f4d(\u00b0) ", None))
        self.btn_cal_ia.setText(QCoreApplication.translate("MainWindow", u"\u6821\u51c6", None))
        self.lbl_hdr_cal_val.setText(QCoreApplication.translate("MainWindow", u"      \u6821\u51c6\u503c      ", None))
        self.lbl_hdr_ib.setText(QCoreApplication.translate("MainWindow", u"Ib", None))
        self.lbl_ref_val_ia.setText(QCoreApplication.translate("MainWindow", u"5.0000 A", None))
        self.lbl_ref_ph_ub.setText(QCoreApplication.translate("MainWindow", u"-120.0000 \u00b0", None))
        self.rb_range_min.setText(QCoreApplication.translate("MainWindow", u"\u6700\u5c0f\u91cf\u7a0b", None))
        self.lbl_hdr_ia.setText(QCoreApplication.translate("MainWindow", u"Ia", None))
        self.lbl_hdr_cal_val_min.setText(QCoreApplication.translate("MainWindow", u"      \u6821\u51c6\u503c      ", None))
        self.lbl_ref_val_ub_min.setText(QCoreApplication.translate("MainWindow", u"11.5470 V", None))
        self.lbl_hdr_ua.setText(QCoreApplication.translate("MainWindow", u"Ua", None))
        self.lbl_ref_ph_ua.setText(QCoreApplication.translate("MainWindow", u"0.0000 \u00b0", None))
        self.lbl_cal_val_ia.setText("")
        self.lbl_ref_ph_ib.setText(QCoreApplication.translate("MainWindow", u"-120.0000 \u00b0", None))
        self.lbl_hdr_orig_val.setText(QCoreApplication.translate("MainWindow", u"      \u539f\u59cb\u503c      ", None))
        self.lbl_ref_val_ub.setText(QCoreApplication.translate("MainWindow", u"57.7350 V", None))
        self.btn_cal_ib.setText(QCoreApplication.translate("MainWindow", u"\u6821\u51c6", None))
        self.btn_cal_all.setText(QCoreApplication.translate("MainWindow", u"\u6821\u51c6\u5168\u90e8", None))
        self.lbl_ref_val_uc.setText(QCoreApplication.translate("MainWindow", u"57.7350 V", None))
        self.btn_cal_ic.setText(QCoreApplication.translate("MainWindow", u"\u6821\u51c6", None))
        self.lbl_hdr_orig_val_min.setText(QCoreApplication.translate("MainWindow", u"      \u539f\u59cb\u503c      ", None))
        self.lbl_hdr_cal_single.setText(QCoreApplication.translate("MainWindow", u"\u5355\u72ec\u6821\u51c6", None))
        self.lbl_cal_val_ia_min.setText("")
        self.lbl_ref_ph_ia.setText(QCoreApplication.translate("MainWindow", u"0.0000 \u00b0", None))
        self.lbl_ref_val_ic_min.setText(QCoreApplication.translate("MainWindow", u"1.0000 A", None))
        self.rb_range_max.setText(QCoreApplication.translate("MainWindow", u"\u6700\u5927\u91cf\u7a0b", None))
        self.tabWidget.setTabText(self.tabWidget.indexOf(self.tab_cal_manual), QCoreApplication.translate("MainWindow", u"\u624b\u52a8\u6821\u51c6", None))
    # retranslateUi

