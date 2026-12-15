import sqlite3

conn = sqlite3.connect("data/jobs.db")
conn.row_factory = sqlite3.Row        # ← 新东西：让每行能按列名取值
cur = conn.cursor()

cur.execute("SELECT * FROM jobs LIMIT 3")
rows = cur.fetchall()
print([dict(r) for r in rows])        # Row → 普通字典（才能给 JSON 用）

cur.execute("SELECT * FROM jobs WHERE 城市 = ?", ("北京",))
print(len(cur.fetchall()))            # 应该是 8

conn.close()