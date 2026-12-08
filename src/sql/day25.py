# day25.py —— D25：子查询（补 D24）
import sqlite3

conn = sqlite3.connect("jobs.db")
cursor = conn.cursor()

print("=== 1. 两步走（昨天的做法）===")
cursor.execute("SELECT id FROM cities WHERE name = '北京'")
city_id = cursor.fetchone()[0]
print("先查出北京的 id =", city_id)

cursor.execute("SELECT title, salary FROM jobs WHERE city_id = ?", (city_id,))
for r in cursor.fetchall():
    print(r)

print()
print("=== 2. 一条子查询 ===")
cursor.execute("""
    SELECT title, salary
    FROM jobs
    WHERE city_id IN (SELECT id FROM cities WHERE name = '北京')
""")
for r in cursor.fetchall():
    print(r)

conn.close()
