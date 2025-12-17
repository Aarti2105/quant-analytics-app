import sqlite3

conn = sqlite3.connect("ticks.db", check_same_thread=False)
cursor = conn.cursor()

cursor.execute("""
CREATE TABLE IF NOT EXISTS ticks (
    timestamp INTEGER,
    symbol TEXT,
    price REAL,
    qty REAL
)
""")
conn.commit()


def insert_tick(ts, symbol, price, qty):
    cursor.execute(
        "INSERT INTO ticks VALUES (?,?,?,?)",
        (ts, symbol, price, qty)
    )
    conn.commit()
