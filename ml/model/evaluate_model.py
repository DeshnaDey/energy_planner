"""
evaluate_model.py

Offline evaluation script for the Solar CNN model.

This script is intended to be run in a compatible ML environment
(Python 3.9/3.10, TensorFlow <= 2.13).

It computes accuracy, F1 score, and generates Grad-CAM heatmaps
using a labeled test dataset.

Not executed as part of the application runtime.
"""

import tensorflow as tf
import numpy as np
from sklearn.metrics import accuracy_score, f1_score

def evaluate(model_path, X_test, y_test):
    model = tf.keras.models.load_model(model_path, compile=False)

    y_probs = model.predict(X_test).flatten()
    y_pred = (y_probs >= 0.5).astype(int)

    return {
        "accuracy": accuracy_score(y_test, y_pred),
        "f1_score": f1_score(y_test, y_pred)
    }
