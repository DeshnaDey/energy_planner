# backend/routes/prediction.py

from flask import Blueprint, request, jsonify
import cv2
import numpy as np

from ml.predict_solar import is_solar_present
from ml.energy_estimation import estimate_energy_generation
from ml.consumption_model import estimate_consumption
from backend.database.storage import save_record

prediction_bp = Blueprint("prediction", __name__)

@prediction_bp.route("/predict", methods=["POST"])
def predict():
    """
    Input:
    - image file
    - metadata (JSON)
    """

    # --- Load image ---
    file = request.files["image"]
    img_bytes = file.read()
    img_array = np.frombuffer(img_bytes, np.uint8)
    image = cv2.imdecode(img_array, cv2.IMREAD_COLOR)

    # --- Metadata ---
    meta = request.form
    building_id = meta.get("building_id", "unknown")

    # --- CNN: solar presence ---
    solar_present, confidence = is_solar_present(image)

    panel_area = 0
    generation = 0

    if solar_present:
        # Placeholder: OpenCV panel area detection
        panel_area = meta.get("panel_area_sq_m", 0)
        panel_area = float(panel_area)

        generation = estimate_energy_generation(
            panel_area_sq_m=panel_area,
            avg_sun_hours=float(meta.get("avg_sun_hours", 5))
        )

    # --- Consumption ---
    consumption = estimate_consumption(
        building_type=meta.get("building_type", "residential"),
        occupants=int(meta.get("occupants", 4)),
        appliance_level=meta.get("appliance_level", "medium"),
        area_sq_m=float(meta.get("area_sq_m", 100))
    )

    surplus = round(generation - consumption, 2)

    result = {
        "building_id": building_id,
        "solar_present": solar_present,
        "confidence": round(confidence, 3),
        "panel_area_sq_m": panel_area,
        "generation_kwh": generation,
        "consumption_kwh": consumption,
        "surplus_kwh": surplus
    }

    save_record(result)

    return jsonify(result)
