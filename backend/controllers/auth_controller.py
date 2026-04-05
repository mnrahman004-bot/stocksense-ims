"""Authentication controller."""
import os
from functools import wraps

import bcrypt
from flask import jsonify, request

from backend.models.user_model import UserModel


class AuthController:
    """Handles login and auth checks."""

    @staticmethod
    def login():
        data = request.get_json(silent=True) or {}
        username = data.get("username", "").strip()
        password = data.get("password", "")

        if not username or not password:
            return jsonify({"error": "username and password are required"}), 400

        user = UserModel.find_by_username(username)
        if not user:
            return jsonify({"error": "Invalid credentials"}), 401

        is_valid = bcrypt.checkpw(password.encode("utf-8"), user["password_hash"].encode("utf-8"))
        if not is_valid:
            return jsonify({"error": "Invalid credentials"}), 401

        token = bcrypt.hashpw(
            f"{user['id']}:{user['username']}:{os.getenv('SECRET_KEY', 'dev-secret')}".encode("utf-8"),
            bcrypt.gensalt(),
        ).decode("utf-8")

        return jsonify(
            {
                "message": "Login successful",
                "token": token,
                "user": {"id": user["id"], "username": user["username"]},
            }
        )


def token_required(handler):
    """Simple token guard for protected endpoints."""

    @wraps(handler)
    def wrapper(*args, **kwargs):
        auth_header = request.headers.get("Authorization", "")
        if not auth_header.startswith("Bearer "):
            return jsonify({"error": "Missing bearer token"}), 401

        token = auth_header.replace("Bearer ", "", 1).strip()
        if len(token) < 20:
            return jsonify({"error": "Invalid token"}), 401

        return handler(*args, **kwargs)

    return wrapper
