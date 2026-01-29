# ml/consumption_model.py

def estimate_consumption(
    building_type="residential",
    occupants=4,
    appliance_level="medium",
    area_sq_m=100
):
    """
    Estimates daily electricity consumption in kWh.

    Parameters:
    - building_type: residential | commercial | institutional
    - occupants: number of people (for residential)
    - appliance_level: low | medium | high
    - area_sq_m: built-up area in square meters

    Returns:
    - estimated daily consumption (kWh)
    """

    # --- Base load (kWh/day) ---
    if building_type == "residential":
        base_load = 5
    elif building_type == "commercial":
        base_load = 12
    else:  # institutional / others
        base_load = 10

    # --- Occupancy load ---
    occupancy_load = occupants * 2

    # --- Appliance multiplier ---
    appliance_factor = {
        "low": 0.8,
        "medium": 1.0,
        "high": 1.3
    }.get(appliance_level, 1.0)

    # --- Area-based adjustment ---
    area_factor = max(area_sq_m / 100, 0.7)

    consumption = (base_load + occupancy_load) * appliance_factor * area_factor

    return round(consumption, 2)
