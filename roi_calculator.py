"""
roi_calculator.py
Financial modelling for property investment opportunities.
"""


def calculate_roi(price: int, dev_cost: int, est_sale: int) -> dict:
    total_investment = price + dev_cost
    gross_profit = est_sale - total_investment
    roi_percent = (gross_profit / total_investment) * 100

    return {
        "purchase_price": price,
        "dev_cost": dev_cost,
        "total_investment": total_investment,
        "est_sale_value": est_sale,
        "gross_profit": gross_profit,
        "roi_percent": round(roi_percent, 2)
    }


def check_zoning_eligibility(property: dict) -> dict:
    """
    Simulated zoning check based on suburb rules.
    In production: hit NSW Planning Portal API.
    """
    ZONING_RULES = {
        "R1 General Residential":      {"duplex_allowed": True,  "min_lot": 500, "granny_flat": True},
        "R2 Low Density Residential":  {"duplex_allowed": True,  "min_lot": 600, "granny_flat": True},
        "R3 Medium Density Residential":{"duplex_allowed": True, "min_lot": 500, "granny_flat": True},
        "R4 High Density Residential": {"duplex_allowed": False, "min_lot": 400, "granny_flat": False},
    }

    zoning = property.get("zoning", "R2 Low Density Residential")
    rules = ZONING_RULES.get(zoning, ZONING_RULES["R2 Low Density Residential"])
    land_size = property.get("land_size", 0)

    subdivision_ok = land_size >= rules["min_lot"] and rules["duplex_allowed"]

    return {
        "zoning": zoning,
        "duplex_allowed": rules["duplex_allowed"],
        "min_lot_required": rules["min_lot"],
        "lot_size": land_size,
        "subdivision_eligible": subdivision_ok,
        "granny_flat_allowed": rules["granny_flat"],
        "zoning_risk": "Low" if subdivision_ok else "High - lot too small or zoning mismatch"
    }


def recommend_strategy(property: dict, zoning_info: dict) -> str:
    land = property.get("land_size", 0)
    price = property.get("price", 0)

    if zoning_info["subdivision_eligible"] and land >= 600:
        return "Duplex Subdivision"
    elif zoning_info["subdivision_eligible"] and land >= 500:
        return "Knockdown Rebuild + Duplex"
    elif zoning_info["granny_flat_allowed"]:
        return "Renovation + Granny Flat Addition"
    else:
        return "Standard Renovation Flip"
