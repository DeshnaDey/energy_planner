# backend/services/pricing_engine.py

def estimate_price_per_kwh(base_rate=5.0, surplus_level="medium"):
    """
    Estimates price per kWh for planning purposes.

    base_rate: nominal grid tariff (₹/kWh)
    surplus_level: low | medium | high
    """

    multiplier = {
        "low": 1.1,
        "medium": 1.0,
        "high": 0.9
    }.get(surplus_level, 1.0)

    return round(base_rate * multiplier, 2)


def value_energy_trade(energy_kwh, price_per_kwh):
    """
    Calculates value of a planned energy trade.
    """

    return round(energy_kwh * price_per_kwh, 2)
