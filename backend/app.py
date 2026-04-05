"""Flask application factory and route registration."""
import os

from flask import Flask, jsonify, send_from_directory

from backend.config.db import test_connection
from backend.routes.auth_routes import auth_bp
from backend.routes.prediction_routes import prediction_bp
from backend.routes.product_routes import product_bp
from backend.routes.report_routes import report_bp
from backend.routes.transaction_routes import transaction_bp


def create_app() -> Flask:
    """Create and configure the Flask app."""
    base_dir = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    frontend_pages = os.path.join(base_dir, "frontend", "pages")
    frontend_assets = os.path.join(base_dir, "frontend", "assets")

    app = Flask(
        __name__,
        static_folder=frontend_assets,
        static_url_path="/assets",
    )
    app.config["SECRET_KEY"] = os.getenv("SECRET_KEY", "stocksense-dev-secret")

    app.register_blueprint(auth_bp, url_prefix="/api")
    app.register_blueprint(product_bp, url_prefix="/api")
    app.register_blueprint(transaction_bp, url_prefix="/api")
    app.register_blueprint(report_bp, url_prefix="/api")
    app.register_blueprint(prediction_bp, url_prefix="/api")

    @app.get("/")
    def root_page():
        return send_from_directory(frontend_pages, "login.html")

    @app.get("/pages/<path:filename>")
    def serve_pages(filename):
        return send_from_directory(frontend_pages, filename)

    @app.get("/api/health")
    def health_check():
        ok, message = test_connection()
        status = 200 if ok else 500
        return jsonify({"ok": ok, "message": message}), status

    return app


app = create_app()

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=int(os.getenv("PORT", "5000")), debug=True)
