# backend/routes/surplus.py

from flask import Blueprint, jsonify
from backend.database.storage import load_data

surplus_bp = Blueprint("surplus", __name__)

@surplus_bp.route("/surplus", methods=["GET"])
def get_surplus_list():
    """
    Returns all buildings classified as sellers or buyers.
    """

    data = load_data()

    sellers = []
    buyers = []

    for record in data:
        if record["surplus_kwh"] > 0:
            sellers.append(record)
        else:
            buyers.append(record)

    return jsonify({
        "sellers": sellers,
        "buyers": buyers
    })
