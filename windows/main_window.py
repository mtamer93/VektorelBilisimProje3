from PyQt6.QtWidgets import (
    QMainWindow, QWidget, QVBoxLayout,
    QHBoxLayout, QLabel, QLineEdit,
    QPushButton, QTableWidget,
    QTableWidgetItem, QMessageBox,
    QTabWidget, QInputDialog
)

from book_manager import (
    get_books,
    borrow_book,
    return_book,
    get_active_loan,
    get_loan_history,
    add_book,
    delete_book
)


class MainWindow(QMainWindow):

    def __init__(self, user):

        super().__init__()

        self.user = user

        self.setWindowTitle("Kütüphane Yönetim Sistemi")
        self.resize(1100, 700)

        central = QWidget()
        self.setCentralWidget(central)

        main_layout = QVBoxLayout(central)

        # Üst bölüm
        header = QHBoxLayout()

        welcome = QLabel(
            f"Hoş Geldiniz, {user['full_name']}"
        )

        welcome.setStyleSheet(
            "font-size: 20px; font-weight: bold;"
        )

        role = QLabel(
            "Yönetici" if user["role"] == "admin"
            else "Standart Kullanıcı"
        )

        header.addWidget(welcome)
        header.addStretch()
        header.addWidget(role)

        main_layout.addLayout(header)

        # Sekmeler
        self.tabs = QTabWidget()

        self.books_tab = QWidget()
        self.my_books_tab = QWidget()
        self.history_tab = QWidget()

        self.tabs.addTab(self.books_tab, "Kitaplar")
        self.tabs.addTab(self.my_books_tab, "Ödünç Aldığım Kitap")
        self.tabs.addTab(self.history_tab, "Geçmişim")

        main_layout.addWidget(self.tabs)

        self.create_books_tab()
        self.create_my_books_tab()
        self.create_history_tab()

        self.refresh_books()
        self.refresh_my_book()
        self.refresh_history()

    # --------------------------------
    # KİTAP LİSTESİ
    # --------------------------------

    def create_books_tab(self):

        layout = QVBoxLayout(self.books_tab)

        search_layout = QHBoxLayout()

        self.search_input = QLineEdit()
        self.search_input.setPlaceholderText(
            "Kitap, yazar veya ISBN ara..."
        )

        search_button = QPushButton("Ara")
        search_button.clicked.connect(self.refresh_books)

        search_layout.addWidget(self.search_input)
        search_layout.addWidget(search_button)

        layout.addLayout(search_layout)

        self.books_table = QTableWidget()

        self.books_table.setColumnCount(6)

        self.books_table.setHorizontalHeaderLabels([
            "ID", "Kitap Adı", "Yazar",
            "ISBN", "Kategori", "Stok"
        ])

        self.books_table.setSelectionBehavior(
            QTableWidget.SelectionBehavior.SelectRows
        )

        self.books_table.setEditTriggers(
            QTableWidget.EditTrigger.NoEditTriggers
        )

        self.books_table.horizontalHeader().setStretchLastSection(
            True
        )

        layout.addWidget(self.books_table)

        buttons = QHBoxLayout()

        borrow_button = QPushButton("Kitap Ödünç Al")
        borrow_button.clicked.connect(self.borrow_selected)

        buttons.addWidget(borrow_button)

        if self.user["role"] == "admin":

            add_button = QPushButton("Kitap Ekle")
            add_button.clicked.connect(self.add_new_book)

            delete_button = QPushButton("Kitap Sil")
            delete_button.clicked.connect(self.delete_selected)

            buttons.addWidget(add_button)
            buttons.addWidget(delete_button)

        layout.addLayout(buttons)

    def refresh_books(self):

        search = self.search_input.text().strip()

        books = get_books(search)

        self.books_table.setRowCount(len(books))

        for row, book in enumerate(books):

            values = [
                book["id"],
                book["name"],
                book["author"],
                book["isbn"] or "",
                book["category"] or "",
                f'{book["available_stock"]}/{book["total_stock"]}'
            ]

            for column, value in enumerate(values):

                self.books_table.setItem(
                    row,
                    column,
                    QTableWidgetItem(str(value))
                )

        self.books_table.resizeColumnsToContents()

    # --------------------------------
    # KİTAP ÖDÜNÇ ALMA
    # --------------------------------

    def borrow_selected(self):

        row = self.books_table.currentRow()

        if row < 0:
            QMessageBox.warning(
                self, "Uyarı",
                "Önce bir kitap seçin."
            )
            return

        book_id = int(
            self.books_table.item(row, 0).text()
        )

        book_name = self.books_table.item(row, 1).text()

        answer = QMessageBox.question(
            self,
            "Kitap Ödünç Alma",
            f"{book_name} kitabını almak istiyor musunuz?"
        )

        if answer != QMessageBox.StandardButton.Yes:
            return

        success, message = borrow_book(
            self.user["id"],
            book_id
        )

        if success:
            QMessageBox.information(
                self, "Başarılı", message
            )
        else:
            QMessageBox.warning(
                self, "İşlem Başarısız", message
            )

        self.refresh_books()
        self.refresh_my_book()
        self.refresh_history()

    # --------------------------------
    # KİTAP EKLEME
    # --------------------------------

    def add_new_book(self):

        name, ok = QInputDialog.getText(
            self, "Kitap Ekle", "Kitap Adı:"
        )

        if not ok or not name.strip():
            return

        author, ok = QInputDialog.getText(
            self, "Kitap Ekle", "Yazar:"
        )

        if not ok or not author.strip():
            return

        isbn, ok = QInputDialog.getText(
            self, "Kitap Ekle", "ISBN:"
        )

        if not ok:
            return

        category, ok = QInputDialog.getText(
            self, "Kitap Ekle", "Kategori:"
        )

        if not ok:
            return

        stock, ok = QInputDialog.getInt(
            self, "Kitap Ekle",
            "Stok Adedi:", 1, 1, 10000
        )

        if not ok:
            return

        success = add_book(
            name.strip(),
            author.strip(),
            isbn.strip() or None,
            category.strip(),
            stock
        )

        if success:
            QMessageBox.information(
                self, "Başarılı", "Kitap eklendi."
            )
        else:
            QMessageBox.warning(
                self, "Hata",
                "Kitap eklenemedi. ISBN daha önce kullanılmış olabilir."
            )

        self.refresh_books()

    # --------------------------------
    # KİTAP SİLME
    # --------------------------------

    def delete_selected(self):

        row = self.books_table.currentRow()

        if row < 0:
            QMessageBox.warning(
                self, "Uyarı", "Bir kitap seçin."
            )
            return

        book_id = int(
            self.books_table.item(row, 0).text()
        )

        answer = QMessageBox.question(
            self,
            "Kitap Sil",
            "Seçili kitabı silmek istiyor musunuz?"
        )

        if answer != QMessageBox.StandardButton.Yes:
            return

        if delete_book(book_id):
            QMessageBox.information(
                self, "Başarılı", "Kitap silindi."
            )
        else:
            QMessageBox.warning(
                self, "Hata",
                "Kitap silinemedi. Ödünçte olabilir."
            )

        self.refresh_books()

    # --------------------------------
    # ÖDÜNÇ ALINAN KİTAP
    # --------------------------------

    def create_my_books_tab(self):

        layout = QVBoxLayout(self.my_books_tab)

        self.active_book_label = QLabel(
            "Şu anda ödünç aldığınız kitap bulunmuyor."
        )

        self.active_book_label.setStyleSheet(
            "font-size: 17px; padding: 20px;"
        )

        return_button = QPushButton("Kitabı İade Et")

        return_button.clicked.connect(self.return_selected_book)

        layout.addWidget(self.active_book_label)
        layout.addWidget(return_button)
        layout.addStretch()

    def refresh_my_book(self):

        loan = get_active_loan(self.user["id"])

        if loan:

            self.active_book_label.setText(
                f"Kitap: {loan['name']}\n"
                f"Yazar: {loan['author']}\n"
                f"Alınma Tarihi: {loan['borrow_date']}"
            )

        else:

            self.active_book_label.setText(
                "Şu anda ödünç aldığınız kitap bulunmuyor."
            )

    def return_selected_book(self):

        loan = get_active_loan(self.user["id"])

        if not loan:
            QMessageBox.warning(
                self, "Uyarı",
                "İade edilecek kitabınız yok."
            )
            return

        answer = QMessageBox.question(
            self,
            "Kitap İadesi",
            f"{loan['name']} kitabını iade etmek istiyor musunuz?"
        )

        if answer != QMessageBox.StandardButton.Yes:
            return

        success, message = return_book(
            self.user["id"]
        )

        if success:
            QMessageBox.information(
                self, "Başarılı", message
            )
        else:
            QMessageBox.warning(
                self, "Hata", message
            )

        self.refresh_books()
        self.refresh_my_book()
        self.refresh_history()

    # --------------------------------
    # ÖDÜNÇ GEÇMİŞİ
    # --------------------------------

    def create_history_tab(self):

        layout = QVBoxLayout(self.history_tab)

        self.history_table = QTableWidget()

        self.history_table.setColumnCount(4)

        self.history_table.setHorizontalHeaderLabels([
            "Kitap",
            "Yazar",
            "Alınma Tarihi",
            "Durum"
        ])

        self.history_table.setEditTriggers(
            QTableWidget.EditTrigger.NoEditTriggers
        )

        layout.addWidget(self.history_table)

    def refresh_history(self):

        history = get_loan_history(self.user["id"])

        self.history_table.setRowCount(len(history))

        for row, item in enumerate(history):

            values = [
                item["name"],
                item["author"],
                str(item["borrow_date"]),
                "Ödünçte" if item["status"] == "borrowed"
                else "İade Edildi"
            ]

            for column, value in enumerate(values):

                self.history_table.setItem(
                    row,
                    column,
                    QTableWidgetItem(str(value))
                )

        self.history_table.resizeColumnsToContents()