import sqlite3
from pathlib import Path

conn = sqlite3.connect("bluestock_mf.db")

sql_file = Path("sql/queries.sql")
query_text = sql_file.read_text(encoding="utf-8")

# Split queries using semicolons
queries = [
    query.strip()
    for query in query_text.split(";")
    if query.strip()
]

for i, query in enumerate(queries, start=1):
    print("\n" + "=" * 60)
    print(f"QUERY {i} RESULTS")
    print("=" * 60)

    cursor = conn.execute(query)

    columns = [description[0] for description in cursor.description]
    rows = cursor.fetchall()

    print(" | ".join(columns))

    for row in rows:
        print(row)

    print("Total rows:", len(rows))

conn.close()

print("\nALL SQL QUERIES EXECUTED SUCCESSFULLY!")
