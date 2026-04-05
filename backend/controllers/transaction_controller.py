"""Transaction controller."""
from flask import jsonify, request

from backend.models.product_model import ProductModel
from backend.models.transaction_model import TransactionModel


class TransactionController:
    """Handles stock IN/OUT transactions."""

    @staticmethod
    def get_transactions():
        limit = int(request.args.get("limit", 200))
        rows = TransactionModel.list_all(limit=limit)
        return jsonify(rows)

    @staticmethod
    def add_transaction():
        data = request.get_json(silent=True) or {}
        required = ["product_id", "type", "quantity"]
        missing = [field for field in required if field not in data]
        if missing:
            return jsonify({"error": f"Missing fields: {', '.join(missing)}"}), 400

        product_id = int(data["product_id"])
        tx_type = data["type"].upper().strip()
        quantity = int(data["quantity"])

        if tx_type not in {"IN", "OUT"}:
            return jsonify({"error": "Transaction type must be IN or OUT"}), 400
        if quantity <= 0:
            return jsonify({"error": "Quantity must be positive"}), 400

        product = ProductModel.get_by_id(product_id)
        if not product:
            return jsonify({"error": "Product not found"}), 404

        new_quantity = product["quantity"] + quantity if tx_type == "IN" else product["quantity"] - quantity
        if new_quantity < 0:
            return jsonify({"error": "Cannot create negative stock"}), 400

        TransactionModel.update_product_quantity(product_id, new_quantity)
        tx_id = TransactionModel.create(product_id=product_id, tx_type=tx_type, quantity=quantity)

        return jsonify({
            "message": "Transaction recorded",
            "transaction_id": tx_id,
            "product_id": product_id,
            "new_quantity": new_quantity,
        }), 201
