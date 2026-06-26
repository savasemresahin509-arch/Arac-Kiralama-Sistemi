# -*- coding: utf-8 -*-

################################################################################
## Form generated from reading UI file 'liste.ui'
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
from PySide6.QtWidgets import (QApplication, QHeaderView, QPushButton, QSizePolicy,
    QTableWidget, QTableWidgetItem, QWidget)

class Ui_Form(object):
    def setupUi(self, Form):
        if not Form.objectName():
            Form.setObjectName(u"Form")
        Form.resize(1208, 551)
        font = QFont()
        font.setItalic(True)
        Form.setFont(font)
        self.table_kiralar = QTableWidget(Form)
        if (self.table_kiralar.columnCount() < 6):
            self.table_kiralar.setColumnCount(6)
        __qtablewidgetitem = QTableWidgetItem()
        self.table_kiralar.setHorizontalHeaderItem(0, __qtablewidgetitem)
        __qtablewidgetitem1 = QTableWidgetItem()
        self.table_kiralar.setHorizontalHeaderItem(1, __qtablewidgetitem1)
        __qtablewidgetitem2 = QTableWidgetItem()
        self.table_kiralar.setHorizontalHeaderItem(2, __qtablewidgetitem2)
        __qtablewidgetitem3 = QTableWidgetItem()
        self.table_kiralar.setHorizontalHeaderItem(3, __qtablewidgetitem3)
        __qtablewidgetitem4 = QTableWidgetItem()
        self.table_kiralar.setHorizontalHeaderItem(4, __qtablewidgetitem4)
        __qtablewidgetitem5 = QTableWidgetItem()
        self.table_kiralar.setHorizontalHeaderItem(5, __qtablewidgetitem5)
        self.table_kiralar.setObjectName(u"table_kiralar")
        self.table_kiralar.setGeometry(QRect(40, 110, 1021, 281))
        self.btn_yenile = QPushButton(Form)
        self.btn_yenile.setObjectName(u"btn_yenile")
        self.btn_yenile.setGeometry(QRect(360, 450, 90, 29))
        self.btn_geri = QPushButton(Form)
        self.btn_geri.setObjectName(u"btn_geri")
        self.btn_geri.setGeometry(QRect(690, 450, 90, 29))

        self.retranslateUi(Form)

        QMetaObject.connectSlotsByName(Form)
    # setupUi

    def retranslateUi(self, Form):
        Form.setWindowTitle(QCoreApplication.translate("Form", u"Form", None))
        ___qtablewidgetitem = self.table_kiralar.horizontalHeaderItem(0)
        ___qtablewidgetitem.setText(QCoreApplication.translate("Form", u"M\u00fc\u015fteri", None));
        ___qtablewidgetitem1 = self.table_kiralar.horizontalHeaderItem(1)
        ___qtablewidgetitem1.setText(QCoreApplication.translate("Form", u"Ara\u00e7", None));
        ___qtablewidgetitem2 = self.table_kiralar.horizontalHeaderItem(2)
        ___qtablewidgetitem2.setText(QCoreApplication.translate("Form", u"Ba\u015flang\u0131\u00e7 Tarihi", None));
        ___qtablewidgetitem3 = self.table_kiralar.horizontalHeaderItem(3)
        ___qtablewidgetitem3.setText(QCoreApplication.translate("Form", u"Biti\u015f Tarihi", None));
        ___qtablewidgetitem4 = self.table_kiralar.horizontalHeaderItem(4)
        ___qtablewidgetitem4.setText(QCoreApplication.translate("Form", u"G\u00fcn", None));
        ___qtablewidgetitem5 = self.table_kiralar.horizontalHeaderItem(5)
        ___qtablewidgetitem5.setText(QCoreApplication.translate("Form", u"Tutar", None));
        self.btn_yenile.setText(QCoreApplication.translate("Form", u"Yenile", None))
        self.btn_geri.setText(QCoreApplication.translate("Form", u"Geri", None))
    # retranslateUi

