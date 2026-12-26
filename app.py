import os

import streamlit as st
from PIL import Image

from advice import advice_for, pretty
from model import load_model, predict_with_cam
from risk import soil_notes, weather_risk
from weather import fetch_weather

st.set_page_config(page_title="FieldSense", page_icon="🌿")
st.title("🌿 FieldSense")
st.caption("Tomato leaf check. A screening aid, not a confirmed diagnosis.")

if not os.path.exists("fieldsense.pt"):
    st.error("No trained model found. Run train.py first (see README).")
    st.stop()

model, classes = st.cache_resource(load_model)()
for key, value in {"temp": 26.0, "humidity": 70.0, "rain": 0.0}.items():
    st.session_state.setdefault(key, value)

leaf_tab, weather_tab = st.tabs(["Leaf check", "Weather and soil"])

with leaf_tab:
    file = st.file_uploader("Leaf photo", type=["jpg", "jpeg", "png"])
    if file:
        image = Image.open(file).convert("RGB")
        probs, overlay = predict_with_cam(model, image)
        order = probs.argsort()[::-1]
        top = int(order[0])

        left, right = st.columns(2)
        left.image(image, caption="Your photo")
        right.image(overlay, caption="Red areas influenced the prediction most")

        if probs[top] < 0.6:
            st.warning(f"Not sure. Try a clearer photo or ask an expert.")
        else:
            st.subheader(pretty(classes[top]))
            for tip in advice_for(classes[top]):
                st.write(f"- {tip}")

        st.write("**Top matches (model confidence)**")
        for i in order[:3]:
            st.progress(float(probs[i]), text=f"{pretty(classes[i])}: {probs[i]:.0%}")


def load_city():
    try:
        w = fetch_weather(st.session_state.city)
    except ValueError:
        st.session_state.status = "City not found. Check the spelling."
    except (OSError, KeyError):
        st.session_state.status = "Could not get weather. Enter values by hand."
    else:
        for key in ("temp", "humidity", "rain"):
            st.session_state[key] = min(w[key], 500.0)
        st.session_state.status = f"Loaded weather for {w['place']} (Open-Meteo)."


with weather_tab:
    st.text_input("City", "Nizamabad", key="city")
    st.button("Get live weather", on_click=load_city)
    if "status" in st.session_state:
        st.info(st.session_state.status)

    temp = st.number_input("Temperature (°C)", -20.0, 55.0, key="temp")
    humidity = st.number_input("Relative humidity (%)", 0.0, 100.0, key="humidity")
    rain = st.number_input("Rain in last 24 h (mm)", 0.0, 500.0, key="rain")
    ph = st.number_input("Soil pH", 3.0, 10.0, 6.5)
    moisture = st.number_input("Soil moisture (%)", 0.0, 100.0, 50.0)

    st.subheader("Estimated weather risk (rule-based)")
    for disease, level in weather_risk(temp, humidity, rain).items():
        show = {"High": st.error, "Medium": st.warning, "Low": st.success}[level]
        show(f"{disease}: {level}")
    for note in soil_notes(ph, moisture):
        st.info(note)
