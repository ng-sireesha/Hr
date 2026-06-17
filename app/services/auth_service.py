import sqlite3
from datetime import datetime, timedelta

from jose import jwt
from passlib.context import CryptContext

from app.config.security import (
    SECRET_KEY,
    ALGORITHM
)

ACCESS_TOKEN_EXPIRE_MINUTES = 60

pwd_context = CryptContext(
    schemes=["pbkdf2_sha256"],
    deprecated="auto"
)

conn = sqlite3.connect(
    "chat_history.db",
    check_same_thread=False
)

cursor = conn.cursor()

cursor.execute("""
CREATE TABLE IF NOT EXISTS users (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    username TEXT UNIQUE,
    password TEXT
)
""")

conn.commit()


class AuthService:

    @staticmethod
    def create_user(
        username: str,
        password: str
    ):

        hashed_password = pwd_context.hash(
            password
        )

        cursor.execute(
            """
            INSERT INTO users
            (username, password)
            VALUES (?, ?)
            """,
            (
                username,
                hashed_password
            )
        )

        conn.commit()

    @staticmethod
    def authenticate_user(
        username: str,
        password: str
    ):

        cursor.execute(
            """
            SELECT password
            FROM users
            WHERE username = ?
            """,
            (username,)
        )

        user = cursor.fetchone()

        if not user:
            return False

        return pwd_context.verify(
            password,
            user[0]
        )

    @staticmethod
    def create_access_token(
        username: str
    ):

        expire = datetime.utcnow() + timedelta(
            hours=24
        )

        payload = {
            "sub": username,
            "exp": expire
        }

        return jwt.encode(
            payload,
            SECRET_KEY,
            algorithm=ALGORITHM
        )