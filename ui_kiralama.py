# -*- coding: utf-8 -*-

################################################################################
## Form generated from reading UI file 'kiralama.ui'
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
from PySide6.QtWidgets import (QApplication, QComboBox, QDateEdit, QLabel,
    QLineEdit, QPushButton, QSizePolicy, QSpinBox,
    QWidget)

class Ui_Form(object):
    def setupUi(self, Form):
        if not Form.objectName():
            Form.setObjectName(u"Form")
        Form.resize(511, 400)
        font = QFont()
        font.setItalic(True)
        Form.setFont(font)
        self.label = QLabel(Form)
        self.label.setObjectName(u"label")
        self.label.setGeometry(QRect(70, 40, 61, 20))
        self.label_2 = QLabel(Form)
        self.label_2.setObjectName(u"label_2")
        self.label_2.setGeometry(QRect(90, 80, 41, 20))
        self.label_3 = QLabel(Form)
        self.label_3.setObjectName(u"label_3")
        self.label_3.setGeometry(QRect(30, 120, 101, 20))
        self.label_4 = QLabel(Form)
        self.label_4.setObjectName(u"label_4")
        self.label_4.setGeometry(QRect(60, 160, 71, 20))
        self.label_5 = QLabel(Form)
        self.label_5.setObjectName(u"label_5")
        self.label_5.setGeometry(QRect(40, 200, 91, 20))
        self.combo_marka = QComboBox(Form)
        self.combo_marka.setObjectName(u"combo_marka")
        self.combo_marka.setGeometry(QRect(160, 40, 161, 28))
        self.combo_arac = QComboBox(Form)
        self.combo_arac.setObjectName(u"combo_arac")
        self.combo_arac.setGeometry(QRect(160, 80, 161, 28))
        self.date_baslangic = QDateEdit(Form)
        self.date_baslangic.setObjectName(u"date_baslangic")
        self.date_baslangic.setGeometry(QRect(160, 120, 161, 29))
        self.spin_gun = QSpinBox(Form)
        self.spin_gun.setObjectName(u"spin_gun")
        self.spin_gun.setGeometry(QRect(160, 160, 161, 29))
        self.line_yer = QLineEdit(Form)
        self.line_yer.setObjectName(u"line_yer")
        self.line_yer.setGeometry(QRect(160, 200, 161, 28))
        self.btn_kirala = QPushButton(Form)
        self.btn_kirala.setObjectName(u"btn_kirala")
        self.btn_kirala.setGeometry(QRect(60, 310, 90, 29))
        self.btn_geri = QPushButton(Form)
        self.btn_geri.setObjectName(u"btn_geri")
        self.btn_geri.setGeometry(QRect(320, 310, 90, 29))
        self.label_toplam = QLabel(Form)
        self.label_toplam.setObjectName(u"label_toplam")
        self.label_toplam.setGeometry(QRect(40, 250, 91, 20))

        self.retranslateUi(Form)

        QMetaObject.connectSlotsByName(Form)
    # setupUi

    def retranslateUi(self, Form):
        Form.setWindowTitle(QCoreApplication.translate("Form", u"Form", None))
        self.label.setText(QCoreApplication.translate("Form", u"M\u00fc\u015fteri :", None))
        self.label_2.setText(QCoreApplication.translate("Form", u"Ara\u00e7 :", None))
        self.label_3.setText(QCoreApplication.translate("Form", u"Kiralama Tarihi:", None))
        self.label_4.setText(QCoreApplication.translate("Form", u"G\u00fcn Say\u0131s\u0131:", None))
        self.label_5.setText(QCoreApplication.translate("Form", u"Gidece\u011fi Yer :", None))
        self.btn_kirala.setText(QCoreApplication.translate("Form", u"Kirala", None))
        self.btn_geri.setText(QCoreApplication.translate("Form", u"Geri", None))
        self.label_toplam.setText(QCoreApplication.translate("Form", u"Toplam Tutar:", None))
    # retranslateUi

