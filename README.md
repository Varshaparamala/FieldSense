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

## Results
Tested on 2,728 PlantVillage images held out from training (2 epochs).

| Class | Correct | Accuracy |
|---|---|---|
| Bacterial spot | 310/320 | 96.9% |
| Early blight | 143/150 | 95.3% |
| Late blight | 275/287 | 95.8% |
| Leaf mold | 143/143 | 100.0% |
| Septoria leaf spot | 254/266 | 95.5% |
| Spider mites | 222/252 | 88.1% |
| Target spot | 158/211 | 74.9% |
| Yellow leaf curl virus | 792/804 | 98.5% |
| Mosaic virus | 56/56 | 100.0% |
| Healthy | 239/239 | 100.0% |
| **Overall** | **2592/2728** | **95.0%** |

These are dataset results, not field accuracy. Target spot is the weakest class.

## Limitations
- Trained on plain-background photos, so accuracy on field photos is likely lower.
- Only knows tomato leaves.
- Weather risk rules are approximate, not a trained model.
- A screening aid, not a confirmed diagnosis.
