"""Current weather for a city from Open-Meteo (no API key)."""
import json
from urllib.parse import urlencode
from urllib.request import urlopen


def _get(url, params):
    with urlopen(f"{url}?{urlencode(params)}", timeout=10) as r:
        return json.load(r)


def fetch_weather(city):
    found = _get("https://geocoding-api.open-meteo.com/v1/search",
                 {"name": city, "count": 1}).get("results")
    if not found:
        raise ValueError("City not found")
    place = found[0]
    data = _get("https://api.open-meteo.com/v1/forecast", {
        "latitude": place["latitude"], "longitude": place["longitude"],
        "current": "temperature_2m,relative_humidity_2m",
        "hourly": "precipitation", "past_hours": 24, "forecast_hours": 0,
        "timezone": "auto"})
    return {
        "place": f"{place['name']}, {place.get('country', '')}",
        "temp": float(data["current"]["temperature_2m"]),
        "humidity": float(data["current"]["relative_humidity_2m"]),
        "rain": float(sum(v or 0 for v in data["hourly"]["precipitation"])),
    }
