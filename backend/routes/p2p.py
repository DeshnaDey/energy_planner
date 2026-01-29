# backend/routes/p2p.py

from flask import Blueprint, jsonify
from backend.database.storage import load_data

p2p_bp = Blueprint("p2p", __name__)

@p2p_bp.route("/p2p-plan", methods=["GET"])
def p2p_plan():
    """
    Generates a simple P2P energy allocation plan.
    """

    data = load_data()

    sellers = [r for r in data if r["surplus_kwh"] > 0]
    buyers  = [r for r in data if r["surplus_kwh"] < 0]

    plans = []

    for seller in sellers:
        available = seller["surplus_kwh"] * 0.75  # safety buffer

        for buyer in buyers:
            if available <= 0:
                break

            demand = abs(buyer["surplus_kwh"])
            transfer = min(available, demand)

            plans.append({
                "from": seller["building_id"],
                "to": buyer["building_id"],
                "energy_kwh": round(transfer, 2)
            })

            available -= transfer

    return jsonify(plans)
