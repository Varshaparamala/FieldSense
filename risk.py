"""Rule-based weather risk and soil notes. These are estimates, not a trained model.

The thresholds are approximate starting points. Check them against local
agricultural guidance before relying on them.
"""

RULES = {
    "Early blight": lambda t, h, rain: [24 <= t <= 29, h >= 80, rain > 0],
    "Late blight": lambda t, h, rain: [10 <= t <= 24, h >= 90, rain > 0],
    "Leaf mold": lambda t, h, rain: [20 <= t <= 27, h >= 85],
}


def weather_risk(temp_c, humidity, rain_mm):
    """Return {disease: Low/Medium/High} from the share of conditions met."""
    result = {}
    for name, rule in RULES.items():
        checks = rule(temp_c, humidity, rain_mm)
        share = sum(checks) / len(checks)
        result[name] = "High" if share == 1 else "Medium" if share >= 0.5 else "Low"
    return result


def soil_notes(ph, moisture):
    notes = []
    if not 6.0 <= ph <= 7.0:
        notes.append("Soil pH is outside the 6.0-7.0 range usually advised for tomato.")
    if moisture > 80:
        notes.append("Soil is very wet; check drainage.")
    elif moisture < 30:
        notes.append("Soil is dry; uneven watering stresses the plant.")
    return notes
