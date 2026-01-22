import csv
from datetime import datetime, timedelta
from create_tables import create_tables
from weather_utils import fetch_hourly_weather
from daily_weather import compute_daily_weather
from global_weather import compute_global_weather

def main():
    create_tables()

    with open("india-cities-by-population-2026.csv") as f:
        cities = [row["city"] for row in csv.DictReader(f)]

    date = (datetime.now() - timedelta(days=1)).strftime("%Y-%m-%d")

    for city in cities:
        fetch_hourly_weather(city, date)

    compute_daily_weather()
    compute_global_weather()

if __name__ == "__main__":
    main()
