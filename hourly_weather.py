import sqlite3

DB_NAME = "data.db"

def insert_weather_data(hours, location, date):
    conn = sqlite3.connect(DB_NAME)
    cur = conn.cursor()

    for h in hours:
        cur.execute("""
        INSERT OR IGNORE INTO weather VALUES (?,?,?,?,?,?,?,?,?,?,?)
        """, (
            date,
            h["time"].split(" ")[1],
            h["temp_c"],
            h["condition"]["text"],
            h["humidity"],
            location["name"],
            location["region"],
            location["country"],
            location["lat"],
            location["lon"],
            h["time"]
        ))

    conn.commit()
    conn.close()
