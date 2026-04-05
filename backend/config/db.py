"""Database configuration and MySQL connection utilities."""
import os
from contextlib import contextmanager

import mysql.connector
from mysql.connector import Error


def get_db_config() -> dict:
    """Build MySQL config from environment variables."""
    return {
        "host": os.getenv("DB_HOST", "localhost"),
        "port": int(os.getenv("DB_PORT", "3306")),
        "user": os.getenv("DB_USER", "root"),
        "password": os.getenv("DB_PASSWORD", ""),
        "database": os.getenv("DB_NAME", "stocksense_ims"),
        "autocommit": False,
    }


def get_connection():
    """Open a new MySQL connection with dictionary cursor support."""
    config = get_db_config()
    connection = mysql.connector.connect(**config)
    return connection


@contextmanager
def get_cursor(commit: bool = False):
    """Yield a dictionary cursor and optionally commit changes."""
    connection = None
    cursor = None
    try:
        connection = get_connection()
        cursor = connection.cursor(dictionary=True)
        yield cursor
        if commit:
            connection.commit()
    except Error:
        if connection:
            connection.rollback()
        raise
    finally:
        if cursor:
            cursor.close()
        if connection and connection.is_connected():
            connection.close()


def test_connection() -> tuple[bool, str]:
    """Simple DB health check for startup diagnostics."""
    try:
        with get_cursor() as cursor:
            cursor.execute("SELECT 1 AS ok")
            cursor.fetchone()
        return True, "Database connection successful"
    except Exception as exc:  # pragma: no cover - startup diagnostic path
        return False, str(exc)
