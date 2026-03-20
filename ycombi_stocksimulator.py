# -*- coding: utf-8 -*-
# Stock Simulator - Complete Source Code
# Compiled from CBSE Class 12 Computer Science Project by Tanmmay Gupta

'''
Notes about database tables:
login_cred has login details
stockmarket_data has tickers of companies
original_stocks has total price bought originally
stocks_owned has number of stocks owned at that time and number column shows
number of stock companies where stocks are owned
'''

from PyQt5 import QtCore, QtGui, QtWidgets
import mysql.connector
import yfinance as yf
import os
from datetime import date, timedelta
from currency_converter import CurrencyConverter
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
sns.set()

mydb = mysql.connector.connect(
    host="localhost",
    user="root",
    password="Aditi09@",
    autocommit=True
)
cur = mydb.cursor()
cur.execute('use stocksim')


# ─────────────────────────────────────────────
# LOGIN PAGE
# ─────────────────────────────────────────────

class Ui_MainWindow1(object):

    def setupUi(self, MainWindow1):
        MainWindow1.setObjectName("MainWindow1")
        MainWindow1.resize(1335, 767)
        self.centralwidget = QtWidgets.QWidget(MainWindow1)
        self.centralwidget.setObjectName("centralwidget")

        self.label = QtWidgets.QLabel(self.centralwidget)
        self.label.setGeometry(QtCore.QRect(10, -10, 531, 701))
        self.label.setMaximumSize(QtCore.QSize(971, 16777215))
        self.label.setText("")
        self.label.setPixmap(QtGui.QPixmap("stockbg.png"))
        self.label.setScaledContents(True)
        self.label.setObjectName("label")

        self.label_3 = QtWidgets.QLabel(self.centralwidget)
        self.label_3.setGeometry(QtCore.QRect(500, 120, 391, 521))
        self.label_3.setStyleSheet("border-radius: 15px;\n"
                                   "background-color: rgba(0, 0, 0, 150);")
        self.label_3.setText("")
        self.label_3.setObjectName("label_3")

        self.label_4 = QtWidgets.QLabel(self.centralwidget)
        self.label_4.setGeometry(QtCore.QRect(540, 230, 111, 61))
        self.label_4.setStyleSheet("COLOR:rgb(255, 226, 3);\n"
                                   "background-color: rgba(255, 255, 255, 0);\n"
                                   "font: 13pt \"Perpetua\";")
        self.label_4.setObjectName("label_4")

        self.lineEdit = QtWidgets.QLineEdit(self.centralwidget)
        self.lineEdit.setGeometry(QtCore.QRect(530, 290, 331, 51))
        self.lineEdit.setStyleSheet("BORDER-RADIUS: 15PX;\n"
                                    "font: 11pt \"MS Shell Dlg 2\";\n"
                                    "color: rgb(255, 255, 255);\n"
                                    "background-color: rgba(252, 232, 74, 100);\n")
        self.lineEdit.setObjectName("lineEdit")

        self.label_5 = QtWidgets.QLabel(self.centralwidget)
        self.label_5.setGeometry(QtCore.QRect(540, 350, 111, 61))
        self.label_5.setStyleSheet("COLOR:rgb(255, 226, 3);\n"
                                   "background-color: rgba(255, 255, 255, 0);\n"
                                   "font: 13pt \"Perpetua\";")
        self.label_5.setObjectName("label_5")

        self.forgot = QtWidgets.QPushButton(self.centralwidget)
        self.forgot.setGeometry(QtCore.QRect(540, 470, 155, 31))
        self.forgot.setStyleSheet("background-color: rgba(255, 255, 255, 0);\n"
                                  "font: 11pt \"MS Shell Dlg 2\";\n"
                                  "color: rgb(255, 206, 58);")
        self.forgot.setObjectName("forgot")

        self.label_6 = QtWidgets.QLabel(self.centralwidget)
        self.label_6.setGeometry(QtCore.QRect(620, 70, 141, 111))
        self.label_6.setStyleSheet("border-radius: 10px")
        self.label_6.setText("")
        self.label_6.setPixmap(QtGui.QPixmap("logo.png"))
        self.label_6.setScaledContents(True)
        self.label_6.setObjectName("label_6")

        self.label_7 = QtWidgets.QLabel(self.centralwidget)
        self.label_7.setGeometry(QtCore.QRect(640, 190, 371, 41))
        self.label_7.setStyleSheet("COLOR:rgb(255, 226, 3);\n"
                                   "background-color: rgba(255, 255, 255, 0);\n"
                                   "font: 18pt \"Perpetua\";")
        self.label_7.setObjectName("label_7")

        self.new_here = QtWidgets.QPushButton(
            self.centralwidget, clicked=lambda: self.clicknew(MainWindow1))
        self.new_here.setGeometry(QtCore.QRect(530, 500, 171, 51))
        self.new_here.setStyleSheet("background-color: rgba(255, 255, 255, 0);\n"
                                    "font: 11pt \"MS Shell Dlg 2\";\n"
                                    "color: rgb(255, 206, 58);")
        self.new_here.setObjectName("new_here")

        self.pushButton_3 = QtWidgets.QPushButton(
            self.centralwidget, clicked=lambda: self.clicklogin(MainWindow1))
        self.pushButton_3.setGeometry(QtCore.QRect(620, 560, 151, 31))
        self.pushButton_3.setStyleSheet("background-color: rgba(255, 255, 255, 0);\n"
                                        "color: rgb(245, 81, 0);\n"
                                        "font: 12pt \"MS Shell Dlg 2\";\n"
                                        "border-radius: 15px;\n"
                                        "background-color: rgba(98, 98, 98, 150);\n")
        self.pushButton_3.setObjectName("pushButton_3")
        self.pushButton_3.setShortcut("Return")

        self.label_2 = QtWidgets.QLabel(self.centralwidget)
        self.label_2.setGeometry(QtCore.QRect(530, -150, 541, 841))
        self.label_2.setMaximumSize(QtCore.QSize(971, 16777215))
        self.label_2.setText("")
        self.label_2.setPixmap(QtGui.QPixmap("stockbg.png"))
        self.label_2.setScaledContents(True)
        self.label_2.setObjectName("label_2")

        self.label_8 = QtWidgets.QLabel(self.centralwidget)
        self.label_8.setGeometry(QtCore.QRect(700, -30, 541, 721))
        self.label_8.setMaximumSize(QtCore.QSize(971, 16777215))
        self.label_8.setText("")
        self.label_8.setPixmap(QtGui.QPixmap("stockbg.png"))
        self.label_8.setScaledContents(True)
        self.label_8.setObjectName("label_8")

        self.label_9 = QtWidgets.QLabel(self.centralwidget)
        self.label_9.setGeometry(QtCore.QRect(950, -60, 561, 751))
        self.label_9.setMaximumSize(QtCore.QSize(971, 16777215))
        self.label_9.setText("")
        self.label_9.setPixmap(QtGui.QPixmap("stockbg.png"))
        self.label_9.setScaledContents(True)
        self.label_9.setObjectName("label_9")

        self.lineEdit_2 = QtWidgets.QLineEdit(self.centralwidget)
        self.lineEdit_2.setGeometry(QtCore.QRect(530, 400, 331, 51))
        self.lineEdit_2.setStyleSheet("BORDER-RADIUS: 15PX;\n"
                                      "font: 11pt \"MS Shell Dlg 2\";\n"
                                      "color: rgb(255, 255, 255);\n"
                                      "background-color: rgba(252, 232, 74, 100);\n")
        self.lineEdit_2.setObjectName("lineEdit_2")
        self.lineEdit_2.setEchoMode(QtWidgets.QLineEdit.Password)

        self.label_9.raise_()
        self.label_8.raise_()
        self.label_2.raise_()
        self.label.raise_()
        self.label_3.raise_()
        self.label_4.raise_()
        self.lineEdit.raise_()
        self.label_5.raise_()
        self.forgot.raise_()
        self.label_6.raise_()
        self.label_7.raise_()
        self.new_here.raise_()
        self.pushButton_3.raise_()
        self.lineEdit_2.raise_()

        MainWindow1.setCentralWidget(self.centralwidget)
        self.menubar = QtWidgets.QMenuBar(MainWindow1)
        self.menubar.setGeometry(QtCore.QRect(0, 0, 1335, 21))
        self.menubar.setObjectName("menubar")
        MainWindow1.setMenuBar(self.menubar)
        self.statusbar = QtWidgets.QStatusBar(MainWindow1)
        self.statusbar.setObjectName("statusbar")
        MainWindow1.setStatusBar(self.statusbar)
        self.retranslateUi(MainWindow1)
        QtCore.QMetaObject.connectSlotsByName(MainWindow1)

    def retranslateUi(self, MainWindow1):
        _translate = QtCore.QCoreApplication.translate
        MainWindow1.setWindowTitle(_translate("MainWindow1", "MainWindow"))
        self.label_4.setText(_translate("MainWindow1", "USERNAME"))
        self.label_5.setText(_translate("MainWindow1", "PASSWORD"))
        self.forgot.setText(_translate("MainWindow1", "Forgot Password?"))
        self.label_7.setText(_translate("MainWindow1", "SIGN IN"))
        self.new_here.setText(_translate("MainWindow1", " New here? Sign Up"))
        self.pushButton_3.setText(_translate("MainWindow1", "LOGIN"))

    def clicklogin(self, mwin):
        username = self.lineEdit.text()
        password = self.lineEdit_2.text()
        cur.execute('select * from login_cred where username="{}"'.format(username))
        f = open('user_data.txt', 'w+')
        res = cur.fetchall()
        for i in res:
            if i[1] == password:
                f.write(username)
                f.close()
                self.window1 = QtWidgets.QMainWindow()
                self.ui = Ui_MainInterface()
                self.ui.setupUi(self.window1)
                self.window1.show()
                mwin.close()
                break

    def clicknew(self, mwin):
        self.window = QtWidgets.QMainWindow()
        self.ui = Ui_MainWindow()
        self.ui.setupUi(self.window)
        self.window.show()
        mwin.close()


# ─────────────────────────────────────────────
# SIGN UP PAGE
# ─────────────────────────────────────────────

class Ui_MainWindow(object):

    def setupUi(self, MainWindow):
        MainWindow.setObjectName("MainWindow")
        MainWindow.resize(1335, 767)
        self.centralwidget = QtWidgets.QWidget(MainWindow)
        self.centralwidget.setObjectName("centralwidget")

        self.label = QtWidgets.QLabel(self.centralwidget)
        self.label.setGeometry(QtCore.QRect(10, -10, 531, 701))
        self.label.setMaximumSize(QtCore.QSize(971, 16777215))
        self.label.setText("")
        self.label.setPixmap(QtGui.QPixmap("stockbg.png"))
        self.label.setScaledContents(True)
        self.label.setObjectName("label")

        self.label_3 = QtWidgets.QLabel(self.centralwidget)
        self.label_3.setGeometry(QtCore.QRect(500, 120, 391, 550))
        self.label_3.setStyleSheet("border-radius: 15px;\n"
                                   "background-color: rgba(0, 0, 0, 150);")
        self.label_3.setText("")
        self.label_3.setObjectName("label_3")

        self.label_4 = QtWidgets.QLabel(self.centralwidget)
        self.label_4.setGeometry(QtCore.QRect(550, 230, 111, 61))
        self.label_4.setStyleSheet("COLOR:rgb(255, 226, 3);\n"
                                   "background-color: rgba(255, 255, 255, 0);\n"
                                   "font: 13pt \"Perpetua\";")
        self.label_4.setObjectName("label_4")

        self.lineEdit = QtWidgets.QLineEdit(self.centralwidget)
        self.lineEdit.setGeometry(QtCore.QRect(530, 290, 331, 51))
        self.lineEdit.setStyleSheet("BORDER-RADIUS: 15PX;\n"
                                    "font: 11pt \"MS Shell Dlg 2\";\n"
                                    "color: rgb(255, 255, 255);\n"
                                    "background-color: rgba(252, 232, 74, 100);\n")
        self.lineEdit.setText("")
        self.lineEdit.setObjectName("lineEdit")

        self.label_5 = QtWidgets.QLabel(self.centralwidget)
        self.label_5.setGeometry(QtCore.QRect(550, 350, 111, 61))
        self.label_5.setStyleSheet("COLOR:rgb(255, 226, 3);\n"
                                   "background-color: rgba(255, 255, 255, 0);\n"
                                   "font: 13pt \"Perpetua\";")
        self.label_5.setObjectName("label_5")

        self.label_6 = QtWidgets.QLabel(self.centralwidget)
        self.label_6.setGeometry(QtCore.QRect(630, 70, 141, 111))
        self.label_6.setStyleSheet("border-radius: 10px")
        self.label_6.setText("")
        self.label_6.setPixmap(QtGui.QPixmap("logo.png"))
        self.label_6.setScaledContents(True)
        self.label_6.setObjectName("label_6")

        self.label_7 = QtWidgets.QLabel(self.centralwidget)
        self.label_7.setGeometry(QtCore.QRect(560, 190, 371, 41))
        self.label_7.setStyleSheet("COLOR:rgb(255, 226, 3);\n"
                                   "background-color: rgba(255, 255, 255, 0);\n"
                                   "font: 18pt \"Perpetua\";")
        self.label_7.setObjectName("label_7")

        self.pushButton_3 = QtWidgets.QPushButton(
            self.centralwidget, clicked=lambda: self.clicksignup(MainWindow))
        self.pushButton_3.setGeometry(QtCore.QRect(620, 600, 151, 31))
        self.pushButton_3.setStyleSheet("background-color: rgba(255, 255, 255, 0);\n"
                                        "color: rgb(245, 81, 0);\n"
                                        "font: 12pt \"MS Shell Dlg 2\";\n"
                                        "border-radius: 15px;\n"
                                        "background-color: rgba(98, 98, 98, 150);\n")
        self.pushButton_3.setObjectName("pushButton_3")

        self.label_2 = QtWidgets.QLabel(self.centralwidget)
        self.label_2.setGeometry(QtCore.QRect(530, -150, 541, 841))
        self.label_2.setMaximumSize(QtCore.QSize(971, 16777215))
        self.label_2.setText("")
        self.label_2.setPixmap(QtGui.QPixmap("stockbg.png"))
        self.label_2.setScaledContents(True)
        self.label_2.setObjectName("label_2")

        self.label_8 = QtWidgets.QLabel(self.centralwidget)
        self.label_8.setGeometry(QtCore.QRect(700, -30, 541, 721))
        self.label_8.setMaximumSize(QtCore.QSize(971, 16777215))
        self.label_8.setText("")
        self.label_8.setPixmap(QtGui.QPixmap("stockbg.png"))
        self.label_8.setScaledContents(True)
        self.label_8.setObjectName("label_8")

        self.label_9 = QtWidgets.QLabel(self.centralwidget)
        self.label_9.setGeometry(QtCore.QRect(950, -60, 561, 751))
        self.label_9.setMaximumSize(QtCore.QSize(971, 16777215))
        self.label_9.setText("")
        self.label_9.setPixmap(QtGui.QPixmap("stockbg.png"))
        self.label_9.setScaledContents(True)
        self.label_9.setObjectName("label_9")

        self.lineEdit_2 = QtWidgets.QLineEdit(self.centralwidget)
        self.lineEdit_2.setGeometry(QtCore.QRect(530, 400, 331, 51))
        self.lineEdit_2.setStyleSheet("BORDER-RADIUS: 15PX;\n"
                                      "font: 11pt \"MS Shell Dlg 2\";\n"
                                      "color: rgb(255, 255, 255);\n"
                                      "background-color: rgba(252, 232, 74, 100);\n")
        self.lineEdit_2.setText("")
        self.lineEdit_2.setObjectName("lineEdit_2")
        self.lineEdit_2.setEchoMode(QtWidgets.QLineEdit.Password)

        self.label_10 = QtWidgets.QLabel(self.centralwidget)
        self.label_10.setGeometry(QtCore.QRect(550, 460, 300, 61))
        self.label_10.setStyleSheet("COLOR:rgb(255, 226, 3);\n"
                                    "background-color: rgba(255, 255, 255, 0);\n"
                                    "font: 13pt \"Perpetua\";")
        self.label_10.setObjectName("label_10")

        self.lineEdit_3 = QtWidgets.QLineEdit(self.centralwidget)
        self.lineEdit_3.setGeometry(QtCore.QRect(530, 520, 331, 51))
        self.lineEdit_3.setStyleSheet("BORDER-RADIUS: 15PX;\n"
                                      "font: 11pt \"MS Shell Dlg 2\";\n"
                                      "color: rgb(255, 255, 255);\n"
                                      "background-color: rgba(252, 232, 74, 100);\n")
        self.lineEdit_3.setText("")
        self.lineEdit_3.setObjectName("lineEdit_3")

        self.label_9.raise_()
        self.label_8.raise_()
        self.label_2.raise_()
        self.label.raise_()
        self.label_3.raise_()
        self.label_4.raise_()
        self.lineEdit.raise_()
        self.label_5.raise_()
        self.label_6.raise_()
        self.label_7.raise_()
        self.pushButton_3.raise_()
        self.lineEdit_2.raise_()
        self.label_10.raise_()
        self.lineEdit_3.raise_()

        MainWindow.setCentralWidget(self.centralwidget)
        self.menubar = QtWidgets.QMenuBar(MainWindow)
        self.menubar.setGeometry(QtCore.QRect(0, 0, 1335, 21))
        self.menubar.setObjectName("menubar")
        MainWindow.setMenuBar(self.menubar)
        self.statusbar = QtWidgets.QStatusBar(MainWindow)
        self.statusbar.setObjectName("statusbar")
        MainWindow.setStatusBar(self.statusbar)
        self.retranslateUi(MainWindow)
        QtCore.QMetaObject.connectSlotsByName(MainWindow)

    def retranslateUi(self, MainWindow):
        _translate = QtCore.QCoreApplication.translate
        MainWindow.setWindowTitle(_translate("MainWindow", "MainWindow"))
        self.label_4.setText(_translate("MainWindow", "USERNAME"))
        self.label_5.setText(_translate("MainWindow", "PASSWORD"))
        self.label_7.setText(_translate("MainWindow", "SIGN UP TO "))
        self.pushButton_3.setText(_translate("MainWindow", "SIGN UP"))
        self.label_10.setText(_translate("MainWindow", "DATE OF BIRTH (YYYY/MM/DD)"))

    def clicksignup(self, mwin):
        username = self.lineEdit.text()
        password = self.lineEdit_2.text()
        dob = self.lineEdit_3.text()
        tod = date.today()
        cur.execute('insert into login_cred values("{}","{}","{}","{}")'.format(
            username, password, dob, tod))
        cur.execute('insert into stocks_owned(username) values("{}")'.format(username))
        cur.execute('insert into original_stocks(username) values("{}")'.format(username))
        cur.execute('insert into account values("{}",0,0)'.format(username))
        cur.execute('insert into bank_account values("{}",5000000)'.format(username))
        f = open('user_data.txt', 'w+')
        f.write(username)
        f.close()
        self.window = QtWidgets.QMainWindow()
        self.ui = Ui_MainInterface()
        self.ui.setupUi(self.window)
        self.window.show()
        mwin.close()


# ─────────────────────────────────────────────
# MAIN INTERFACE PAGE
# ─────────────────────────────────────────────

class Ui_MainInterface(object):

    def setupUi(self, MainInterface):
        MainInterface.setObjectName("MainInterface")
        MainInterface.resize(1648, 886)
        MainInterface.setStyleSheet("background-color: rgb(0, 0, 0);")
        self.centralwidget = QtWidgets.QWidget(MainInterface)
        self.centralwidget.setObjectName("centralwidget")

        self.scrollArea = QtWidgets.QScrollArea(self.centralwidget)
        self.scrollArea.setGeometry(QtCore.QRect(70, 160, 451, 691))
        sizePolicy = QtWidgets.QSizePolicy(
            QtWidgets.QSizePolicy.Expanding, QtWidgets.QSizePolicy.Fixed)
        sizePolicy.setHorizontalStretch(0)
        sizePolicy.setVerticalStretch(0)
        sizePolicy.setHeightForWidth(self.scrollArea.sizePolicy().hasHeightForWidth())
        self.scrollArea.setSizePolicy(sizePolicy)
        self.scrollArea.setStyleSheet("background-color: rgb(0, 0, 0);\n"
                                      "border-radius:15px\n")
        self.scrollArea.setWidgetResizable(True)
        self.scrollArea.setObjectName("scrollArea")

        self.scrollAreaWidgetContents = QtWidgets.QWidget()
        self.scrollAreaWidgetContents.setGeometry(QtCore.QRect(0, 0, 430, 3192))
        self.scrollAreaWidgetContents.setObjectName("scrollAreaWidgetContents")
        self.verticalLayout = QtWidgets.QVBoxLayout(self.scrollAreaWidgetContents)
        self.verticalLayout.setObjectName("verticalLayout")

        # Stock buttons
        stock_btn_style = ("background-color: rgb(18, 18, 18);\n"
                           "font: 12pt \"MS Shell Dlg 2\";\n"
                           "color: rgb(0, 223, 223);")

        self.AAPL = QtWidgets.QPushButton(
            self.scrollAreaWidgetContents,
            clicked=lambda: self.click('AAPL', MainInterface))
        self.AAPL.setMinimumSize(QtCore.QSize(0, 50))
        self.AAPL.setStyleSheet("\n" + stock_btn_style)
        self.AAPL.setObjectName("AAPL")
        self.verticalLayout.addWidget(self.AAPL)

        self.ADBE = QtWidgets.QPushButton(self.scrollAreaWidgetContents)
        self.ADBE.setMinimumSize(QtCore.QSize(0, 50))
        self.ADBE.setStyleSheet("\n" + stock_btn_style)
        self.ADBE.setObjectName("ADBE")
        self.verticalLayout.addWidget(self.ADBE)

        self.ADS = QtWidgets.QPushButton(
            self.scrollAreaWidgetContents,
            clicked=lambda: self.click('ADS.DE', MainInterface))
        self.ADS.setMinimumSize(QtCore.QSize(0, 50))
        self.ADS.setStyleSheet("\n" + stock_btn_style)
        self.ADS.setObjectName("ADS")
        self.verticalLayout.addWidget(self.ADS)

        self.AMZN = QtWidgets.QPushButton(
            self.scrollAreaWidgetContents,
            clicked=lambda: self.click('AMZN', MainInterface))
        self.AMZN.setMinimumSize(QtCore.QSize(0, 50))
        self.AMZN.setStyleSheet("\n" + stock_btn_style)
        self.AMZN.setObjectName("AMZN")
        self.verticalLayout.addWidget(self.AMZN)

        self.BMW = QtWidgets.QPushButton(
            self.scrollAreaWidgetContents,
            clicked=lambda: self.click('BMW.DE', MainInterface))
        self.BMW.setMinimumSize(QtCore.QSize(0, 50))
        self.BMW.setStyleSheet("\n" + stock_btn_style)
        self.BMW.setObjectName("BMW")
        self.verticalLayout.addWidget(self.BMW)

        self.CSCO = QtWidgets.QPushButton(
            self.scrollAreaWidgetContents,
            clicked=lambda: self.click('CSCO', MainInterface))
        self.CSCO.setMinimumSize(QtCore.QSize(0, 50))
        self.CSCO.setStyleSheet("\n" + stock_btn_style)
        self.CSCO.setObjectName("CSCO")
        self.verticalLayout.addWidget(self.CSCO)

        self.DPZ = QtWidgets.QPushButton(
            self.scrollAreaWidgetContents,
            clicked=lambda: self.click('DPZ', MainInterface))
        self.DPZ.setMinimumSize(QtCore.QSize(0, 50))
        self.DPZ.setStyleSheet("\n" + stock_btn_style)
        self.DPZ.setObjectName("DPZ")
        self.verticalLayout.addWidget(self.DPZ)

        self.EBAY = QtWidgets.QPushButton(
            self.scrollAreaWidgetContents,
            clicked=lambda: self.click('EBAY', MainInterface))
        self.EBAY.setMinimumSize(QtCore.QSize(0, 50))
        self.EBAY.setStyleSheet("\n" + stock_btn_style)
        self.EBAY.setObjectName("EBAY")
        self.verticalLayout.addWidget(self.EBAY)

        self.GOOGL = QtWidgets.QPushButton(
            self.scrollAreaWidgetContents,
            clicked=lambda: self.click('GOOGL', MainInterface))
        self.GOOGL.setMinimumSize(QtCore.QSize(0, 50))
        self.GOOGL.setStyleSheet("\n" + stock_btn_style)
        self.GOOGL.setObjectName("GOOGL")
        self.verticalLayout.addWidget(self.GOOGL)

        self.HYMTF = QtWidgets.QPushButton(
            self.scrollAreaWidgetContents,
            clicked=lambda: self.click('HYMTF', MainInterface))
        self.HYMTF.setMinimumSize(QtCore.QSize(0, 50))
        self.HYMTF.setStyleSheet("\n" + stock_btn_style)
        self.HYMTF.setObjectName("HYMTF")
        self.verticalLayout.addWidget(self.HYMTF)

        self.IBM = QtWidgets.QPushButton(
            self.scrollAreaWidgetContents,
            clicked=lambda: self.click('IBM', MainInterface))
        self.IBM.setMinimumSize(QtCore.QSize(0, 50))
        self.IBM.setStyleSheet("\n" + stock_btn_style)
        self.IBM.setObjectName("IBM")
        self.verticalLayout.addWidget(self.IBM)

        self.JNJ = QtWidgets.QPushButton(
            self.scrollAreaWidgetContents,
            clicked=lambda: self.click('JNJ', MainInterface))
        self.JNJ.setMinimumSize(QtCore.QSize(0, 50))
        self.JNJ.setStyleSheet("\n" + stock_btn_style)
        self.JNJ.setObjectName("JNJ")
        self.verticalLayout.addWidget(self.JNJ)

        self.JPM = QtWidgets.QPushButton(
            self.scrollAreaWidgetContents,
            clicked=lambda: self.click('JPM', MainInterface))
        self.JPM.setMinimumSize(QtCore.QSize(0, 50))
        self.JPM.setStyleSheet("\n" + stock_btn_style)
        self.JPM.setObjectName("JPM")
        self.verticalLayout.addWidget(self.JPM)

        self.MBG = QtWidgets.QPushButton(
            self.scrollAreaWidgetContents,
            clicked=lambda: self.click('MBG.DE', MainInterface))
        self.MBG.setMinimumSize(QtCore.QSize(0, 50))
        self.MBG.setStyleSheet("\n" + stock_btn_style)
        self.MBG.setObjectName("MBG")
        self.verticalLayout.addWidget(self.MBG)

        self.MCD = QtWidgets.QPushButton(
            self.scrollAreaWidgetContents,
            clicked=lambda: self.click('MCD', MainInterface))
        self.MCD.setMinimumSize(QtCore.QSize(0, 50))
        self.MCD.setStyleSheet("\n" + stock_btn_style)
        self.MCD.setObjectName("MCD")
        self.verticalLayout.addWidget(self.MCD)

        self.META = QtWidgets.QPushButton(
            self.scrollAreaWidgetContents,
            clicked=lambda: self.click('META', MainInterface))
        self.META.setMinimumSize(QtCore.QSize(0, 50))
        self.META.setStyleSheet("\n" + stock_btn_style)
        self.META.setObjectName("META")
        self.verticalLayout.addWidget(self.META)

        self.MSFT = QtWidgets.QPushButton(
            self.scrollAreaWidgetContents,
            clicked=lambda: self.click('MSFT', MainInterface))
        self.MSFT.setMinimumSize(QtCore.QSize(0, 50))
        self.MSFT.setStyleSheet("\n" + stock_btn_style)
        self.MSFT.setObjectName("MSFT")
        self.verticalLayout.addWidget(self.MSFT)

        self.NFLX = QtWidgets.QPushButton(
            self.scrollAreaWidgetContents,
            clicked=lambda: self.click('NFLX', MainInterface))
        self.NFLX.setMinimumSize(QtCore.QSize(0, 50))
        self.NFLX.setStyleSheet("\n" + stock_btn_style)
        self.NFLX.setObjectName("NFLX")
        self.verticalLayout.addWidget(self.NFLX)

        self.NVDA = QtWidgets.QPushButton(
            self.scrollAreaWidgetContents,
            clicked=lambda: self.click('NVDA', MainInterface))
        self.NVDA.setMinimumSize(QtCore.QSize(0, 50))
        self.NVDA.setStyleSheet("\n" + stock_btn_style)
        self.NVDA.setObjectName("NVDA")
        self.verticalLayout.addWidget(self.NVDA)

        self.ORCL = QtWidgets.QPushButton(
            self.scrollAreaWidgetContents,
            clicked=lambda: self.click('ORCL', MainInterface))
        self.ORCL.setMinimumSize(QtCore.QSize(0, 50))
        self.ORCL.setStyleSheet("\n" + stock_btn_style)
        self.ORCL.setObjectName("ORCL")
        self.verticalLayout.addWidget(self.ORCL)

        self.PUM = QtWidgets.QPushButton(
            self.scrollAreaWidgetContents,
            clicked=lambda: self.click('PUM.DE', MainInterface))
        self.PUM.setMinimumSize(QtCore.QSize(0, 50))
        self.PUM.setStyleSheet("\n" + stock_btn_style)
        self.PUM.setObjectName("PUM")
        self.verticalLayout.addWidget(self.PUM)

        self.PYPL = QtWidgets.QPushButton(
            self.scrollAreaWidgetContents,
            clicked=lambda: self.click('PYPL', MainInterface))
        self.PYPL.setMinimumSize(QtCore.QSize(0, 50))
        self.PYPL.setStyleSheet("\n" + stock_btn_style)
        self.PYPL.setObjectName("PYPL")
        self.verticalLayout.addWidget(self.PYPL)

        self.SBUX = QtWidgets.QPushButton(
            self.scrollAreaWidgetContents,
            clicked=lambda: self.click('SBUX', MainInterface))
        self.SBUX.setMinimumSize(QtCore.QSize(0, 50))
        self.SBUX.setStyleSheet("\n" + stock_btn_style)
        self.SBUX.setObjectName("SBUX")
        self.verticalLayout.addWidget(self.SBUX)

        self.TATAMOTORS = QtWidgets.QPushButton(
            self.scrollAreaWidgetContents,
            clicked=lambda: self.click('TATAMOTORS.NS', MainInterface))
        self.TATAMOTORS.setMinimumSize(QtCore.QSize(0, 50))
        self.TATAMOTORS.setStyleSheet("\n" + stock_btn_style)
        self.TATAMOTORS.setObjectName("TATAMOTORS")
        self.verticalLayout.addWidget(self.TATAMOTORS)

        self.TM = QtWidgets.QPushButton(
            self.scrollAreaWidgetContents,
            clicked=lambda: self.click('TM', MainInterface))
        self.TM.setMinimumSize(QtCore.QSize(0, 50))
        self.TM.setStyleSheet("\n" + stock_btn_style)
        self.verticalLayout.addWidget(self.TM)

        self.TSLA = QtWidgets.QPushButton(
            self.scrollAreaWidgetContents,
            clicked=lambda: self.click('TSLA', MainInterface))
        self.TSLA.setMinimumSize(QtCore.QSize(0, 50))
        self.TSLA.setStyleSheet("\n" + stock_btn_style)
        self.TSLA.setObjectName("TSLA")
        self.verticalLayout.addWidget(self.TSLA)

        self.TWTR = QtWidgets.QPushButton(
            self.scrollAreaWidgetContents,
            clicked=lambda: self.click('TWTR', MainInterface))
        self.TWTR.setMinimumSize(QtCore.QSize(0, 50))
        self.TWTR.setStyleSheet("\n" + stock_btn_style)
        self.TWTR.setObjectName("TWTR")
        self.verticalLayout.addWidget(self.TWTR)

        self.UBER = QtWidgets.QPushButton(
            self.scrollAreaWidgetContents,
            clicked=lambda: self.click('UBER', MainInterface))
        self.UBER.setMinimumSize(QtCore.QSize(0, 50))
        self.UBER.setStyleSheet("\n" + stock_btn_style)
        self.UBER.setObjectName("UBER")
        self.verticalLayout.addWidget(self.UBER)

        self.WBD = QtWidgets.QPushButton(
            self.scrollAreaWidgetContents,
            clicked=lambda: self.click('WBD', MainInterface))
        self.WBD.setMinimumSize(QtCore.QSize(0, 50))
        self.WBD.setStyleSheet("background-color: rgb(18, 18, 18);\n"
                               "font: 12pt \"MS Shell Dlg 2\";\n"
                               "color:rgb(0,255,0);")
        self.WBD.setObjectName("WBD")
        self.verticalLayout.addWidget(self.WBD)

        self.scrollArea.setWidget(self.scrollAreaWidgetContents)

        # Labels
        self.label = QtWidgets.QLabel(self.centralwidget)
        self.label.setGeometry(QtCore.QRect(230, 120, 111, 31))
        self.label.setStyleSheet("color: rgb(0, 223, 223);\n"
                                 "background-color: rgb(0, 0, 0);\n"
                                 "font: 75 18pt \"MS Shell Dlg 2\";\n")
        self.label.setObjectName("label")

        info_label_style = ("color: rgb(0, 255, 0);\n"
                            "font: 22pt \"MS Shell Dlg 2\";\n"
                            "background-color: rgba(141, 141, 141, 100);\n"
                            "border-radius: 10px")
        info_val_style = ("color: rgb(0, 255, 0);\n"
                          "font: 16pt \"MS Shell Dlg 2\";\n"
                          "background-color: rgba(141, 141, 141, 100);\n"
                          "border-radius: 10px")

        self.Net_worth_lab = QtWidgets.QLabel(self.centralwidget)
        self.Net_worth_lab.setGeometry(QtCore.QRect(580, 200, 191, 71))
        self.Net_worth_lab.setStyleSheet(info_label_style)
        self.Net_worth_lab.setObjectName("Net_worth_lab")

        self.Net_worth = QtWidgets.QLabel(self.centralwidget)
        self.Net_worth.setGeometry(QtCore.QRect(580, 280, 191, 71))
        self.Net_worth.setStyleSheet(info_val_style)
        self.Net_worth.setAlignment(QtCore.Qt.AlignCenter)
        self.Net_worth.setText("")
        self.Net_worth.setObjectName("Net_worth")

        self.Invested_lab = QtWidgets.QLabel(self.centralwidget)
        self.Invested_lab.setGeometry(QtCore.QRect(780, 200, 191, 71))
        self.Invested_lab.setStyleSheet(info_label_style)
        self.Invested_lab.setObjectName("Invested_lab")

        self.invested = QtWidgets.QLabel(self.centralwidget)
        self.invested.setGeometry(QtCore.QRect(780, 280, 191, 71))
        self.invested.setStyleSheet(info_val_style)
        self.invested.setAlignment(QtCore.Qt.AlignCenter)
        self.invested.setText("")
        self.invested.setObjectName("invested")

        self.growth_lab = QtWidgets.QLabel(self.centralwidget)
        self.growth_lab.setGeometry(QtCore.QRect(1180, 200, 191, 71))
        self.growth_lab.setStyleSheet(info_label_style)
        self.growth_lab.setObjectName("growth_lab")

        self.Bank_lab = QtWidgets.QLabel(self.centralwidget)
        self.Bank_lab.setGeometry(QtCore.QRect(1380, 200, 221, 71))
        self.Bank_lab.setStyleSheet(info_label_style)
        self.Bank_lab.setObjectName("Bank_lab")

        self.current_lab = QtWidgets.QLabel(self.centralwidget)
        self.current_lab.setGeometry(QtCore.QRect(980, 200, 191, 71))
        self.current_lab.setStyleSheet(info_label_style)
        self.current_lab.setObjectName("current_lab")

        self.current = QtWidgets.QLabel(self.centralwidget)
        self.current.setGeometry(QtCore.QRect(980, 280, 191, 71))
        self.current.setStyleSheet(info_val_style)
        self.current.setAlignment(QtCore.Qt.AlignCenter)
        self.current.setText("")
        self.current.setObjectName("current")

        self.bank = QtWidgets.QLabel(self.centralwidget)
        self.bank.setGeometry(QtCore.QRect(1380, 280, 221, 71))
        self.bank.setStyleSheet(info_val_style)
        self.bank.setAlignment(QtCore.Qt.AlignCenter)
        self.bank.setText("")
        self.bank.setObjectName("bank")

        self.growth = QtWidgets.QLabel(self.centralwidget)
        self.growth.setGeometry(QtCore.QRect(1180, 280, 191, 71))
        self.growth.setStyleSheet(info_val_style)
        self.growth.setAlignment(QtCore.Qt.AlignCenter)
        self.growth.setText("")
        self.growth.setObjectName("growth")

        self.Stocks_owned_lab = QtWidgets.QLabel(self.centralwidget)
        self.Stocks_owned_lab.setGeometry(QtCore.QRect(620, 430, 301, 71))
        self.Stocks_owned_lab.setStyleSheet(info_label_style)
        self.Stocks_owned_lab.setObjectName("Stocks_owned_lab")

        self.Net_worth_3 = QtWidgets.QLabel(self.centralwidget)
        self.Net_worth_3.setGeometry(QtCore.QRect(580, 510, 391, 281))
        self.Net_worth_3.setStyleSheet("color: rgb(0, 255, 0);\n"
                                       "font: 22pt \"MS Shell Dlg 2\";\n"
                                       "background-color: rgba(141, 141, 141, 100);\n"
                                       "border-radius: 10px")
        self.Net_worth_3.setText("")
        self.Net_worth_3.setObjectName("Net_worth_3")

        self.Profile = QtWidgets.QPushButton(self.centralwidget)
        self.Profile.setGeometry(QtCore.QRect(1520, 30, 61, 81))
        self.Profile.setMouseTracking(True)
        self.Profile.setStyleSheet("color: rgb(0, 255, 255);\n"
                                   "background-color: rgba(255, 255, 255, 0);\n"
                                   "font: 14pt \"MS Shell Dlg 2\";")
        self.Profile.setText("")
        self.Profile.setObjectName("Profile")

        self.Prof_pic = QtWidgets.QLabel(self.centralwidget)
        self.Prof_pic.setGeometry(QtCore.QRect(1490, 10, 111, 101))
        self.Prof_pic.setText("")
        self.Prof_pic.setPixmap(QtGui.QPixmap("profile_bg.webp"))
        self.Prof_pic.setScaledContents(True)
        self.Prof_pic.setObjectName("Prof_pic")

        self.label_2 = QtWidgets.QLabel(self.centralwidget)
        self.label_2.setGeometry(QtCore.QRect(1520, 90, 61, 16))
        self.label_2.setStyleSheet("color: rgb(255, 255, 255);\n"
                                   "font: 11pt \"MS Shell Dlg 2\";")
        self.label_2.setObjectName("label_2")

        self.Prof_pic.raise_()
        self.scrollArea.raise_()
        self.label.raise_()
        self.Net_worth_lab.raise_()
        self.Net_worth.raise_()
        self.Invested_lab.raise_()
        self.invested.raise_()
        self.growth_lab.raise_()
        self.Bank_lab.raise_()
        self.current_lab.raise_()
        self.current.raise_()
        self.bank.raise_()
        self.growth.raise_()
        self.Stocks_owned_lab.raise_()
        self.Net_worth_3.raise_()
        self.label_2.raise_()
        self.Profile.raise_()

        MainInterface.setCentralWidget(self.centralwidget)
        self.menubar = QtWidgets.QMenuBar(MainInterface)
        self.menubar.setGeometry(QtCore.QRect(0, 0, 1648, 26))
        self.menubar.setObjectName("menubar")
        MainInterface.setMenuBar(self.menubar)
        self.statusbar = QtWidgets.QStatusBar(MainInterface)
        self.statusbar.setObjectName("statusbar")
        MainInterface.setStatusBar(self.statusbar)
        self.retranslateUi(MainInterface)
        QtCore.QMetaObject.connectSlotsByName(MainInterface)

    def retranslateUi(self, MainInterface):
        _translate = QtCore.QCoreApplication.translate
        MainInterface.setWindowTitle(_translate("MainInterface", "MainWindow"))

        file = open('user_data.txt', 'r')
        user = file.read()
        file.close()

        cur.execute('select balance from bank_account where username="{}"'.format(user))
        for i in cur:
            self.bank.setText(_translate("MainInterface", '₹' + str(i[0])))

        self.AAPL.setText(_translate("MainInterface", "Apple Inc(AAPL)"))
        self.ADBE.setText(_translate("MainInterface", "Adobe Inc(ADBE)"))
        self.ADS.setText(_translate("MainInterface", "Adidas AG(ADS.DE)"))
        self.AMZN.setText(_translate("MainInterface", " Amazon.com Inc(AMZN)"))
        self.BMW.setText(_translate("MainInterface", "Bayerishce Motoren Werke AG(BMW.DE)"))
        self.CSCO.setText(_translate("MainInterface", "Cisco Systems Inc(CSCO)"))
        self.DPZ.setText(_translate("MainInterface", "Domino\'s Pizza Inc(DPZ)"))
        self.EBAY.setText(_translate("MainInterface", " Ebay Inc(EBAY)"))
        self.GOOGL.setText(_translate("MainInterface", " Google LLC(GOOGL)"))
        self.HYMTF.setText(_translate("MainInterface", "Hyundai Motor Company(HYMTF)"))
        self.IBM.setText(_translate("MainInterface", "IBM Corporation(IBM)"))
        self.JNJ.setText(_translate("MainInterface", "Johnson & Johnson(JNJ)"))
        self.JPM.setText(_translate("MainInterface", "JPMorgan Chase & Co(JPM)"))
        self.MBG.setText(_translate("MainInterface", "Mercedes-Benz AG(MBG.DE)"))
        self.MCD.setText(_translate("MainInterface", "McDonald\'s Corporation(MCD)"))
        self.META.setText(_translate("MainInterface", " Meta Inc(META)"))
        self.MSFT.setText(_translate("MainInterface", "Microsoft Corporation(MSFT)"))
        self.NFLX.setText(_translate("MainInterface", "Netflix Inc(NFLX)"))
        self.NVDA.setText(_translate("MainInterface", "Nvidia Corporation(NVDA)"))
        self.ORCL.setText(_translate("MainInterface", " Oracle Corporations(ORCL)"))
        self.PUM.setText(_translate("MainInterface", "Puma SE(PUM.DE)"))
        self.PYPL.setText(_translate("MainInterface", "PayPal Holdings Inc(PYPL)"))
        self.SBUX.setText(_translate("MainInterface", "Starbucks Corporation(SBUX)"))
        self.TATAMOTORS.setText(_translate("MainInterface", "Tata Motors Limited(TATAMOTORS.NS)"))
        self.TM.setText(_translate("MainInterface", "Toyota Motor Corporation(TM)"))
        self.TSLA.setText(_translate("MainInterface", "Tesla Inc(TSLA)"))
        self.TWTR.setText(_translate("MainInterface", "Twitter Inc(TWTR)"))
        self.UBER.setText(_translate("MainInterface", "Uber Technologies Inc(UBER)"))
        self.WBD.setText(_translate("MainInterface", "Warner Bros. Entertainment Inc(WBD)"))
        self.label.setText(_translate("MainInterface", "STOCKS"))
        self.Net_worth_lab.setText(_translate("MainInterface", " Net Worth"))
        self.Invested_lab.setText(_translate("MainInterface", " Invested"))
        self.growth_lab.setText(_translate("MainInterface", " Growth "))
        self.Bank_lab.setText(_translate("MainInterface", "Bank Balance"))
        self.current_lab.setText(_translate("MainInterface", " Current"))
        self.Stocks_owned_lab.setText(_translate("MainInterface", " STOCKS OWNED"))
        self.label_2.setText(_translate("MainInterface", "Profile"))

    def click(self, ticker, MainInterface):
        with open('stock.txt', 'w+') as file:
            file.write(ticker)
        self.window = QtWidgets.QMainWindow()
        self.ui = Ui_Stockwindow()
        self.ui.setupUi(self.window)
        self.window.show()
        MainInterface.close()


# ─────────────────────────────────────────────
# STOCK PAGE
# ─────────────────────────────────────────────

class Ui_Stockwindow(object):

    def setupUi(self, Stockwindow):
        Stockwindow.setObjectName("Stockwindow")
        Stockwindow.resize(1349, 600)
        Stockwindow.setStyleSheet("background-color: rgb(0, 0, 0);")
        self.centralwidget = QtWidgets.QWidget(Stockwindow)
        self.centralwidget.setObjectName("centralwidget")

        self.back = QtWidgets.QPushButton(
            self.centralwidget, clicked=lambda: self.back_to_main(Stockwindow))
        self.back.setGeometry(QtCore.QRect(10, 30, 70, 23))
        self.back.setStyleSheet("color: rgb(255, 112, 69);\n"
                                "font: 14pt \"MS Shell Dlg 2\";")
        self.back.setObjectName("confirm_stock_sell")

        self.tick_lab = QtWidgets.QLabel(self.centralwidget)
        self.tick_lab.setGeometry(QtCore.QRect(90, 70, 550, 51))
        self.tick_lab.setStyleSheet("font: 24pt \"MS Shell Dlg 2\";\n"
                                    "color: rgb(255, 255, 255);")
        self.tick_lab.setText("")
        self.tick_lab.setObjectName("tick_lab")

        self.cmpny_lab = QtWidgets.QLabel(self.centralwidget)
        self.cmpny_lab.setGeometry(QtCore.QRect(90, 130, 231, 31))
        self.cmpny_lab.setStyleSheet("font: 14pt \"MS Shell Dlg 2\";\n"
                                     "color: rgb(255, 255, 255);\n")
        self.cmpny_lab.setText("")
        self.cmpny_lab.setObjectName("cmpny_lab")

        self.stckp = QtWidgets.QLabel(self.centralwidget)
        self.stckp.setGeometry(QtCore.QRect(90, 170, 121, 51))
        self.stckp.setStyleSheet("font: 24pt \"MS Shell Dlg 2\";\n"
                                 "color: rgb(255, 255, 255);\n")
        self.stckp.setText("")
        self.stckp.setObjectName("stckp")

        self.currency = QtWidgets.QLabel(self.centralwidget)
        self.currency.setGeometry(QtCore.QRect(90, 230, 47, 21))
        self.currency.setStyleSheet("color: rgb(141, 141, 141);\n"
                                    "font: 12pt \"MS Shell Dlg 2\";")
        self.currency.setObjectName("currency")

        self.Text_stocks_owned = QtWidgets.QLabel(self.centralwidget)
        self.Text_stocks_owned.setGeometry(QtCore.QRect(90, 310, 151, 31))
        self.Text_stocks_owned.setStyleSheet("color: rgb(255, 255, 255);\n"
                                             "font: 14pt \"MS Shell Dlg 2\";")
        self.Text_stocks_owned.setObjectName("Text_stocks_owned")

        self.Text_originalstockvalue = QtWidgets.QLabel(self.centralwidget)
        self.Text_originalstockvalue.setGeometry(QtCore.QRect(86, 370, 161, 31))
        self.Text_originalstockvalue.setStyleSheet("color: rgb(255, 255, 255);\n"
                                                   "font: 14pt \"MS Shell Dlg 2\";")
        self.Text_originalstockvalue.setObjectName("Text_originalstockvalue")

        self.Text_currentstockvalue = QtWidgets.QLabel(self.centralwidget)
        self.Text_currentstockvalue.setGeometry(QtCore.QRect(90, 430, 161, 31))
        self.Text_currentstockvalue.setStyleSheet("color: rgb(255, 255, 255);\n"
                                                  "font: 14pt \"MS Shell Dlg 2\";")
        self.Text_currentstockvalue.setObjectName("Text_currentstockvalue")

        self.number_stocks = QtWidgets.QLabel(self.centralwidget)
        self.number_stocks.setGeometry(QtCore.QRect(270, 310, 171, 31))
        self.number_stocks.setText("")
        self.number_stocks.setStyleSheet("color: rgb(255, 255, 255);\n"
                                         "font: 14pt \"MS Shell Dlg 2\";")
        self.number_stocks.setObjectName("number_stocks")

        self.Original_value = QtWidgets.QLabel(self.centralwidget)
        self.Original_value.setGeometry(QtCore.QRect(270, 370, 171, 31))
        self.Original_value.setText("")
        self.Original_value.setStyleSheet("color: rgb(255, 255, 255);\n"
                                          "font: 14pt \"MS Shell Dlg 2\";")
        self.Original_value.setObjectName("Original_value")

        self.Current_value = QtWidgets.QLabel(self.centralwidget)
        self.Current_value.setGeometry(QtCore.QRect(270, 430, 171, 31))
        self.Current_value.setText("")
        self.Current_value.setStyleSheet("color: rgb(255, 255, 255);\n"
                                         "font: 14pt \"MS Shell Dlg 2\";")
        self.Current_value.setObjectName("Current_value")

        self.Text_currentstockvalue_2 = QtWidgets.QLabel(self.centralwidget)
        self.Text_currentstockvalue_2.setGeometry(QtCore.QRect(90, 490, 161, 31))
        self.Text_currentstockvalue_2.setStyleSheet("color: rgb(255, 255, 255);\n"
                                                    "font: 14pt \"MS Shell Dlg 2\";")
        self.Text_currentstockvalue_2.setObjectName("Text_currentstockvalue_2")

        self.Growth = QtWidgets.QLabel(self.centralwidget)
        self.Growth.setGeometry(QtCore.QRect(270, 490, 171, 31))
        self.Growth.setText("")
        self.Growth.setStyleSheet("color: rgb(255, 255, 255);\n"
                                  "font: 14pt \"MS Shell Dlg 2\";")
        self.Growth.setObjectName("Growth")

        self.text_buyshares = QtWidgets.QLabel(self.centralwidget)
        self.text_buyshares.setGeometry(QtCore.QRect(600, 300, 60, 31))
        self.text_buyshares.setStyleSheet("BORDER-RADIUS: 10PX;\n"
                                          "color: rgb(255, 255, 255);\n"
                                          "font: 18pt \"MS Shell Dlg 2\";\n"
                                          "background-color: rgb(36,36,36);\n")
        self.text_buyshares.setObjectName("text_buyshares")

        self.label = QtWidgets.QLabel(self.centralwidget)
        self.label.setGeometry(QtCore.QRect(760, 350, 151, 21))
        self.label.setStyleSheet("color: rgb(255, 255, 255);\n"
                                 "font: 12pt \"MS Shell Dlg 2\";")
        self.label.setObjectName("label")

        self.numb_buy_text = QtWidgets.QLabel(self.centralwidget)
        self.numb_buy_text.setGeometry(QtCore.QRect(600, 350, 141, 21))
        self.numb_buy_text.setStyleSheet("color: rgb(255, 255, 255);\n"
                                         "font: 12pt \"MS Shell Dlg 2\";")
        self.numb_buy_text.setObjectName("numb_buy_text")

        self.numstocks_buy = QtWidgets.QLineEdit(self.centralwidget)
        self.numstocks_buy.setGeometry(QtCore.QRect(590, 370, 151, 31))
        self.numstocks_buy.setStyleSheet("border-radius: 15px;\n"
                                         "font: 12pt \"MS Shell Dlg 2\";\n"
                                         "color: rgb(255, 255, 255);\n"
                                         "border-color: rgb(0, 0, 0);")
        self.numstocks_buy.setObjectName("numstocks_buy")

        self.amount_buy = QtWidgets.QLabel(self.centralwidget)
        self.amount_buy.setGeometry(QtCore.QRect(760, 370, 211, 31))
        self.amount_buy.setStyleSheet("color: rgb(255, 255, 255);\n"
                                      "font: 12pt \"MS Shell Dlg 2\";")
        self.amount_buy.setText("")
        self.amount_buy.setObjectName("amount_buy")

        self.text_sellshares = QtWidgets.QLabel(self.centralwidget)
        self.text_sellshares.setGeometry(QtCore.QRect(990, 300, 151, 31))
        self.text_sellshares.setStyleSheet("color: rgb(255, 255, 255);\n"
                                           "font: 14pt \"MS Shell Dlg 2\";")
        self.text_sellshares.setObjectName("text_sellshares")

        self.label_3 = QtWidgets.QLabel(self.centralwidget)
        self.label_3.setGeometry(QtCore.QRect(990, 350, 141, 21))
        self.label_3.setStyleSheet("color: rgb(255, 255, 255);\n"
                                   "font: 12pt \"MS Shell Dlg 2\";")
        self.label_3.setObjectName("label_3")

        self.confirm_stock_buy = QtWidgets.QPushButton(
            self.centralwidget, clicked=lambda: self.buy_confirm(Stockwindow))
        self.confirm_stock_buy.setGeometry(QtCore.QRect(580, 420, 75, 23))
        self.confirm_stock_buy.setStyleSheet("color: rgb(255, 255, 255);\n"
                                             "font: 14pt \"MS Shell Dlg 2\";")
        self.confirm_stock_buy.setObjectName("confirm_stock_buy")

        self.numstocks_sell = QtWidgets.QLineEdit(self.centralwidget)
        self.numstocks_sell.setGeometry(QtCore.QRect(980, 370, 151, 31))
        self.numstocks_sell.setStyleSheet("border-radius: 15px;\n"
                                          "font: 12pt \"MS Shell Dlg 2\";\n"
                                          "color: rgb(255, 255, 255);\n"
                                          "border-color: rgb(255, 255, 255);")
        self.numstocks_sell.setObjectName("numstocks_sell")

        self.label_4 = QtWidgets.QLabel(self.centralwidget)
        self.label_4.setGeometry(QtCore.QRect(1150, 350, 151, 21))
        self.label_4.setStyleSheet("color: rgb(255, 255, 255);\n"
                                   "font: 12pt \"MS Shell Dlg 2\";")
        self.label_4.setObjectName("label_4")

        self.amount_sell = QtWidgets.QLabel(self.centralwidget)
        self.amount_sell.setGeometry(QtCore.QRect(1150, 370, 191, 31))
        self.amount_sell.setStyleSheet("color: rgb(255, 255, 255);\n"
                                       "font: 12pt \"MS Shell Dlg 2\";")
        self.amount_sell.setText("")
        self.amount_sell.setObjectName("amount_sell")

        self.confirm_stock_sell = QtWidgets.QPushButton(
            self.centralwidget, clicked=lambda: self.sell_confirm(Stockwindow))
        self.confirm_stock_sell.setGeometry(QtCore.QRect(960, 420, 75, 23))
        self.confirm_stock_sell.setStyleSheet("color: rgb(255, 255, 255);\n"
                                              "font: 14pt \"MS Shell Dlg 2\";")
        self.confirm_stock_sell.setObjectName("confirm_stock_sell")

        self.buy_final = QtWidgets.QPushButton(
            self.centralwidget, clicked=lambda: self.buy(Stockwindow))
        self.buy_final.setGeometry(QtCore.QRect(710, 470, 75, 25))
        self.buy_final.setStyleSheet("BORDER-RADIUS: 10PX;\n"
                                     "color: rgb(0, 255, 0);\n"
                                     "font: 14pt \"MS Shell Dlg 2\";\n"
                                     "background-color: rgb(36,36,36);\n")
        self.buy_final.setObjectName("buy_final")

        self.sell_final = QtWidgets.QPushButton(
            self.centralwidget, clicked=lambda: self.sell(Stockwindow))
        self.sell_final.setGeometry(QtCore.QRect(1100, 470, 75, 23))
        self.sell_final.setStyleSheet("BORDER-RADIUS: 10PX;\n"
                                      "color: rgb(0, 255, 0);\n"
                                      "font: 14pt \"MS Shell Dlg 2\";\n"
                                      "background-color: rgb(36,36,36);\n")
        self.sell_final.setObjectName("sell_final")

        self.amount_buy_inr = QtWidgets.QLabel(self.centralwidget)
        self.amount_buy_inr.setGeometry(QtCore.QRect(760, 400, 211, 31))
        self.amount_buy_inr.setStyleSheet("color: rgb(255, 255, 255);\n"
                                          "font: 12pt \"MS Shell Dlg 2\";")
        self.amount_buy_inr.setText("inr")
        self.amount_buy_inr.setObjectName("amount_buy_inr")

        self.amount_sell_inr = QtWidgets.QLabel(self.centralwidget)
        self.amount_sell_inr.setGeometry(QtCore.QRect(1150, 400, 191, 31))
        self.amount_sell_inr.setStyleSheet("color: rgb(255, 255, 255);\n"
                                           "font: 12pt \"MS Shell Dlg 2\";")
        self.amount_sell_inr.setText("")
        self.amount_sell_inr.setObjectName("amount_sell_inr")

        self.show_graph = QtWidgets.QPushButton(
            self.centralwidget, clicked=lambda: self.graph(Stockwindow))
        self.show_graph.setGeometry(QtCore.QRect(900, 200, 140, 50))
        self.show_graph.setStyleSheet("color: rgb(255, 255, 255);\n"
                                      "font: 14pt \"MS Shell Dlg 2\";")
        self.show_graph.setObjectName("show_graph")

        Stockwindow.setCentralWidget(self.centralwidget)
        self.menubar = QtWidgets.QMenuBar(Stockwindow)
        self.menubar.setGeometry(QtCore.QRect(0, 0, 1349, 21))
        self.menubar.setObjectName("menubar")
        Stockwindow.setMenuBar(self.menubar)
        self.statusbar = QtWidgets.QStatusBar(Stockwindow)
        self.statusbar.setObjectName("statusbar")
        Stockwindow.setStatusBar(self.statusbar)
        self.retranslateUi(Stockwindow)
        QtCore.QMetaObject.connectSlotsByName(Stockwindow)

    def retranslateUi(self, Stockwindow):
        with open('stock.txt', 'r+') as file:
            ticker = file.read()
        with open('user_data.txt', 'r+') as f:
            username = f.read()

        Ticker_ = ''
        for i in ticker:
            if i == '.':
                break
            Ticker_ = Ticker_ + i

        _translate = QtCore.QCoreApplication.translate
        Stockwindow.setWindowTitle(_translate("Stockwindow", "MainWindow"))

        cur.execute('select * from stockmarket_data where tickers="{}"'.format(ticker))
        d = yf.Ticker(ticker)
        tod = date.today()
        yest = tod - timedelta(days=1)
        sp = d.info['currentPrice']

        for i in cur:
            self.cmpny_lab.setText(_translate("Stockwindow", i[0]))
            self.tick_lab.setText(_translate("Stockwindow", i[1]))
            self.stckp.setText(_translate("Stockwindow", str(sp)))

        cur.execute('select ({}) from stocks_owned where username="{}"'.format(
            Ticker_, username))
        numb_stocks = 0
        og_price = 0
        a = cur.fetchall()

        if a == [(None,)]:
            pass
        elif a != [(None,)]:
            numb_stocks = float(a[0][0])

        cur.execute('select ({}) from original_stocks where username="{}"'.format(
            Ticker_, username))
        a = cur.fetchall()

        if a == [(None,)]:
            pass
        elif a != [(None,)]:
            og_price = float(a[0][0])

        self.number_stocks.setText(_translate("Stockwindow", str(round(numb_stocks, 2))))
        self.Original_value.setText(_translate("Stockwindow", str(round(og_price, 2))))
        self.Current_value.setText(_translate("Stockwindow", str(round(numb_stocks * sp, 2))))

        growthh = -og_price + numb_stocks * (sp)

        if growthh > 0:
            self.Growth = QtWidgets.QLabel(self.centralwidget)
            self.Growth.setGeometry(QtCore.QRect(270, 490, 171, 31))
            self.Growth.setStyleSheet("color: rgb(85, 255, 0);\n"
                                      "font: 14pt \"MS Shell Dlg 2\";")
            self.Growth.setObjectName("Growth")
        elif growthh < 0:
            self.Growth = QtWidgets.QLabel(self.centralwidget)
            self.Growth.setGeometry(QtCore.QRect(270, 490, 171, 31))
            self.Growth.setStyleSheet("color: rgb(255, 0, 0);\n"
                                      "font: 14pt \"MS Shell Dlg 2\";")
            self.Growth.setObjectName("Growth")

        self.Growth.setText(_translate("Stockwindow", str(round(growthh, 2))))
        self.currency.setText(_translate("MainWindow", d.info['currency']))
        self.Text_stocks_owned.setText(_translate("Stockwindow", "Stocks owned:"))
        self.Text_originalstockvalue.setText(_translate("Stockwindow", "Original value:"))
        self.Text_currentstockvalue.setText(_translate("Stockwindow", "Current value:"))
        self.Text_currentstockvalue_2.setText(_translate("Stockwindow", "Growth:"))
        self.text_buyshares.setText(_translate("Stockwindow", "BUY"))
        self.label.setText(_translate("Stockwindow", "Value of total stocks"))
        self.numb_buy_text.setText(_translate("Stockwindow", "Number of stocks"))
        self.text_sellshares.setText(_translate("Stockwindow", " SELL"))
        self.label_3.setText(_translate("Stockwindow", "Number of stocks"))
        self.confirm_stock_buy.setText(_translate("Stockwindow", "check"))
        self.label_4.setText(_translate("Stockwindow", "Value of total stocks"))
        self.confirm_stock_sell.setText(_translate("Stockwindow", "check"))
        self.buy_final.setText(_translate("Stockwindow", "BUY"))
        self.sell_final.setText(_translate("Stockwindow", "SELL"))
        self.show_graph.setText(_translate("Stockwindow", "Show Graph"))
        self.back.setText(_translate("Stockwindow", "Back"))

    def buy_confirm(self, Stockwindow):
        """Checks price of transaction for buying"""
        tr = QtCore.QCoreApplication.translate
        Stockwindow.setWindowTitle(tr("Stockwindow", "MainWindow"))

        with open('stock.txt', 'r+') as file:
            ticker = file.read()
        with open('user_data.txt', 'r+') as f:
            username = f.read()

        Ticker_ = ''
        for i in ticker:
            if i == '.':
                break
            Ticker_ = Ticker_ + i

        d = yf.Ticker(ticker)
        tod = date.today()
        yest = tod - timedelta(days=1)
        sp = d.info['currentPrice']
        currency = d.info['currency']

        numstocks = self.numstocks_buy.text()
        if numstocks == '':
            numstocks = '0'
        try:
            numstocks = float(numstocks)
        except:
            numstocks = 0.0

        amount_buyy = (round(float(numstocks) * sp, 2))
        c = CurrencyConverter()
        amount_buyy_inr = c.convert(amount_buyy, currency, 'INR')

        self.amount_buy.setText(tr("Stockwindow", str(amount_buyy) + ' ' + currency))
        self.amount_buy_inr.setText(tr("Stockwindow", str(round(amount_buyy_inr, 2)) + ' ' + 'INR'))

    def sell_confirm(self, Stockwindow):
        """Checks price of transaction for selling"""
        tr = QtCore.QCoreApplication.translate
        Stockwindow.setWindowTitle(tr("Stockwindow", "MainWindow"))

        with open('stock.txt', 'r+') as file:
            ticker = file.read()
        with open('user_data.txt', 'r+') as f:
            username = f.read()

        Ticker_ = ''
        for i in ticker:
            if i == '.':
                break
            Ticker_ = Ticker_ + i

        numstocks = self.numstocks_sell.text()
        if numstocks == '':
            numstocks = '0'
        try:
            numstocks = float(numstocks)
        except:
            numstocks = 0.0

        d = yf.Ticker(ticker)
        tod = date.today()
        yest = tod - timedelta(days=1)
        sp = d.info['currentPrice']
        currency = d.info['currency']

        amount_selll = (round(float(numstocks) * sp, 2))
        c = CurrencyConverter()
        amount_selll_inr = c.convert(amount_selll, currency, 'INR')

        self.amount_sell.setText(tr("Stockwindow", str(amount_selll) + ' ' + currency))
        self.amount_sell_inr.setText(tr("Stockwindow", str(round(amount_selll_inr, 2)) + ' ' + 'INR'))

    def buy(self, Stockwindow):
        """Completes transaction of buying"""
        with open('stock.txt', 'r+') as file:
            ticker = file.read()
        with open('user_data.txt', 'r+') as f:
            username = f.read()

        Ticker_ = ''
        for i in ticker:
            if i == '.':
                break
            Ticker_ = Ticker_ + i

        numstocks = self.numstocks_buy.text()
        if numstocks == '':
            numstocks = '0'
        try:
            numstocks = float(numstocks)
        except:
            numstocks = 0.0

        cur.execute('select ({}) from original_stocks where username="{}"'.format(
            Ticker_, username))
        x = cur.fetchall()
        og_price = 0
        if x == [(None,)]:
            pass
        else:
            og_price = x[0][0]

        cur.execute('select ({}) from stocks_owned where username="{}"'.format(
            Ticker_, username))
        x = cur.fetchall()
        num = 0
        if x == [(None,)]:
            pass
        else:
            num = x[0][0]

        d = yf.Ticker(ticker)
        currency = d.info['currency']
        tod = date.today()
        yest = tod - timedelta(days=1)
        sp = d.info['currentPrice']

        amount_buyy = (round(float(numstocks) * sp, 2))
        c = CurrencyConverter()
        amount_buyy_inr = c.convert(amount_buyy, currency, 'INR')

        cur.execute('select balance from bank_account where username="{}"'.format(username))
        bal_old = cur.fetchall()[0][0]
        bal = bal_old - float(amount_buyy_inr)

        if bal < 0:
            self.dialog = QtWidgets.QMessageBox(Stockwindow)
            self.dialog.setText('Not enough money in bank to buy!')
            self.dialog.setWindowTitle('')
            self.dialog.setStyleSheet("color: rgb(255, 255, 255);\n"
                                      "font: 12pt \"MS Shell Dlg 2\";")
            self.dialog.exec_()
            bal = bal_old
        else:
            cur.execute('update bank_account set balance={} where username="{}"'.format(
                bal, username))
            cur.execute('update original_stocks set {}={} where username="{}"'.format(
                Ticker_, og_price + float(numstocks) * sp, username))
            cur.execute('update stocks_owned set {}={} where username="{}"'.format(
                Ticker_, num + float(numstocks), username))
            cur.execute('select invested from account where username="{}"'.format(username))
            inv = cur.fetchall()[0][0]
            inv += float(numstocks) * sp
            cur.execute('update account set invested={} where username="{}"'.format(
                inv, username))

            cur.execute('select * from stockmarket_data where tickers="{}"'.format(ticker))
            for i in cur:
                compan = i[1]
            self.dialog = QtWidgets.QMessageBox(Stockwindow)
            self.dialog.setText(
                '''Your transaction is confirmed!
Company: {}
Number of stocks bought: {}
Price per stock: {}
Total price in {}: {}
Total price in INR: {}
Current bank balance in INR: {}
'''.format(compan, numstocks, sp, currency,
           round(amount_buyy, 2), round(amount_buyy_inr, 2), round(bal, 2)))
            self.dialog.setWindowTitle('Transaction details')
            self.dialog.setStyleSheet("color: rgb(255, 255, 255);\n"
                                      "font: 12pt \"MS Shell Dlg 2\";")
            self.dialog.exec_()

        self.retranslateUi(Stockwindow)

    def sell(self, Stockwindow):
        """Completes transaction of selling"""
        with open('stock.txt', 'r+') as file:
            ticker = file.read()
        with open('user_data.txt', 'r+') as f:
            username = f.read()

        Ticker_ = ''
        for i in ticker:
            if i == '.':
                break
            Ticker_ = Ticker_ + i

        numstocks = self.numstocks_sell.text()
        if numstocks == '':
            numstocks = '0'
        try:
            numstocks = float(numstocks)
        except:
            numstocks = 0.0

        cur.execute('select ({}) from original_stocks where username="{}"'.format(
            Ticker_, username))
        x = cur.fetchall()
        og_price = 0
        if x == [(None,)]:
            pass
        else:
            og_price = x[0][0]

        cur.execute('select ({}) from stocks_owned where username="{}"'.format(
            Ticker_, username))
        x = cur.fetchall()
        num = 0
        if x == [(None,)]:
            pass
        else:
            num = x[0][0]

        d = yf.Ticker(ticker)
        currency = d.info['currency']
        tod = date.today()
        yest = tod - timedelta(days=1)
        sp = d.info['currentPrice']

        amount_selll = (round(float(numstocks) * sp, 2))
        c = CurrencyConverter()
        amount_selll_inr = c.convert(amount_selll, currency, 'INR')

        cur.execute('select balance from bank_account where username="{}"'.format(username))
        bal_old = cur.fetchall()[0][0]
        bal = bal_old
        numstocks_new = num - numstocks

        if numstocks_new < 0:
            self.dialog = QtWidgets.QMessageBox(Stockwindow)
            self.dialog.setText('Not enough stocks owned to sell!')
            self.dialog.setWindowTitle('')
            self.dialog.setStyleSheet("color: rgb(255, 255, 255);\n"
                                      "font: 12pt \"MS Shell Dlg 2\";")
            self.dialog.exec_()
            numstocks_new = num
        else:
            cur.execute('select balance from bank_account where username="{}"'.format(username))
            bal_old = cur.fetchall()[0][0]
            bal = bal_old + float(amount_selll_inr)

            cur.execute('update bank_account set balance={} where username="{}"'.format(
                bal, username))

            growthh_avg = (-og_price + num * (sp)) * numstocks / num
            diff = sp * numstocks - growthh_avg
            new_ogprice = og_price - diff

            cur.execute('update original_stocks set {}={} where username="{}"'.format(
                Ticker_, new_ogprice, username))
            cur.execute('update stocks_owned set {}={} where username="{}"'.format(
                Ticker_, num - numstocks, username))

            cur.execute('select invested from account where username="{}"'.format(username))
            inv = cur.fetchall()[0][0]
            inv = inv - diff
            cur.execute('update account set invested={} where username="{}"'.format(
                inv, username))

            cur.execute('select * from stockmarket_data where tickers="{}"'.format(ticker))
            for i in cur:
                compan = i[1]
            self.dialog = QtWidgets.QMessageBox(Stockwindow)
            self.dialog.setText(
                '''Your transaction is confirmed!
Company: {}
Number of stocks sold: {}
Current Price per stock: {}
Total price received in {}: {}
Total price received in INR: {}
Current bank balance in INR: {}
'''.format(compan, numstocks, sp, currency,
           round(amount_selll, 2), round(amount_selll_inr, 2), round(bal, 2)))
            self.dialog.setWindowTitle('Transaction details')
            self.dialog.setStyleSheet("color: rgb(255, 255, 255);\n"
                                      "font: 12pt \"MS Shell Dlg 2\";")
            self.dialog.exec_()

        self.retranslateUi(Stockwindow)

    def graph(self, Stockwindow):
        with open('stock.txt', 'r+') as file:
            ticker = file.read()
        with open('user_data.txt', 'r+') as f:
            username = f.read()

        Ticker_ = ''
        for i in ticker:
            if i == '.':
                break
            Ticker_ = Ticker_ + i

        cur.execute('select * from stockmarket_data where tickers="{}"'.format(ticker))
        a_c = cur.fetchall()
        for i in a_c:
            compan = i[1]

        tod = date.today()
        start_date = tod - timedelta(weeks=150)
        end_date = tod

        tick_graph = yf.download(tickers=ticker, start=start_date, end=end_date)

        plt.figure(figsize=(14, 5))
        plt.axes().set_facecolor(color='black')
        sns.set_style("ticks")
        sns.lineplot(data=tick_graph, x="Date", y='Close', color='green')
        sns.despine()
        plt.title("The Stock Price of " + compan, size='xlarge', color='blue')
        plt.show()

    def back_to_main(self, Stockwindow):
        self.window = QtWidgets.QMainWindow()
        self.ui = Ui_MainInterface()
        self.ui.setupUi(self.window)
        self.window.show()
        Stockwindow.close()


# ─────────────────────────────────────────────
# ENTRY POINT
# ─────────────────────────────────────────────

if __name__ == "__main__":
    import sys
    app = QtWidgets.QApplication(sys.argv)
    MainWindow1 = QtWidgets.QMainWindow()
    ui = Ui_MainWindow1()
    ui.setupUi(MainWindow1)
    MainWindow1.show()
    sys.exit(app.exec_())