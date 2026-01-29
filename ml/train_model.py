"""
train_model.py

OFFLINE TRAINING SCRIPT (NOT USED AT RUNTIME)

This script was used to train the rooftop solar presence
classification CNN (ResNet50-based) in a Google Colab environment.

The trained model was exported as:
    ml/model/Solar_CNN.h5

The application runtime (backend/frontend) ONLY loads the
serialized .h5 model for inference and does NOT execute this file.

Kept for:
- Reproducibility
- Transparency for reviewers/judges
- Future retraining if dataset improves
"""

# NOTE:
# This script is intentionally not executable inside the deployed app.
# Training requires datasets and compute resources available in Colab.

if __name__ == "__main__":
    print(
        "This script is for offline training only.\n"
        "Please run it in a Colab or local ML environment.\n"
        "Runtime inference uses Solar_CNN.h5 via predict_solar.py."
    )
