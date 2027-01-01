from PyQt6.QtWidgets import (
    QWidget, QVBoxLayout, QLabel,
    QLineEdit, QPushButton, QMessageBox
)

from auth import register_user


class RegisterWindow(QWidget):

    def __init__(self):
        super().__init__()

        self.setWindowTitle("Kullanıcı Kaydı")
        self.setFixedSize(380, 420)

        layout = QVBoxLayout()

        title = QLabel("Kütüphane Üyeliği")
        title.setStyleSheet(
            "font-size: 24px; font-weight: bold;"
        )

        self.full_name = QLineEdit()
        self.full_name.setPlaceholderText("Ad Soyad")

        self.username = QLineEdit()
        self.username.setPlaceholderText("Kullanıcı Adı")

        self.password = QLineEdit()
        self.password.setPlaceholderText("Şifre")
        self.password.setEchoMode(
            QLineEdit.EchoMode.Password
        )

        self.confirm_password = QLineEdit()
        self.confirm_password.setPlaceholderText("Şifre Tekrar")
        self.confirm_password.setEchoMode(
            QLineEdit.EchoMode.Password
        )

        register_button = QPushButton("Kayıt Ol")
        register_button.clicked.connect(self.register)

        layout.addWidget(title)
        layout.addWidget(self.full_name)
        layout.addWidget(self.username)
        layout.addWidget(self.password)
        layout.addWidget(self.confirm_password)
        layout.addWidget(register_button)

        self.setLayout(layout)

    def register(self):

        full_name = self.full_name.text().strip()
        username = self.username.text().strip()
        password = self.password.text()
        confirm = self.confirm_password.text()

        if not full_name or not username or not password:
            QMessageBox.warning(
                self, "Hata", "Tüm alanları doldurun."
            )
            return

        if len(password) < 8:
            QMessageBox.warning(
                self, "Hata", "Şifre en az 8 karakter olmalı."
            )
            return

        if password != confirm:
            QMessageBox.warning(
                self, "Hata", "Şifreler eşleşmiyor."
            )
            return

        success, message = register_user(
            username, password, full_name
        )

        if success:
            QMessageBox.information(
                self, "Başarılı", message
            )
            self.close()
        else:
            QMessageBox.warning(
                self, "Hata", message
            )