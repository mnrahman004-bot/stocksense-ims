"""Product controller."""
from flask import jsonify, request

from backend.models.product_model import ProductModel


class ProductController:
    """Handles product CRUD endpoints."""

    @staticmethod
    def get_products():
        category = request.args.get("category")
        products = ProductModel.list_all(category=category)
        return jsonify(products)

    @staticmethod
    def add_product():
        data = request.get_json(silent=True) or {}
        required = ["name", "category", "price", "quantity"]
        missing = [field for field in required if field not in data]
        if missing:
            return jsonify({"error": f"Missing fields: {', '.join(missing)}"}), 400

        product_id = ProductModel.create(
            name=data["name"].strip(),
            category=data["category"].strip(),
            price=float(data["price"]),
            quantity=int(data["quantity"]),
        )
        return jsonify({"message": "Product added", "id": product_id}), 201

    @staticmethod
    def update_product(product_id: int):
        data = request.get_json(silent=True) or {}
        product = ProductModel.get_by_id(product_id)
        if not product:
            return jsonify({"error": "Product not found"}), 404

        updated_rows = ProductModel.update(
            product_id=product_id,
            name=data.get("name", product["name"]),
            category=data.get("category", product["category"]),
            price=float(data.get("price", product["price"])),
            quantity=int(data.get("quantity", product["quantity"])),
        )
        if updated_rows == 0:
            return jsonify({"error": "No changes applied"}), 400
        return jsonify({"message": "Product updated"})

    @staticmethod
    def delete_product(product_id: int):
        deleted_rows = ProductModel.delete(product_id)
        if deleted_rows == 0:
            return jsonify({"error": "Product not found"}), 404
        return jsonify({"message": "Product deleted"})
