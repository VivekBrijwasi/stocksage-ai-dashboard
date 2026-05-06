import sqlite3

conn = sqlite3.connect("stocks.db", check_same_thread=False)
cursor = conn.cursor()

cursor.execute("""
CREATE TABLE IF NOT EXISTS portfolio (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    symbol TEXT,
    quantity INTEGER,
    buy_price REAL
)
""")

conn.commit()