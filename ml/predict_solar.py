import tensorflow as tf
import numpy as np
import cv2
import os

# -----------------------------
# Config
# -----------------------------
IMG_SIZE = 224
MODEL_PATH = os.path.join(
    os.path.dirname(__file__),
    "model",
    "Solar_CNN.h5"
)

# -----------------------------
# Load model once
# -----------------------------
model = tf.keras.models.load_model(
    MODEL_PATH,
    compile=False
)

print("Solar CNN model loaded")

# -----------------------------
# Image preprocessing
# -----------------------------
def preprocess_image(image_path):
    """
    Load and preprocess an image for CNN inference.
    """
    img = cv2.imread(image_path)

    if img is None:
        raise ValueError(f"Could not read image: {image_path}")

    img = cv2.cvtColor(img, cv2.COLOR_BGR2RGB)
    img = cv2.resize(img, (IMG_SIZE, IMG_SIZE))
    img = img / 255.0

    return np.expand_dims(img, axis=0)

# -----------------------------
# Prediction function
# -----------------------------
def predict_solar(image_path, threshold=0.5):
    """
    Predict whether a rooftop contains solar panels.

    Returns:
        dict {
            "label": "solar_present" | "no_solar",
            "confidence": float
        }
    """
    img_array = preprocess_image(image_path)

    prob = float(model.predict(img_array)[0][0])

    label = "solar_present" if prob >= threshold else "no_solar"

    return {
        "label": label,
        "confidence": prob
    }

# -----------------------------
# CLI usage (optional)
# -----------------------------
if __name__ == "__main__":
    test_image = "sample_rooftop.jpg"  # replace with your image

    result = predict_solar(test_image)

    print("Prediction:", result["label"])
    print("Confidence:", round(result["confidence"], 3))
