import sqlite3, pandas as pd
df = pd.read_csv("data/jobs_d31_clean.csv", encoding="utf-8-sig")

conn = sqlite3.connect("data/jobs.db")
cur = conn.cursor()
cur.execute("""CREATE TABLE IF NOT EXISTS jobs (
    岗位名 TEXT,
    公司 TEXT,
    城市 TEXT,
    薪资 TEXT,
    学历 TEXT,
    招聘人数 TEXT,
    薪资类型 TEXT
)""")
cur.execute("DELETE FROM jobs")        # 重跑不重复
rows = df.values.tolist()              # 每行转成 tuple/list
cur.executemany("INSERT INTO jobs VALUES (?,?,?,?,?,?,?)", rows)
conn.commit()
print(pd.read_sql("SELECT COUNT(*) AS 条数 FROM jobs", conn))
conn.close()