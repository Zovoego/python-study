# day21.py —— D21：分组统计（GROUP BY）
import sqlite3

conn = sqlite3.connect("jobs.db")
cursor = conn.cursor()

print("=== 先确认表里有多少条 ===")
cursor.execute("SELECT COUNT(*) FROM jobs")
print(cursor.fetchone())

print()
print("=== 1. 每个城市几个岗位 ===")
cursor.execute("SELECT city, COUNT(*) FROM jobs GROUP BY city")
for r in cursor.fetchall():
    print(r)

print()
print("=== 2. 按岗位数从多到少 ===")
cursor.execute("""
    SELECT city, COUNT(*) AS 数量
    FROM jobs
    GROUP BY city
    ORDER BY 数量 DESC, city ASC
""")
for r in cursor.fetchall():
    print(r)

print()
print("=== 3. 每个城市的平均薪资 ===")
cursor.execute("""
    SELECT city, ROUND(AVG(salary), 1) AS 平均
    FROM jobs
    GROUP BY city
""")
for r in cursor.fetchall():
    print(r)

print()
print("=== 4. 只留岗位数 >= 2 的城市（HAVING） ===")
cursor.execute("""
    SELECT city, COUNT(*) AS 数量
    FROM jobs
    GROUP BY city
    HAVING COUNT(*) >= 2
""")
# A：WHERE 筛行（先去掉低薪的，再分组数）
# cursor.execute("""
#     SELECT city, COUNT(*) FROM jobs
#     WHERE salary >= 15000
#     GROUP BY city
# """)
# B：HAVING 筛组（先全部分组，只留数量>=2的）
# cursor.execute("""
#     SELECT city, COUNT(*) FROM jobs
#     GROUP BY city
#     HAVING COUNT(*) >= 2
# """)
for r in cursor.fetchall():
    print(r)

print()
print("=== 5. 五个聚合函数一起看 ===")
cursor.execute("""
    SELECT COUNT(*), SUM(salary), AVG(salary), MAX(salary), MIN(salary)
    FROM jobs
""")
print(cursor.fetchone())

# cursor.execute("SELECT city, COUNT(*) FROM jobs WHERE COUNT(*) >= 2 GROUP BY city")

# A：WHERE 筛行（先去掉低薪的，再分组数）
# cursor.execute("""
#     SELECT city, COUNT(*) FROM jobs
#     WHERE salary >= 15000
#     GROUP BY city
# """)

# B：HAVING 筛组（先全部分组，只留数量>=2的）
# cursor.execute("""
#     SELECT city, COUNT(*) FROM jobs
#     GROUP BY city
#     HAVING COUNT(*) >= 2
# """)


conn.close()
