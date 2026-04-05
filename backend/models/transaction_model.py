"""Transaction model queries."""
from backend.config.db import get_cursor


class TransactionModel:
    """Data-access methods for stock transactions."""

    @staticmethod
    def list_all(limit: int = 200):
        with get_cursor() as cursor:
            cursor.execute(
                "SELECT t.id, t.product_id, p.name AS product_name, t.type, t.quantity, t.date "
                "FROM transactions t "
                "JOIN products p ON t.product_id = p.id "
                "ORDER BY t.date DESC LIMIT %s",
                (limit,),
            )
            return cursor.fetchall()

    @staticmethod
    def create(product_id: int, tx_type: str, quantity: int):
        with get_cursor(commit=True) as cursor:
            cursor.execute(
                "INSERT INTO transactions (product_id, type, quantity) VALUES (%s, %s, %s)",
                (product_id, tx_type, quantity),
            )
            return cursor.lastrowid

    @staticmethod
    def update_product_quantity(product_id: int, quantity: int):
        with get_cursor(commit=True) as cursor:
            cursor.execute("UPDATE products SET quantity=%s WHERE id=%s", (quantity, product_id))
            return cursor.rowcount

    @staticmethod
    def dashboard_metrics():
        with get_cursor() as cursor:
            cursor.execute("SELECT COUNT(*) AS total_products FROM products")
            total_products = cursor.fetchone()["total_products"]

            cursor.execute("SELECT COALESCE(SUM(price * quantity), 0) AS total_stock_value FROM products")
            total_stock_value = float(cursor.fetchone()["total_stock_value"])

            cursor.execute(
                "SELECT id, name, category, quantity FROM products WHERE quantity < 10 ORDER BY quantity ASC"
            )
            low_stock = cursor.fetchall()

            return {
                "total_products": total_products,
                "total_stock_value": total_stock_value,
                "low_stock": low_stock,
            }

    @staticmethod
    def sales_vs_purchases_summary():
        with get_cursor() as cursor:
            cursor.execute(
                "SELECT type, COALESCE(SUM(quantity), 0) AS quantity "
                "FROM transactions GROUP BY type"
            )
            rows = cursor.fetchall()
            summary = {"IN": 0, "OUT": 0}
            for row in rows:
                summary[row["type"]] = int(row["quantity"])
            return summary
