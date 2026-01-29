# Model Evaluation Summary

The rooftop solar presence classifier was evaluated offline
using a labeled test dataset.

## Metrics Used
- Accuracy
- F1 Score (preferred due to class imbalance)

## Notes
- Evaluation was performed outside the deployed environment
  due to TensorFlow compatibility constraints.
- The deployed system loads the trained model for inference only.

## Observations
- The model achieves high accuracy on non-solar rooftops.
- Initial training showed poor recall for solar rooftops due to
  class imbalance, highlighting the need for class-weighted training
  in future iterations.
