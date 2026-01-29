# Assumptions and Limitations

This document lists the assumptions made in the SOLARSCOPE system and their implications.

---

## Assumptions

### 1. Image Quality
- Rooftop images are reasonably clear
- Panels are not fully occluded
- Resolution is sufficient for visual analysis

---

### 2. Solar Panel Characteristics
- Average panel efficiency is assumed (~18%)
- Panels are assumed to be standard rooftop installations
- Orientation and tilt are not explicitly modeled

---

### 3. Sunlight Availability
- Average sun hours are used
- Weather variations are abstracted
- Seasonal effects are not modeled in detail

---

### 4. Electricity Consumption
- Consumption is estimated using statistical rules
- No smart meter data is required
- User-provided or inferred metadata is assumed accurate

---

### 5. Prediction Uncertainty
- All predictions are probabilistic
- Tradable surplus is capped to reduce risk
- Grid acts as fallback for mismatches

---

## Limitations

- Not suitable for real-time billing
- Not suitable for precise energy accounting
- Accuracy depends on image quality and assumptions
- Does not replace physical grid infrastructure

---

## Justification

These assumptions are acceptable because the system is intended for:
- Planning
- Optimization
- Feasibility analysis
- Open innovation and hackathon use

---

## Transparency Statement

All assumptions are explicitly stated to avoid overclaiming accuracy or capability.
