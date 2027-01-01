import sys

from PyQt6.QtWidgets import QApplication

from windows.login_window import LoginWindow
from styles import APP_STYLE


def main():

    app = QApplication(sys.argv)

    app.setApplicationName("Kütüphane Otomasyonu")
    app.setStyleSheet(APP_STYLE)

    window = LoginWindow()
    window.show()

    sys.exit(app.exec())


if __name__ == "__main__":
    main()