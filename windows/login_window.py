from PyQt6.QtWidgets import (
    QWidget, QVBoxLayout, QLabel,
    QLineEdit, QPushButton, QMessageBox
)

from auth import login_user
from windows.register_window import RegisterWindow
from windows.main_window import MainWindow


class LoginWindow(QWidget):

    def __init__(self):
        super().__init__()

        self.setWindowTitle("Kütüphane Otomasyonu - Giriş")
        self.setFixedSize(400, 350)

        layout = QVBoxLayout()

        title = QLabel("KÜTÜPHANE SİSTEMİ")
        title.setStyleSheet(
            "font-size: 23px; font-weight: bold;"
        )

        self.username = QLineEdit()
        self.username.setPlaceholderText("Kullanıcı adı")

        self.password = QLineEdit()
        self.password.setPlaceholderText("Şifre")
        self.password.setEchoMode(
            QLineEdit.EchoMode.Password
        )

        login_button = QPushButton("Giriş Yap")
        login_button.clicked.connect(self.login)

        register_button = QPushButton("Üye Ol")
        register_button.clicked.connect(self.open_register)

        layout.addWidget(title)
        layout.addWidget(self.username)
        layout.addWidget(self.password)
        layout.addWidget(login_button)
        layout.addWidget(register_button)

        self.setLayout(layout)

        self.main_window = None
        self.register_window = None

    def login(self):

        username = self.username.text().strip()
        password = self.password.text()

        if not username or not password:
            QMessageBox.warning(
                self, "Hata", "Bilgilerinizi girin."
            )
            return

        user = login_user(username, password)

        if user:
            self.main_window = MainWindow(user)
            self.main_window.show()
            self.close()

        else:
            QMessageBox.warning(
                self, "Giriş Hatası",
                "Kullanıcı adı veya şifre yanlış."
            )

    def open_register(self):
        self.register_window = RegisterWindow()
        self.register_window.show()