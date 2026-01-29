# backend/services/matching_engine.py

def match_sellers_buyers(sellers, buyers, safety_factor=0.75):
    """
    Matches surplus producers with deficit consumers.

    This is a planning-level matching engine, not real trading.
    """

    matches = []

    for seller in sellers:
        available = seller["surplus_kwh"] * safety_factor

        for buyer in buyers:
            if available <= 0:
                break

            demand = abs(buyer["surplus_kwh"])
            transfer = min(available, demand)

            matches.append({
                "from": seller["building_id"],
                "to": buyer["building_id"],
                "energy_kwh": round(transfer, 2)
            })

            available -= transfer

    return matches
