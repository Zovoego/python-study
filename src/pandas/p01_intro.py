# p01_intro.py —— Pandas 第一课：认识 DataFrame
import sqlite3
import pandas as pd

# ===== 1. 从数据库读出数据 =====
conn = sqlite3.connect("jobs.db")
df = pd.read_sql("SELECT * FROM jobs", conn)
conn.close()

print("=== 1. 它长什么样 ===")
print(df)
print()
print("type:", type(df))
print("形状:", df.shape)

print()
print("=== 2. head(3)：前 3 行 ===")
print(df.head(3))

print()
print("=== 3. info()：每列是什么类型 ===")
df.info()

# ===== 4. 选列 =====
print()
print("=== 4. 只看标题和薪资 ===")
print(df[["title", "salary"]])

# ===== 5. 筛选行 =====
print()
print("=== 5. 薪资 > 15000 的 ===")
print(df[df["salary"] > 15000])

print()
print("=== 6. 筛选 + 选列 ===")
print(df[df["salary"] > 15000][["title", "salary"]])