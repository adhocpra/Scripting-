"""
weather.py — Current weather checker using the Open-Meteo API (no API key needed).

Usage:
    python weather.py "New York"
    python weather.py "Kathmandu" --forecast
    python weather.py "London" --units imperial
"""

import sys
import json
import argparse
from urllib.request import urlopen
from urllib.parse import quote
from urllib.error import URLError

GEOCODE_URL = "https://geocoding-api.open-meteo.com/v1/search?name={}&count=1&language=en&format=json"
WEATHER_URL = (
    "https://api.open-meteo.com/v1/forecast"
    "?latitude={lat}&longitude={lon}"
    "&current=temperature_2m,apparent_temperature,weather_code,"
    "wind_speed_10m,wind_direction_10m,relative_humidity_2m,precipitation"
    "&daily=weather_code,temperature_2m_max,temperature_2m_min,precipitation_sum"
    "&timezone=auto&forecast_days=5"
    "&temperature_unit={unit}"
)

WMO_CODES = {
    0: "Clear sky", 1: "Mainly clear", 2: "Partly cloudy", 3: "Overcast",
    45: "Foggy", 48: "Icy fog",
    51: "Light drizzle", 53: "Moderate drizzle", 55: "Dense drizzle",
    61: "Slight rain", 63: "Moderate rain", 65: "Heavy rain",
    71: "Slight snow", 73: "Moderate snow", 75: "Heavy snow",
    80: "Slight showers", 81: "Moderate showers", 82: "Violent showers",
    95: "Thunderstorm", 96: "Thunderstorm + hail", 99: "Thunderstorm + heavy hail",
}

WIND_DIRS = ["N", "NE", "E", "SE", "S", "SW", "W", "NW"]


def fetch(url: str) -> dict:
    try:
        with urlopen(url, timeout=8) as r:
            return json.loads(r.read())
    except URLError as e:
        print(f"Network error: {e}")
        sys.exit(1)


def geocode(city: str) -> tuple[float, float, str, str]:
    data = fetch(GEOCODE_URL.format(quote(city)))
    if not data.get("results"):
        print(f"City not found: '{city}'")
        sys.exit(1)
    r = data["results"][0]
    return r["latitude"], r["longitude"], r["name"], r.get("country", "")


def wind_direction(degrees: float) -> str:
    return WIND_DIRS[round(degrees / 45) % 8]


def weather_icon(code: int) -> str:
    if code == 0: return "☀️"
    if code in (1, 2): return "⛅"
    if code == 3: return "☁️"
    if code in (45, 48): return "🌫️"
    if code in range(51, 68): return "🌧️"
    if code in range(71, 78): return "❄️"
    if code in range(80, 83): return "🌦️"
    if code >= 95: return "⛈️"
    return "🌡️"


def show_weather(city: str, forecast: bool, unit: str) -> None:
    lat, lon, name, country = geocode(city)
    unit_label = "fahrenheit" if unit == "imperial" else "celsius"
    symbol = "°F" if unit == "imperial" else "°C"
    speed_unit = "mph" if unit == "imperial" else "km/h"

    data = fetch(WEATHER_URL.format(lat=lat, lon=lon, unit=unit_label))
    c = data["current"]
    d = data["daily"]

    code = c["weather_code"]
    icon = weather_icon(code)
    condition = WMO_CODES.get(code, "Unknown")
    wind_dir = wind_direction(c["wind_direction_10m"])

    print(f"\n  {icon}  {name}, {country}")
    print(f"  {condition}")
    print(f"\n  Temperature   {c['temperature_2m']}{symbol}  (feels like {c['apparent_temperature']}{symbol})")
    print(f"  Humidity      {c['relative_humidity_2m']}%")
    print(f"  Wind          {c['wind_speed_10m']} {speed_unit} {wind_dir}")
    print(f"  Precipitation {c['precipitation']} mm")

    if forecast:
        print(f"\n  5-Day Forecast")
        print(f"  {'Date':<12} {'Condition':<22} {'High':<8} {'Low':<8} {'Rain'}")
        print("  " + "─" * 60)
        for i in range(5):
            day_code = d["weather_code"][i]
            day_icon = weather_icon(day_code)
            day_cond = WMO_CODES.get(day_code, "Unknown")
            print(
                f"  {d['time'][i]:<12} {day_icon} {day_cond:<20} "
                f"{d['temperature_2m_max'][i]}{symbol:<6} "
                f"{d['temperature_2m_min'][i]}{symbol:<6} "
                f"{d['precipitation_sum'][i]} mm"
            )
    print()


def main():
    parser = argparse.ArgumentParser(description="Current weather checker")
    parser.add_argument("city", nargs="+", help="City name")
    parser.add_argument("--forecast", action="store_true", help="Show 5-day forecast")
    parser.add_argument("--units", choices=["metric", "imperial"], default="metric")
    args = parser.parse_args()

    city = " ".join(args.city)
    show_weather(city, args.forecast, args.units)


if __name__ == "__main__":
    main()
