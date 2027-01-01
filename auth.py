import hashlib
import secrets

from database import get_connection


def hash_password(password, salt=None):
    if salt is None:
        salt = secrets.token_hex(16)

    hashed = hashlib.pbkdf2_hmac(
        "sha256",
        password.encode("utf-8"),
        salt.encode("utf-8"),
        200000
    ).hex()

    return f"{salt}${hashed}"


def verify_password(password, stored_password):
    try:
        salt, old_hash = stored_password.split("$")

        new_hash = hash_password(password, salt).split("$")[1]

        return secrets.compare_digest(old_hash, new_hash)

    except (ValueError, AttributeError):
        return False


def register_user(username, password, full_name):
    connection = get_connection()

    if not connection:
        return False, "Veritabanına bağlanılamadı."

    cursor = connection.cursor()

    try:
        cursor.execute(
            """
            INSERT INTO users (username, password, full_name)
            VALUES (%s, %s, %s)
            """,
            (username, hash_password(password), full_name)
        )

        connection.commit()
        return True, "Kayıt başarıyla oluşturuldu."

    except Exception:
        connection.rollback()
        return False, "Bu kullanıcı adı kullanılıyor veya kayıt başarısız."

    finally:
        cursor.close()
        connection.close()


def login_user(username, password):
    connection = get_connection()

    if not connection:
        return None

    cursor = connection.cursor(dictionary=True)

    try:
        cursor.execute(
            "SELECT * FROM users WHERE username = %s",
            (username,)
        )

        user = cursor.fetchone()

        if user and verify_password(password, user["password"]):
            return user

        return None

    finally:
        cursor.close()
        connection.close()