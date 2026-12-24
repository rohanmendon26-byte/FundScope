import sqlite3

conn = sqlite3.connect("bluestock_mf.db")

tables = conn.execute("""
    SELECT name
    FROM sqlite_master
    WHERE type = 'table'
    ORDER BY name
""").fetchall()

print("TABLES IN DATABASE")
for table in tables:
    print("-", table[0])

print("\nDATABASE CONNECTION SUCCESSFUL!")

conn.close()