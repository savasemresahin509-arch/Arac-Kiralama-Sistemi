# -*- coding: utf-8 -*-

################################################################################
## Form generated from reading UI file 'form.ui'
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
from PySide6.QtWidgets import (QApplication, QGridLayout, QGroupBox, QLabel,
    QPushButton, QSizePolicy, QWidget)

class Ui_Widget(object):
    def setupUi(self, Widget):
        if not Widget.objectName():
            Widget.setObjectName(u"Widget")
        Widget.resize(1115, 688)
        self.anabaslik = QLabel(Widget)
        self.anabaslik.setObjectName(u"anabaslik")
        self.anabaslik.setGeometry(QRect(390, 40, 411, 51))
        font = QFont()
        font.setPointSize(20)
        font.setBold(True)
        font.setItalic(True)
        self.anabaslik.setFont(font)
        self.groupBox = QGroupBox(Widget)
        self.groupBox.setObjectName(u"groupBox")
        self.groupBox.setGeometry(QRect(120, 290, 871, 271))
        font1 = QFont()
        font1.setPointSize(16)
        font1.setBold(True)
        font1.setItalic(True)
        self.groupBox.setFont(font1)
        self.gridLayoutWidget = QWidget(self.groupBox)
        self.gridLayoutWidget.setObjectName(u"gridLayoutWidget")
        self.gridLayoutWidget.setGeometry(QRect(29, 49, 821, 203))
        self.gridLayout = QGridLayout(self.gridLayoutWidget)
        self.gridLayout.setObjectName(u"gridLayout")
        self.gridLayout.setContentsMargins(0, 0, 0, 0)
        self.btn_musteri = QPushButton(self.gridLayoutWidget)
        self.btn_musteri.setObjectName(u"btn_musteri")

        self.gridLayout.addWidget(self.btn_musteri, 0, 0, 1, 1)

        self.btn_arac = QPushButton(self.gridLayoutWidget)
        self.btn_arac.setObjectName(u"btn_arac")

        self.gridLayout.addWidget(self.btn_arac, 1, 0, 1, 1)

        self.btn_kiralama = QPushButton(self.gridLayoutWidget)
        self.btn_kiralama.setObjectName(u"btn_kiralama")

        self.gridLayout.addWidget(self.btn_kiralama, 2, 0, 1, 1)

        self.btn_liste = QPushButton(self.gridLayoutWidget)
        self.btn_liste.setObjectName(u"btn_liste")

        self.gridLayout.addWidget(self.btn_liste, 3, 0, 1, 1)


        self.retranslateUi(Widget)

        QMetaObject.connectSlotsByName(Widget)
    # setupUi

    def retranslateUi(self, Widget):
        Widget.setWindowTitle(QCoreApplication.translate("Widget", u"Widget", None))
        self.anabaslik.setText(QCoreApplication.translate("Widget", u"ARA\u00c7 K\u0130RALAMA S\u0130STEM\u0130", None))
        self.groupBox.setTitle(QCoreApplication.translate("Widget", u"\u0130\u015flemler", None))
        self.btn_musteri.setText(QCoreApplication.translate("Widget", u"M\u00fc\u015fteri \u0130\u015flemleri", None))
        self.btn_arac.setText(QCoreApplication.translate("Widget", u"Ara\u00e7 \u0130\u015flemleri", None))
        self.btn_kiralama.setText(QCoreApplication.translate("Widget", u"Ara\u00e7 Kiralama", None))
        self.btn_liste.setText(QCoreApplication.translate("Widget", u"Kirada Olan Ara\u00e7lar", None))
    # retranslateUi

