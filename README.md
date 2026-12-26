# FieldSense (version 1: tomato)

Leaf photo -> disease prediction -> Grad-CAM heatmap -> advice, plus a
rule-based weather risk estimate and soil notes.

## Setup
    pip install -r requirements.txt

## Get data
Download the PlantVillage dataset (for example from Kaggle). Copy only the
tomato folders into `data/`, one folder per class:

    data/
      Tomato___Early_blight/
      Tomato___Late_blight/
      Tomato___Leaf_Mold/
      Tomato___healthy/
      ...

## Train, then run
    python train.py data
    streamlit run app.py

Training is slow on a CPU; a free GPU notebook such as Google Colab helps.

## Accuracy report
    python evaluate.py data

## Live weather
Uses Open-Meteo (free for non-commercial use); needs internet.

## Limitations
- No trained model is included.
- PlantVillage photos have plain backgrounds; field accuracy will be lower.
  Report a separate result on real field photos.
- The model only knows tomato leaves. It will still label other pictures.
- Risk thresholds are approximate and need checking against local guidance.
- Do not report an accuracy figure you have not measured yourself.

## Website
    python web.py
Then open http://localhost:5000
