"""FieldSense website. Run: python web.py, then open http://localhost:5000"""
import base64
import io
import math
import os

from flask import Flask, jsonify, render_template, request
from PIL import Image

from advice import advice_for, pretty
from model import load_model, predict_with_cam
from risk import soil_notes, weather_risk
from weather import fetch_weather

app = Flask(__name__)
app.config["MAX_CONTENT_LENGTH"] = 10 * 1024 * 1024
loaded = load_model() if os.path.exists("fieldsense.pt") else None


def data_url(image):
    buf = io.BytesIO()
    image.save(buf, "JPEG", quality=90)
    return "data:image/jpeg;base64," + base64.b64encode(buf.getvalue()).decode()


@app.get("/")
def home():
    return render_template("index.html")


@app.post("/predict")
def predict():
    if loaded is None:
        return jsonify(error="No trained model found. Run train.py first."), 503
    model, classes = loaded
    try:
        image = Image.open(request.files["photo"].stream).convert("RGB")
    except (KeyError, OSError, Image.DecompressionBombError):
        return jsonify(error="Please choose a JPG or PNG image."), 400
    image.thumbnail((800, 800))
    probs, overlay = predict_with_cam(model, image)
    order = probs.argsort()[::-1]
    top = int(order[0])
    sure = bool(probs[top] >= 0.6)
    return jsonify(
        sure=sure,
        name=pretty(classes[top]),
        advice=advice_for(classes[top]) if sure else [],
        top=[{"name": pretty(classes[i]), "p": float(probs[i])} for i in order[:3]],
        heatmap=data_url(overlay))


@app.get("/weather")
def weather():
    try:
        return jsonify(fetch_weather(request.args.get("city", "")))
    except ValueError:
        return jsonify(error="City not found."), 404
    except (OSError, KeyError):
        return jsonify(error="Could not get weather. Enter values by hand."), 502


@app.post("/risk")
def risk():
    d = request.get_json(silent=True) or {}
    try:
        v = [float(d[k]) for k in ("temp", "humidity", "rain", "ph", "moisture")]
    except (KeyError, TypeError, ValueError):
        v = []
    if not v or not all(map(math.isfinite, v)):
        return jsonify(error="Fill in all five values."), 400
    return jsonify(risk=weather_risk(*v[:3]), notes=soil_notes(*v[3:]))


if __name__ == "__main__":
    app.run(port=5000)
