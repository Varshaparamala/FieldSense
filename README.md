# 🌿 FieldSense

Tomato leaf disease screening with a heatmap explanation and a weather-based risk estimate.

## Features
- Disease prediction from a leaf photo (MobileNetV3, PyTorch)
- Grad-CAM heatmap showing which areas influenced the result
- Basic care advice and top 3 matches
- Live weather by city (Open-Meteo)
- Rule-based weather risk and soil notes
- Website built with Flask, HTML, CSS and JavaScript

## Run it
    pip install -r requirements.txt
    python train.py data
    python web.py

Then open http://localhost:5000

## Data
Tomato images from the [PlantVillage dataset](https://github.com/spMohanty/PlantVillage-Dataset). Put one folder per class inside `data/`. The dataset and trained model are not included in this repository.

## Limitations
- Trained on plain-background photos, so accuracy on field photos is likely lower.
- Only knows tomato leaves.
- Weather risk rules are approximate, not a trained model.
- A screening aid, not a confirmed diagnosis.
