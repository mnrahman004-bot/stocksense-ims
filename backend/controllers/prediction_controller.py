"""Prediction controller."""
from flask import jsonify

from backend.ml.prediction import predict_product_demand


class PredictionController:
    """Handles AI demand prediction endpoint."""

    @staticmethod
    def predict(product_id: int):
        result = predict_product_demand(product_id)
        return jsonify(result)
