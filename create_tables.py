import sqlite3

DB_NAME = "data.db"

def create_tables():
    conn = sqlite3.connect(DB_NAME)
    cur = conn.cursor()

    cur.execute("""
    CREATE TABLE IF NOT EXISTS weather (
        date TEXT,
        time TEXT,
        temperature REAL,
        condition TEXT,
        humidity INTEGER,
        location_name TEXT,
        region TEXT,
        country TEXT,
        latitude REAL,
        longitude REAL,
        local_time TEXT,
        UNIQUE(date, time, location_name)
    )
    """)

    cur.execute("""
    CREATE TABLE IF NOT EXISTS daily_weather (
        date TEXT,
        location_name TEXT,
        max_temp REAL,
        min_temp REAL,
        avg_humidity REAL,
        UNIQUE(date, location_name)
    )
    """)

    cur.execute("""
    CREATE TABLE IF NOT EXISTS global_weather (
        location_name TEXT PRIMARY KEY,
        avg_max_temp REAL,
        avg_min_temp REAL,
        avg_humidity REAL
    )
    """)

    conn.commit()
    conn.close()
