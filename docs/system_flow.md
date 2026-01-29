# System Flow

This document explains the end-to-end flow of the SOLARSCOPE t system from image input to energy planning output.

---

## High-Level Flow

1. Rooftop image of an area is provided (satellite or drone)
2. CNN checks whether a solar panel is present
3. If solar is present, OpenCV estimates panel area
4. Solar energy generation is estimated
5. Electricity consumption is estimated
6. Surplus or deficit is calculated
7. Tradable surplus is capped to handle uncertainty
8. Output is used for P2P energy planning and grid optimization

---

## Detailed Flow

### 1. Image Input
- Input: rooftop image (RGB)
- Source: satellite imagery or drone imagery
- Purpose: visual analysis of rooftops

---

### 2. Solar Presence Detection (CNN)
- Model: ResNet50-based binary classifier
- Output:
  - Solar present (True / False)
  - Confidence score

If solar is not present, the pipeline stops and the building is treated as a consumer.

---

### 3. Solar Panel Area Estimation (OpenCV)
- Executed only if solar is present
- Uses:
  - Color filtering
  - Edge detection
  - Contour detection
- Output:
  - Total panel area (m²)

---

### 4. Energy Generation Estimation
- Uses physics-based estimation
- Inputs:
  - Panel area
  - Panel efficiency
  - Average sun hours
  - System loss factor
- Output:
  - Estimated daily energy generation (kWh)

---

### 5. Electricity Consumption Estimation
- Rule-based estimation (no smart meters)
- Inputs:
  - Building type
  - Number of occupants
  - Appliance usage level
  - Built-up area
- Output:
  - Estimated daily consumption (kWh)

---

### 6. Surplus / Deficit Calculation
Surplus = Generation − Consumption


- Positive surplus → potential seller
- Negative surplus → potential buyer

---

### 7. Uncertainty Handling
- Tradable energy is capped (typically 75% of surplus)
- Prevents over-commitment due to prediction errors
- Grid acts as fallback

---

### 8. Planning Output
- Identifies surplus and deficit zones
- Enables peer-to-peer energy planning
- Helps distributors optimize grid load

---

## Key Principle

All calculations are **predictive and planning-grade**, not real-time or billing-grade.
