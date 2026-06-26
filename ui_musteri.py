# -*- coding: utf-8 -*-

################################################################################
## Form generated from reading UI file 'musteri.ui'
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
    QLineEdit, QPushButton, QSizePolicy, QTextEdit,
    QWidget)

class Ui_Form(object):
    def setupUi(self, Form):
        if not Form.objectName():
            Form.setObjectName(u"Form")
        Form.resize(847, 565)
        font = QFont()
        font.setItalic(True)
        Form.setFont(font)
        self.line_ad = QLineEdit(Form)
        self.line_ad.setObjectName(u"line_ad")
        self.line_ad.setGeometry(QRect(200, 110, 181, 28))
        self.line_soyad = QLineEdit(Form)
        self.line_soyad.setObjectName(u"line_soyad")
        self.line_soyad.setGeometry(QRect(570, 110, 211, 28))
        self.line_tc = QLineEdit(Form)
        self.line_tc.setObjectName(u"line_tc")
        self.line_tc.setGeometry(QRect(200, 160, 181, 28))
        self.date_dogum = QDateEdit(Form)
        self.date_dogum.setObjectName(u"date_dogum")
        self.date_dogum.setGeometry(QRect(570, 160, 211, 31))
        self.line_tel = QLineEdit(Form)
        self.line_tel.setObjectName(u"line_tel")
        self.line_tel.setGeometry(QRect(200, 210, 181, 28))
        self.line_meslek = QLineEdit(Form)
        self.line_meslek.setObjectName(u"line_meslek")
        self.line_meslek.setGeometry(QRect(570, 210, 211, 28))
        self.text_adres = QTextEdit(Form)
        self.text_adres.setObjectName(u"text_adres")
        self.text_adres.setGeometry(QRect(200, 270, 181, 85))
        self.combo_ehliyet = QComboBox(Form)
        self.combo_ehliyet.addItem("")
        self.combo_ehliyet.addItem("")
        self.combo_ehliyet.addItem("")
        self.combo_ehliyet.addItem("")
        self.combo_ehliyet.setObjectName(u"combo_ehliyet")
        self.combo_ehliyet.setGeometry(QRect(570, 250, 211, 28))
        self.combo_medeni = QComboBox(Form)
        self.combo_medeni.addItem("")
        self.combo_medeni.addItem("")
        self.combo_medeni.setObjectName(u"combo_medeni")
        self.combo_medeni.setGeometry(QRect(570, 290, 211, 28))
        self.combo_egitim = QComboBox(Form)
        self.combo_egitim.addItem("")
        self.combo_egitim.addItem("")
        self.combo_egitim.addItem("")
        self.combo_egitim.addItem("")
        self.combo_egitim.setObjectName(u"combo_egitim")
        self.combo_egitim.setGeometry(QRect(570, 330, 211, 28))
        self.label = QLabel(Form)
        self.label.setObjectName(u"label")
        self.label.setGeometry(QRect(170, 110, 31, 20))
        self.label_2 = QLabel(Form)
        self.label_2.setObjectName(u"label_2")
        self.label_2.setGeometry(QRect(170, 160, 31, 20))
        self.label_3 = QLabel(Form)
        self.label_3.setObjectName(u"label_3")
        self.label_3.setGeometry(QRect(150, 270, 41, 20))
        self.label_4 = QLabel(Form)
        self.label_4.setObjectName(u"label_4")
        self.label_4.setGeometry(QRect(100, 210, 91, 20))
        self.label_5 = QLabel(Form)
        self.label_5.setObjectName(u"label_5")
        self.label_5.setGeometry(QRect(520, 110, 51, 20))
        self.label_6 = QLabel(Form)
        self.label_6.setObjectName(u"label_6")
        self.label_6.setGeometry(QRect(470, 160, 91, 20))
        self.label_7 = QLabel(Form)
        self.label_7.setObjectName(u"label_7")
        self.label_7.setGeometry(QRect(510, 210, 51, 20))
        self.label_8 = QLabel(Form)
        self.label_8.setObjectName(u"label_8")
        self.label_8.setGeometry(QRect(480, 250, 91, 20))
        self.label_9 = QLabel(Form)
        self.label_9.setObjectName(u"label_9")
        self.label_9.setGeometry(QRect(450, 290, 111, 20))
        self.label_10 = QLabel(Form)
        self.label_10.setObjectName(u"label_10")
        self.label_10.setGeometry(QRect(460, 330, 111, 20))
        self.btn_kaydet = QPushButton(Form)
        self.btn_kaydet.setObjectName(u"btn_kaydet")
        self.btn_kaydet.setGeometry(QRect(200, 460, 90, 29))
        self.btn_temizle = QPushButton(Form)
        self.btn_temizle.setObjectName(u"btn_temizle")
        self.btn_temizle.setGeometry(QRect(400, 460, 90, 29))
        self.btn_geri = QPushButton(Form)
        self.btn_geri.setObjectName(u"btn_geri")
        self.btn_geri.setGeometry(QRect(590, 460, 90, 29))

        self.retranslateUi(Form)

        QMetaObject.connectSlotsByName(Form)
    # setupUi

    def retranslateUi(self, Form):
        Form.setWindowTitle(QCoreApplication.translate("Form", u"Form", None))
        self.combo_ehliyet.setItemText(0, QCoreApplication.translate("Form", u"A", None))
        self.combo_ehliyet.setItemText(1, QCoreApplication.translate("Form", u"B", None))
        self.combo_ehliyet.setItemText(2, QCoreApplication.translate("Form", u"C", None))
        self.combo_ehliyet.setItemText(3, QCoreApplication.translate("Form", u"D", None))

        self.combo_medeni.setItemText(0, QCoreApplication.translate("Form", u"Evli", None))
        self.combo_medeni.setItemText(1, QCoreApplication.translate("Form", u"Bekar", None))

        self.combo_egitim.setItemText(0, QCoreApplication.translate("Form", u"\u0130lkokul", None))
        self.combo_egitim.setItemText(1, QCoreApplication.translate("Form", u"Ortaokul", None))
        self.combo_egitim.setItemText(2, QCoreApplication.translate("Form", u"Lise", None))
        self.combo_egitim.setItemText(3, QCoreApplication.translate("Form", u"\u00dcniversite", None))

        self.label.setText(QCoreApplication.translate("Form", u"Ad:", None))
        self.label_2.setText(QCoreApplication.translate("Form", u"TC :", None))
        self.label_3.setText(QCoreApplication.translate("Form", u"Adres:", None))
        self.label_4.setText(QCoreApplication.translate("Form", u"Cep Telefonu:", None))
        self.label_5.setText(QCoreApplication.translate("Form", u"Soyad:", None))
        self.label_6.setText(QCoreApplication.translate("Form", u"Do\u011fum Tarihi:", None))
        self.label_7.setText(QCoreApplication.translate("Form", u"Meslek:", None))
        self.label_8.setText(QCoreApplication.translate("Form", u"Ehliyet S\u0131n\u0131f\u0131:", None))
        self.label_9.setText(QCoreApplication.translate("Form", u"Medeni Durumu:", None))
        self.label_10.setText(QCoreApplication.translate("Form", u"E\u011fitim Durumu:", None))
        self.btn_kaydet.setText(QCoreApplication.translate("Form", u"Kaydet", None))
        self.btn_temizle.setText(QCoreApplication.translate("Form", u"Temizle", None))
        self.btn_geri.setText(QCoreApplication.translate("Form", u"Geri", None))
    # retranslateUi

