from PySide6.QtWidgets import QApplication, QDialog, QTableWidgetItem, QMessageBox, QInputDialog, QLineEdit
from PasswordManage_design import Ui_Dialog
from shifr import en, de, derive_key, generate_salt
import sys
import json
import os

class Window(QDialog):
    def __init__(self):
        super().__init__()
        self.ui = Ui_Dialog()
        self.ui.setupUi(self)
        self.setWindowTitle("Менеджер паролей")
        self.ui.TheListOfPasswords.setColumnCount(2)
        self.ui.TheListOfPasswords.setHorizontalHeaderLabels(["Сайт", "Пароль"])
        self.ui.AddPasswordQt.clicked.connect(self.addPas)
        if os.path.exists("salt.key"):
            with open("salt.key", "rb") as f:
                salt = f.read()
        else:
            salt = generate_salt()
            with open("salt.key", "wb") as f:
              f.write(salt)
        password, ok = QInputDialog.getText(self, "Мастер пароль", "Введите мастер пароль: ", QLineEdit.EchoMode.Password)
        if ok:
           self.key = derive_key(password, salt)
        else:
            sys.exit()
        self.loadd()
    def addPas(self):
        self.passw = self.ui.writePasswordbu.text()
        self.siteText = self.ui.writeSite.text()
        if not self.siteText or not self.passw:
            QMessageBox.warning(self, "Ошибка", "Нет пароля или сайта!")
            return
        self.row = self.ui.TheListOfPasswords.rowCount()
        self.ui.TheListOfPasswords.insertRow(self.row)
        self.ui.TheListOfPasswords.setItem(self.row, 0 , QTableWidgetItem(self.siteText))
        self.ui.TheListOfPasswords.setItem(self.row, 1 , QTableWidgetItem(self.passw))
        self.ui.writePasswordbu.clear()
        self.ui.writeSite.clear()
        self.save()
    def loadd(self):
     try:
        with open("passwords.json", "r", encoding='UTF-8') as file:
            data = json.load(file)
        for site, passwo in data.items():
            decr =  de(passwo, self.key)
            self.row = self.ui.TheListOfPasswords.rowCount()
            self.ui.TheListOfPasswords.insertRow(self.row)
            self.ui.TheListOfPasswords.setItem(self.row, 0 , QTableWidgetItem(site))
            self.ui.TheListOfPasswords.setItem(self.row, 1 , QTableWidgetItem(decr))
     except Exception as e:
         QMessageBox.warning(self, "Ошибка", "Нечего открыть.")
    def save(self):
        data = {}
        for i in range(self.ui.TheListOfPasswords.rowCount()):
            item_site = self.ui.TheListOfPasswords.item(i, 0)
            item_passwo = self.ui.TheListOfPasswords.item(i, 1)
            if item_site and item_passwo:
              site = item_site.text()
              passwo = item_passwo.text()
              data[site] = en(passwo, self.key)
        with open("passwords.json", "w", encoding='UTF-8') as file:
            json.dump(data, file, ensure_ascii=False, indent=6)
if __name__ == "__main__":
    app = QApplication(sys.argv)
    win = Window()
    win.show()
    sys.exit(app.exec())