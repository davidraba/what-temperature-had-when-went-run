import os
import sys
import ssl
from datetime import datetime, timezone
from pathlib import Path

import requests
from dotenv import load_dotenv

load_dotenv()

API_KEY = os.getenv("OPENWEATHER_API_KEY")
if not API_KEY:
    raise ValueError("OPENWEATHER_API_KEY not found in environment variables")

SSL_VERIFY = os.getenv("SSL_VERIFY", "true").lower() == "true"


def get_historical_weather(lat: float, lon: float, start_dt: datetime, end_dt: datetime) -> dict:
    """
    Retrieve historical weather data for a location and time period.

    Args:
        lat: Latitude of the location
        lon: Longitude of the location
        start_dt: Start datetime (UTC)
        end_dt: End datetime (UTC)

    Returns:
        Dictionary with complete weather data
    """
    start_unix = int(start_dt.timestamp())
    end_unix = int(end_dt.timestamp())

    url = "https://api.openweathermap.org/data/3.0/onecall/timemachine"
    all_data = {"hourly": [], "location": {"lat": lat, "lon": lon}, "timezone": None}

    current_unix = start_unix
    while current_unix <= end_unix:
        params = {
            "lat": lat,
            "lon": lon,
            "dt": current_unix,
            "appid": API_KEY,
            "units": "metric"
        }
        response = requests.get(url, params=params, timeout=30, verify=SSL_VERIFY)
        response.raise_for_status()
        data = response.json()

        if all_data["timezone"] is None:
            all_data["timezone"] = data.get("timezone", "UTC")

        all_data["hourly"].extend(data.get("data", []))
        current_unix += 3600

    return all_data


def get_current_weather(lat: float, lon: float) -> dict:
    """
    Retrieve current weather data for a location.

    Args:
        lat: Latitude of the location
        lon: Longitude of the location

    Returns:
        Dictionary with current weather data
    """
    url = "https://api.openweathermap.org/data/2.5/weather"
    params = {
        "lat": lat,
        "lon": lon,
        "appid": API_KEY,
        "units": "metric"
    }

    response = requests.get(url, params=params, timeout=30, verify=SSL_VERIFY)
    response.raise_for_status()
    return response.json()


def get_forecast(lat: float, lon: float) -> dict:
    """
    Retrieve 5-day forecast with 3-hour steps for a location.

    Args:
        lat: Latitude of the location
        lon: Longitude of the location

    Returns:
        Dictionary with forecast data
    """
    url = "https://api.openweathermap.org/data/2.5/forecast"
    params = {
        "lat": lat,
        "lon": lon,
        "appid": API_KEY,
        "units": "metric"
    }

    response = requests.get(url, params=params, timeout=30, verify=SSL_VERIFY)
    response.raise_for_status()
    return response.json()


def main():
    if len(sys.argv) < 3:
        print("Usage: python weather.py <lat> <lon> [start_iso] [end_iso]")
        print("  lat, lon: Geographic coordinates")
        print("  start_iso, end_iso: Optional time period in ISO format (UTC)")
        print("")
        print("Examples:")
        print("  python weather.py 41.38879 2.15899")
        print("  python weather.py 41.38879 2.15899 2024-01-15T10:00:00Z 2024-01-15T18:00:00Z")
        sys.exit(1)

    lat = float(sys.argv[1])
    lon = float(sys.argv[2])

    if len(sys.argv) >= 5:
        start_dt = datetime.fromisoformat(sys.argv[3].replace("Z", "+00:00"))
        end_dt = datetime.fromisoformat(sys.argv[4].replace("Z", "+00:00"))
        print(f"Fetching historical weather data from {start_dt} to {end_dt}...")
        data = get_historical_weather(lat, lon, start_dt, end_dt)
    else:
        print("Fetching current weather data...")
        data = get_current_weather(lat, lon)
        print(f"\nCurrent Weather at ({lat}, {lon}):")
        print(f"  Temperature: {data['main']['temp']}°C")
        print(f"  Feels like: {data['main']['feels_like']}°C")
        print(f"  Humidity: {data['main']['humidity']}%")
        print(f"  Pressure: {data['main']['pressure']} hPa")
        print(f"  Weather: {data['weather'][0]['description']}")
        print(f"  Wind speed: {data['wind']['speed']} m/s")
        return

    if "hourly" in data:
        print(f"\nRetrieved {len(data['hourly'])} hourly records:")
        for record in data["hourly"]:
            dt = datetime.fromtimestamp(record["dt"], tz=timezone.utc)
            temp = record.get("temp", "N/A")
            humidity = record.get("humidity", "N/A")
            pressure = record.get("pressure", "N/A")
            weather = record.get("weather", [{}])[0].get("description", "N/A")
            wind_speed = record.get("wind_speed", "N/A")
            print(f"  {dt.strftime('%Y-%m-%d %H:%M')} | Temp: {temp}°C | Humidity: {humidity}% | "
                  f"Pressure: {pressure} hPa | Weather: {weather} | Wind: {wind_speed} m/s")


if __name__ == "__main__":
    main()