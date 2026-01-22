import requests
import os
from dotenv import load_dotenv
from datetime import datetime
from hourly_weather import insert_weather_data

# ✅ LOAD ENV VARIABLES
load_dotenv()

# ✅ DEFINE API KEY (THIS WAS MISSING)
API_KEY = os.getenv("WEATHER_API_KEY")

def fetch_hourly_weather(city, date):
    if not API_KEY:
        print("❌ WEATHER_API_KEY not found. Check your .env file.")
        return

    url = "http://api.weatherapi.com/v1/history.json"
    params = {
        "key": API_KEY,
        "q": city,
        "dt": date
    }

    response = requests.get(url, params=params)
    data = response.json()

    # ✅ HANDLE API ERRORS
    if "error" in data:
        print(f"❌ Skipping {city}: {data['error']['message']}")
        return

    if "forecast" not in data:
        print(f"❌ No forecast data for {city}")
        return

    hours = data["forecast"]["forecastday"][0]["hour"]
    location = data["location"]

    insert_weather_data(hours, location, date)
