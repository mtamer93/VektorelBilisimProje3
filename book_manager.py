from database import get_connection


def get_books(search=""):
    connection = get_connection()

    if not connection:
        return []

    cursor = connection.cursor(dictionary=True)

    try:
        query = """
            SELECT * FROM books
            WHERE name LIKE %s
            OR author LIKE %s
            OR isbn LIKE %s
            ORDER BY name
        """

        search_value = f"%{search}%"

        cursor.execute(
            query,
            (search_value, search_value, search_value)
        )

        return cursor.fetchall()

    finally:
        cursor.close()
        connection.close()


def add_book(name, author, isbn, category, stock):
    connection = get_connection()

    if not connection:
        return False

    cursor = connection.cursor()

    try:
        cursor.execute(
            """
            INSERT INTO books
            (name, author, isbn, category,
             total_stock, available_stock)
            VALUES (%s, %s, %s, %s, %s, %s)
            """,
            (name, author, isbn, category, stock, stock)
        )

        connection.commit()
        return True

    except Exception:
        connection.rollback()
        return False

    finally:
        cursor.close()
        connection.close()


def delete_book(book_id):
    connection = get_connection()

    if not connection:
        return False

    cursor = connection.cursor()

    try:
        cursor.execute(
            """
            SELECT COUNT(*) FROM loans
            WHERE book_id = %s AND status = 'borrowed'
            """,
            (book_id,)
        )

        if cursor.fetchone()[0] > 0:
            return False

        cursor.execute(
            "DELETE FROM loans WHERE book_id = %s",
            (book_id,)
        )

        cursor.execute(
            "DELETE FROM books WHERE id = %s",
            (book_id,)
        )

        connection.commit()
        return True

    except Exception:
        connection.rollback()
        return False

    finally:
        cursor.close()
        connection.close()


def borrow_book(user_id, book_id):
    connection = get_connection()

    if not connection:
        return False, "Veritabanı bağlantısı kurulamadı."

    cursor = connection.cursor()

    try:
        connection.start_transaction()

        # Kullanıcı satırını kilitle.
        cursor.execute(
            "SELECT id FROM users WHERE id = %s FOR UPDATE",
            (user_id,)
        )

        if not cursor.fetchone():
            connection.rollback()
            return False, "Kullanıcı bulunamadı."

        # Kullanıcının aktif ödüncü var mı?
        cursor.execute(
            """
            SELECT id FROM loans
            WHERE user_id = %s AND status = 'borrowed'
            """,
            (user_id,)
        )

        if cursor.fetchone():
            connection.rollback()
            return False, "Aynı anda yalnızca bir kitap alabilirsiniz!"

        # Kitap satırını kilitle.
        cursor.execute(
            """
            SELECT available_stock FROM books
            WHERE id = %s FOR UPDATE
            """,
            (book_id,)
        )

        book = cursor.fetchone()

        if not book or book[0] <= 0:
            connection.rollback()
            return False, "Bu kitap şu anda mevcut değil."

        cursor.execute(
            """
            UPDATE books
            SET available_stock = available_stock - 1
            WHERE id = %s
            """,
            (book_id,)
        )

        cursor.execute(
            """
            INSERT INTO loans (user_id, book_id)
            VALUES (%s, %s)
            """,
            (user_id, book_id)
        )

        connection.commit()

        return True, "Kitap başarıyla ödünç alındı."

    except Exception as error:
        connection.rollback()
        return False, f"İşlem başarısız: {error}"

    finally:
        cursor.close()
        connection.close()


def return_book(user_id):
    connection = get_connection()

    if not connection:
        return False, "Veritabanı bağlantısı kurulamadı."

    cursor = connection.cursor()

    try:
        connection.start_transaction()

        cursor.execute(
            """
            SELECT id, book_id FROM loans
            WHERE user_id = %s AND status = 'borrowed'
            FOR UPDATE
            """,
            (user_id,)
        )

        loan = cursor.fetchone()

        if not loan:
            connection.rollback()
            return False, "İade edilecek kitabınız bulunmuyor."

        loan_id, book_id = loan

        cursor.execute(
            """
            UPDATE loans
            SET status = 'returned', return_date = NOW()
            WHERE id = %s
            """,
            (loan_id,)
        )

        cursor.execute(
            """
            UPDATE books
            SET available_stock = available_stock + 1
            WHERE id = %s
            """,
            (book_id,)
        )

        connection.commit()

        return True, "Kitap başarıyla iade edildi."

    except Exception as error:
        connection.rollback()
        return False, f"İade başarısız: {error}"

    finally:
        cursor.close()
        connection.close()


def get_active_loan(user_id):
    connection = get_connection()

    if not connection:
        return None

    cursor = connection.cursor(dictionary=True)

    try:
        cursor.execute(
            """
            SELECT books.name, books.author,
                   loans.borrow_date
            FROM loans
            JOIN books ON books.id = loans.book_id
            WHERE loans.user_id = %s
            AND loans.status = 'borrowed'
            """,
            (user_id,)
        )

        return cursor.fetchone()

    finally:
        cursor.close()
        connection.close()


def get_loan_history(user_id):
    connection = get_connection()

    if not connection:
        return []

    cursor = connection.cursor(dictionary=True)

    try:
        cursor.execute(
            """
            SELECT books.name, books.author,
                   loans.borrow_date, loans.return_date,
                   loans.status
            FROM loans
            JOIN books ON books.id = loans.book_id
            WHERE loans.user_id = %s
            ORDER BY loans.borrow_date DESC
            """,
            (user_id,)
        )

        return cursor.fetchall()

    finally:
        cursor.close()
        connection.close()