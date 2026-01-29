def estimate_energy_generation(
    panel_area_sq_m,
    panel_efficiency=0.18,
    avg_sun_hours=5.0,
    system_loss_factor=0.85
):
    """
    Estimates daily solar energy generation in kWh.

    Parameters:
    - panel_area_sq_m: total detected solar panel area (m²)
    - panel_efficiency: typical efficiency (default 18%)
    - avg_sun_hours: average effective sunlight hours per day
    - system_loss_factor: losses due to inverter, dust, wiring, etc.

    Returns:
    - estimated daily energy generation (kWh)
    """

    if panel_area_sq_m <= 0:
        return 0.0

    energy = (
        panel_area_sq_m
        * panel_efficiency
        * avg_sun_hours
        * system_loss_factor
    )

    return round(energy, 2)
