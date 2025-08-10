import sqlite3

conn = sqlite3.connect("music.db")
cursor = conn.cursor()

cursor.execute("""
CREATE TABLE IF NOT EXISTS music (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    title TEXT NOT NULL,
    artist TEXT NOT NULL,
    rating INT NOT NULL,
    reviews INT NOT NULL
)
""")

# sample music data
cursor.executemany("""
INSERT INTO music (title, artist, rating, reviews) VALUES (?, ?, ?, ?)
""", [
    ("Midnight City", "M83", 20, 4),
    ("Blinding Lights", "The Weeknd", 24, 4),
    ("Random Song", "Unknown Artist", 21, 19),
    ("Runaway", "Kanye West", 15, 3),
    ("Shape of You", "Ed Sheeran", 14, 5),
    ("Dreams", "Fleetwood Mac", 25, 5)
])

conn.commit()
conn.close()

print("Database and table created, data inserted.")
