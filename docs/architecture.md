# System Architecture

This document describes the logical architecture of the SOLARSCOPE platform.

---

## Architecture Overview

SOLARSCOPE follows a **layered architecture**, separating vision, intelligence, and planning concerns.

---

## Architecture Layers

### 1. Input Layer
- Satellite images
- Drone images
- Metadata (location, building type, area)

---

### 2. Vision Layer
**CNN Module**
- Purpose: detect presence of solar panels
- Output: binary decision + confidence

**OpenCV Module**
- Purpose: geometric estimation of panel area
- Output: panel area in square meters

---

### 3. Energy Intelligence Layer
- Energy generation estimation (physics-based)
- Consumption estimation (rule-based)
- Surplus / deficit computation
- Safety buffer application

---

### 4. Planning Layer
- Classification of sellers and buyers
- P2P energy matching (conceptual)
- Grid load planning and optimization

---

### 5. Interface Layer (Planned)
- API endpoints
- Dashboard and visualizations
- Heatmaps and summaries

---

## Deployment Architecture

- CNN trained offline in Google Colab
- Trained model stored as `.h5` file
- Runtime system performs inference only
- No training occurs in production

---

## Design Choices

- CNN used only where learning is required
- OpenCV used for explainable geometry
- No dependency on IoT or smart meters
- Modular design for scalability

---

## Non-Goals

- Real-time grid control
- Billing or tariff enforcement
- Physical power switching

---

## Summary

SOLARSCOPE is designed as an **AI-assisted decision-support system**, not a grid replacement.
