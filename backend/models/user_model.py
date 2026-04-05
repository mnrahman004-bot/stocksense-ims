"""User model queries."""
from backend.config.db import get_cursor


class UserModel:
    """Data-access methods for users."""

    @staticmethod
    def find_by_username(username: str):
        with get_cursor() as cursor:
            cursor.execute(
                "SELECT id, username, password_hash FROM users WHERE username = %s",
                (username,),
            )
            return cursor.fetchone()
