"""Reporting controller."""
import csv
import io

from flask import Response, jsonify

from backend.config.db import get_cursor
from backend.models.transaction_model import TransactionModel


class ReportController:
    """Handles dashboard metrics and report export."""

    @staticmethod
    def dashboard():
        metrics = TransactionModel.dashboard_metrics()
        with get_cursor() as cursor:
            cursor.execute(
                "SELECT category, COALESCE(SUM(quantity), 0) AS qty FROM products GROUP BY category ORDER BY category"
            )
            categories = cursor.fetchall()
        sales_vs_purchases = TransactionModel.sales_vs_purchases_summary()

        return jsonify(
            {
                **metrics,
                "sales_vs_purchases": sales_vs_purchases,
                "category_distribution": categories,
            }
        )

    @staticmethod
    def export_csv():
        with get_cursor() as cursor:
            cursor.execute(
                "SELECT t.id, p.name AS product_name, t.type, t.quantity, t.date "
                "FROM transactions t JOIN products p ON p.id=t.product_id "
                "ORDER BY t.date DESC"
            )
            rows = cursor.fetchall()

        output = io.StringIO()
        writer = csv.writer(output)
        writer.writerow(["Transaction ID", "Product", "Type", "Quantity", "Date"])
        for row in rows:
            writer.writerow([row["id"], row["product_name"], row["type"], row["quantity"], row["date"]])

        return Response(
            output.getvalue(),
            mimetype="text/csv",
            headers={"Content-Disposition": "attachment; filename=transactions_report.csv"},
        )
