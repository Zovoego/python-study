import sqlite3

conn = sqlite3.connect("data/jobs.db")
cursor = conn.cursor()

cursor.execute("""
SELECT 薪资类型, COUNT(*) AS 条数
FROM jobs
GROUP BY 薪资类型
""")
rows = cursor.fetchall()
for r in rows:
    print(r)

conn.close()

import sqlite3, pandas as pd
conn = sqlite3.connect("data/jobs.db")
print(pd.read_sql("""SELECT 薪资类型, COUNT(*) AS 条数
FROM jobs
GROUP BY 薪资类型
""", conn))
conn.close()