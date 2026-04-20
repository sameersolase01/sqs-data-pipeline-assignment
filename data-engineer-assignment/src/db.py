import sqlite3

conn = sqlite3.connect("data.db")
cursor = conn.cursor()

cursor.execute("""
CREATE TABLE IF NOT EXISTS trips (
    id INTEGER,
    mail TEXT,
    name TEXT,
    departure TEXT,
    destination TEXT,
    start_date TEXT,
    end_date TEXT
)
""")

conn.commit()

def insert(data):
    cursor.execute("""
    INSERT INTO trips VALUES (?, ?, ?, ?, ?, ?, ?)
    """, (
        data["id"],
        data["mail"],
        data["name"],
        data["trip"]["departure"],
        data["trip"]["destination"],
        data["trip"]["start_date"],
        data["trip"]["end_date"]
    ))
    conn.commit()