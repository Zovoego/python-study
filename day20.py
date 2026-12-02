# day20.py —— D20：SQL 第一课（修复版：先清空再插，跑几次都是 6 条）
import sqlite3

conn = sqlite3.connect("jobs.db")
cursor = conn.cursor()

# ========== 1. 建表 ==========
cursor.execute("""
CREATE TABLE IF NOT EXISTS jobs (
    id     INTEGER PRIMARY KEY,
    title  TEXT,
    city   TEXT,
    salary INTEGER
)
""")

# ========== 2. 先清空（关键：这一行让脚本变成"幂等"）==========
cursor.execute("DELETE FROM jobs")

# ========== 3. 插数据 ==========
jobs_data = [
    ("Python 开发", "北京", 15000),
    ("数据分析", "上海", 12000),
    ("爬虫工程师", "北京", 18000),
    ("算法工程师", "深圳", 25000),
    ("测试开发", "上海", 10000),
    ("后端开发", "杭州", 14000),
]

cursor.executemany(
    "INSERT INTO jobs (title, city, salary) VALUES (?, ?, ?)",
    jobs_data
)

conn.commit()
print("插了", len(jobs_data), "条")

conn.close()
