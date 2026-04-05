"""Product routes."""
from flask import Blueprint

from backend.controllers.auth_controller import token_required
from backend.controllers.product_controller import ProductController

product_bp = Blueprint("product_bp", __name__)


@product_bp.get("/products")
@token_required
def get_products():
    return ProductController.get_products()


@product_bp.post("/products")
@token_required
def add_product():
    return ProductController.add_product()


@product_bp.put("/products/<int:product_id>")
@token_required
def update_product(product_id: int):
    return ProductController.update_product(product_id)


@product_bp.delete("/products/<int:product_id>")
@token_required
def delete_product(product_id: int):
    return ProductController.delete_product(product_id)
