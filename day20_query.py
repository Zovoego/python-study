# day20_query.py —— 只查，不改数据
import sqlite3

conn = sqlite3.connect("jobs.db")
cursor = conn.cursor()

cursor.execute("SELECT * FROM jobs ORDER BY salary DESC LIMIT 3")
rows = cursor.fetchall()

print("一共", len(rows), "条：")
for r in rows:
    print(r)

conn.close()
