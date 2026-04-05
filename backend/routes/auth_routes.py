"""Authentication routes."""
from flask import Blueprint

from backend.controllers.auth_controller import AuthController

auth_bp = Blueprint("auth_bp", __name__)


@auth_bp.post("/login")
def login():
    return AuthController.login()
