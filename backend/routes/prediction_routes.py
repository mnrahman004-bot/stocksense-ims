"""Prediction routes."""
from flask import Blueprint

from backend.controllers.auth_controller import token_required
from backend.controllers.prediction_controller import PredictionController

prediction_bp = Blueprint("prediction_bp", __name__)


@prediction_bp.get("/predict/<int:product_id>")
@token_required
def predict(product_id: int):
    return PredictionController.predict(product_id)
