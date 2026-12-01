
import bcrypt
import mysql.connector
from database.db import get_connection


def register_user(full_name: str, email: str, password: str):
    connection = None
    cursor = None

    try:
        full_name = full_name.strip()
        email = email.strip().lower()

        if not full_name or not email or not password:
            return False, "All fields are required."

        connection = get_connection()
        cursor = connection.cursor(dictionary=True)

        cursor.execute(
            "SELECT user_id FROM users WHERE email = %s",
            (email,)
        )

        if cursor.fetchone():
            return False, "This email is already registered."

        password_hash = bcrypt.hashpw(
            password.encode("utf-8"),
            bcrypt.gensalt()
        ).decode("utf-8")

        cursor.execute(
            """
            INSERT INTO users (full_name, email, password_hash)
            VALUES (%s, %s, %s)
            """,
            (full_name, email, password_hash)
        )

        connection.commit()

        return True, "Registration successful! Please log in."

    except mysql.connector.Error as error:
        if connection:
            connection.rollback()

        return False, f"Database error: {error}"

    finally:
        if cursor:
            cursor.close()

        if connection and connection.is_connected():
            connection.close()


def login_user(email: str, password: str):
    """Return (user_dict, message). User is None if login fails."""

    connection = None
    cursor = None

    try:
        email = email.strip().lower()

        connection = get_connection()
        cursor = connection.cursor(dictionary=True)

        cursor.execute(
            """
            SELECT user_id, full_name, email, password_hash
            FROM users
            WHERE email = %s
            """,
            (email,)
        )

        user = cursor.fetchone()

        if not user:
            return None, "Email or password is incorrect."

        stored_hash = user.get("password_hash") or ""

        try:
            valid = bcrypt.checkpw(
                password.encode("utf-8"),
                stored_hash.encode("utf-8")
            )
        except (ValueError, TypeError):
            valid = False

        if not valid:
            return None, "Email or password is incorrect."

        user.pop("password_hash", None)

        return user, "Login successful."

    except mysql.connector.Error as error:
        return None, f"Database error: {error}"

    finally:
        if cursor:
            cursor.close()

        if connection and connection.is_connected():
            connection.close()
