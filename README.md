# SOLARSCOPE  
### AI-Driven Solar Surplus Estimation & P2P Energy Planning

SOLARSCOPE is an open-innovation project that uses **computer vision and AI-based estimation** to identify rooftop solar installations, estimate energy generation and consumption at a community level, and enable **peer-to-peer (P2P) energy planning** for power distributors.

The system is designed as a **decision-support and planning tool**, not a real-time billing or grid-control system.

---

## 🌍 Problem Statement

Power distributors and urban planners lack scalable, low-cost ways to:
- Identify where rooftop solar panels exist
- Estimate how much energy is being generated
- Predict surplus and deficit zones before power distribution
- Plan local energy sharing without deploying smart meters everywhere

Current approaches rely on:
- Manual surveys
- Hardware-heavy IoT deployments
- Post-distribution measurements

These methods are slow, expensive, and difficult to scale.

---

## 💡 Solution Overview

GridSight combines:
- **CNN-based image classification** to detect the presence of rooftop solar panels
- **OpenCV-based geometric analysis** to estimate panel area
- **Physics-based energy estimation** to calculate generation
- **Rule-based consumption modeling** to estimate demand
- **Surplus/deficit analysis** to support P2P energy planning

The system predicts surplus **before** power distribution, allowing distributors to plan energy flow proactively instead of reacting afterward.

---

## 🧠 System Architecture

Rooftop Image
↓
CNN (Solar Presence Detection)
↓
If Solar Present
↓
OpenCV Panel Area Estimation
↓
Energy Generation Estimation
↓
Consumption Estimation
↓
Surplus / Deficit Calculation
↓
P2P Energy Planning (Capped Trades)
↓
Grid Load Optimization (Planning)


---

## 🛠️ Tech Stack

### Machine Learning & Vision
- TensorFlow / Keras
- ResNet50 (transfer learning)
- OpenCV

### Backend (Planned Integration)
- Python
- Flask / API-based architecture

### Frontend (Planned)
- Web dashboard for visualization
- Maps for surplus/deficit heatmaps

### Development Workflow
- Google Colab (model training & experimentation)
- Antigravity repository (final integration & deployment)

---

## 📁 Repository Structure

cnn-p2p-energy-planner/
├── ml/
│ ├── model/
│ │ └── Solar_CNN.h5 # Trained CNN (binary, not human-readable)
│ ├── predict_solar.py # CNN inference (solar present / absent)
│ ├── energy_estimation.py # Solar energy generation formulas
│ ├── consumption_model.py # Rule-based demand estimation
│ └── train_model.py # Offline training documentation
│
├── backend/ # API integration (planned)
├── frontend/ # UI/dashboard (planned)
└── README.md


---

## 📐 Core Calculations (Summary)

### Solar Energy Generation
Energy (kWh/day) =
Panel Area (m²) × Panel Efficiency × Sun Hours × System Loss Factor


### Electricity Consumption
Consumption =
(Base Load + Occupancy Load) × Appliance Factor × Area Factor


### Surplus / Deficit
Surplus = Generated Energy − Estimated Consumption


### Tradable Energy (Safety Buffer)
Tradable Surplus = Surplus × 0.75


---

## 🎯 Key Design Decisions

- **CNNs are used only for semantic understanding** (solar present or not)
- **OpenCV is used for explainable geometric measurement**
- No smart meters or IoT devices are required
- Predictions are **planning-grade**, not real-time
- The grid acts as a fallback for uncertainty

---

## 🚫 What This Project Is NOT

- ❌ Not a real-time energy trading platform
- ❌ Not a billing or metering system
- ❌ Not a grid control or switching system
- ❌ Not claiming exact energy values

---

## ✅ What This Project IS

- ✔ A scalable planning and optimization tool
- ✔ An AI-assisted energy intelligence layer
- ✔ Suitable for utilities, campuses, housing societies, and city planners
- ✔ An open-innovation, hackathon-ready solution

---

## 🧪 Model Training

The CNN model was trained **offline in Google Colab** using a labeled rooftop image dataset.
The trained model was exported as a `.h5` file and integrated into this repository for inference only.

Training code is documented but **not executed at runtime**.

---

## 📌 Future Scope

- CNN-based segmentation for higher accuracy area estimation
- Weather-aware generation modeling
- Integration with GIS systems
- Real-time data fusion (where available)
- Policy and incentive planning tools

---

## 👥 Target Users

- Power distribution companies
- Urban planners and municipalities
- Renewable energy startups
- Campus and housing society administrators

---

## 🏁 Conclusion

SOLARSCOPE demonstrates how **AI + computer vision + physics-based modeling** can be combined to create a scalable, explainable, and practical approach to solar energy planning—without relying on extensive hardware deployment.

---

*This project was developed as part of an open innovation / hackathon-style exploration of sustainable energy systems.*
