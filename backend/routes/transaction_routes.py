"""Transaction routes."""
from flask import Blueprint

from backend.controllers.auth_controller import token_required
from backend.controllers.transaction_controller import TransactionController

transaction_bp = Blueprint("transaction_bp", __name__)


@transaction_bp.get("/transactions")
@token_required
def get_transactions():
    return TransactionController.get_transactions()


@transaction_bp.post("/transactions")
@token_required
def add_transaction():
    return TransactionController.add_transaction()
