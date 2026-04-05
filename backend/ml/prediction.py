"""Machine-learning logic for stock demand prediction."""
from datetime import datetime

import numpy as np
from sklearn.linear_model import LinearRegression

from backend.config.db import get_cursor


def _date_to_ordinal(date_value):
    """Convert date/datetime to ordinal number for regression."""
    if isinstance(date_value, datetime):
        return date_value.date().toordinal()
    if hasattr(date_value, "toordinal"):
        return date_value.toordinal()
    return datetime.strptime(str(date_value), "%Y-%m-%d").date().toordinal()


def predict_product_demand(product_id: int) -> dict:
    """Train linear regression on OUT transactions and forecast next quantity."""
    with get_cursor() as cursor:
        cursor.execute(
            "SELECT date, quantity FROM transactions "
            "WHERE product_id=%s AND type='OUT' ORDER BY date ASC",
            (product_id,),
        )
        history = cursor.fetchall()

    if len(history) < 2:
        return {
            "product_id": product_id,
            "predicted_quantity": 0,
            "trend": "insufficient_data",
            "message": "Not enough OUT transactions to build a model",
        }

    x_values = np.array([_date_to_ordinal(item["date"]) for item in history]).reshape(-1, 1)
    y_values = np.array([item["quantity"] for item in history])

    model = LinearRegression()
    model.fit(x_values, y_values)

    future_day = np.array([[x_values[-1][0] + 1]])
    prediction = max(0, float(model.predict(future_day)[0]))

    trend = "increasing" if model.coef_[0] >= 0 else "decreasing"

    return {
        "product_id": product_id,
        "predicted_quantity": round(prediction, 2),
        "trend": trend,
    }
