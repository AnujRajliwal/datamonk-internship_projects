import sqlite3

DB_NAME = "data.db"

def compute_daily_weather():
    conn = sqlite3.connect(DB_NAME)
    cur = conn.cursor()

    cur.execute("""
    INSERT OR IGNORE INTO daily_weather
    SELECT
        date,
        location_name,
        MAX(temperature),
        MIN(temperature),
        AVG(humidity)
    FROM weather
    GROUP BY date, location_name
    """)

    conn.commit()
    conn.close()
