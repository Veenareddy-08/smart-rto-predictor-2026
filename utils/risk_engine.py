import pandas as pd

from utils.address_validator import validate_address
from utils.recommendations import get_recommendations

df = pd.read_csv("data/rto_data.csv")


def calculate_risk(
    pincode,
    payment,
    orders,
    previous_rto,
    address
):

    score = 0

    row = df[df["pincode"] == int(pincode)]

    if not row.empty:

        rto_rate = (
            row.iloc[0]["rto_orders"] /
            row.iloc[0]["total_orders"]
        ) * 100

        if rto_rate > 25:
            score += 40

        elif rto_rate > 10:
            score += 20

    if payment == "COD":
        score += 20

    if orders > 0:

        customer_rto_rate = (
            previous_rto / orders
        ) * 100

        if customer_rto_rate > 30:
            score += 30

        elif customer_rto_rate > 10:
            score += 15

    address_score, warnings = validate_address(address)

    if address_score < 60:
        score += 20

    if score >= 70:
        level = "HIGH"

    elif score >= 40:
        level = "MEDIUM"

    else:
        level = "LOW"

    recommendations = get_recommendations(level)

    return {
        "score": score,
        "level": level,
        "warnings": warnings,
        "recommendations": recommendations
    }