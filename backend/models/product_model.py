"""Product model queries."""
from backend.config.db import get_cursor


class ProductModel:
    """Data-access methods for products."""

    @staticmethod
    def list_all(category: str | None = None):
        with get_cursor() as cursor:
            if category:
                cursor.execute(
                    "SELECT id, name, category, price, quantity, created_at "
                    "FROM products WHERE category=%s ORDER BY id DESC",
                    (category,),
                )
            else:
                cursor.execute(
                    "SELECT id, name, category, price, quantity, created_at "
                    "FROM products ORDER BY id DESC"
                )
            return cursor.fetchall()

    @staticmethod
    def get_by_id(product_id: int):
        with get_cursor() as cursor:
            cursor.execute(
                "SELECT id, name, category, price, quantity, created_at "
                "FROM products WHERE id=%s",
                (product_id,),
            )
            return cursor.fetchone()

    @staticmethod
    def create(name: str, category: str, price: float, quantity: int):
        with get_cursor(commit=True) as cursor:
            cursor.execute(
                "INSERT INTO products (name, category, price, quantity) VALUES (%s, %s, %s, %s)",
                (name, category, price, quantity),
            )
            return cursor.lastrowid

    @staticmethod
    def update(product_id: int, name: str, category: str, price: float, quantity: int):
        with get_cursor(commit=True) as cursor:
            cursor.execute(
                "UPDATE products SET name=%s, category=%s, price=%s, quantity=%s WHERE id=%s",
                (name, category, price, quantity, product_id),
            )
            return cursor.rowcount

    @staticmethod
    def delete(product_id: int):
        with get_cursor(commit=True) as cursor:
            cursor.execute("DELETE FROM products WHERE id=%s", (product_id,))
            return cursor.rowcount
