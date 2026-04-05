"""Report routes."""
from flask import Blueprint

from backend.controllers.auth_controller import token_required
from backend.controllers.report_controller import ReportController

report_bp = Blueprint("report_bp", __name__)


@report_bp.get("/dashboard")
@token_required
def dashboard():
    return ReportController.dashboard()


@report_bp.get("/reports/export")
@token_required
def export_csv():
    return ReportController.export_csv()
