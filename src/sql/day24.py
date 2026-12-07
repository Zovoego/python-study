# day24.py —— D24：为什么拆表
# 先跑这一段，看清楚「现在的表」长什么样

import sqlite3

conn = sqlite3.connect("jobs.db")
cursor = conn.cursor()

# print("=== 1. jobs 表结构 ===")
# cursor.execute("PRAGMA table_info(jobs)")
# for r in cursor.fetchall():
#     print(r)

# print()
# print("=== 2. 全部数据 ===")
# cursor.execute("SELECT * FROM jobs")
# for r in cursor.fetchall():
#     print(r)

# print()
# print("=== 3. 有哪几个城市 ===")
# cursor.execute("SELECT DISTINCT city FROM jobs")
# print(cursor.fetchall())

# ========== 2. 建 cities 表 ==========
cursor.execute("""
CREATE TABLE IF NOT EXISTS cities (
    id    INTEGER PRIMARY KEY,
    name  TEXT
)
""")

cities_data = [
    (1, "北京"),
    (2, "上海"),
    (3, "深圳"),
    (4, "杭州"),
]
cursor.execute("DELETE FROM cities")
cursor.executemany("INSERT INTO cities (id, name) VALUES (?, ?)", cities_data)
conn.commit()

print()
print("=== cities 表 ===")
cursor.execute("SELECT * FROM cities")
for r in cursor.fetchall():
    print(r)

# ========== 3. 把 jobs 改成存 city_id ==========
cursor.execute("DROP TABLE IF EXISTS jobs")
cursor.execute("""
CREATE TABLE IF NOT EXISTS jobs (
    id INTEGER PRIMARY KEY,
    title TEXT,
    city_id INTEGER,
    salary INTEGER
)
""")

jobs_data = [
    ("Python 开发", 1, 15000),
    ("数据分析",   2, 12000),
    ("爬虫工程师", 1, 18000),
    ("算法工程师", 3, 25000),
    ("测试开发",   2, 10000),
    ("后端开发",   4, 14000),
]
cursor.executemany(
    "INSERT INTO jobs (title, city_id, salary) VALUES (?, ?, ?)",
    jobs_data
)
conn.commit()

print()
print("=== 拆表后的 jobs ===")
cursor.execute("SELECT * FROM jobs")
for r in cursor.fetchall():
    print(r)

# ========== 4. 两步走：手工版 ==========
print()
print("=== 第一步：北京的 id 是几 ===")
cursor.execute("SELECT id FROM cities WHERE name = '北京'")
city_id = cursor.fetchone()[0]
print("北京的 id =", city_id)

print()
print("=== 第二步：用这个 id 查岗位 ===")
cursor.execute("SELECT * FROM jobs WHERE city_id = ?", (city_id,))
for r in cursor.fetchall():
    print(r)

# ========== 5. JOIN：一步完成 ==========
print()
print("=== JOIN：一步查出北京的岗位 ===")
cursor.execute("""
SELECT jobs.title, cities.name, jobs.salary
FROM jobs
JOIN cities ON jobs.city_id = cities.id
WHERE cities.name = '北京'
""")
for r in cursor.fetchall():
    print(r)
 
# ========== 6. 你来写：所有岗位 + 城市名 ==========
print()
print("=== 所有岗位 + 城市名（不许用 WHERE）===")
cursor.execute("""
SELECT jobs.title, cities.name, jobs.salary
FROM jobs
JOIN cities ON jobs.city_id = cities.id
""")
for r in cursor.fetchall():
    print(r)

# ========== 7. 你来写：只要上海的 ==========
print()
print("=== 上海的所有岗位 ===")
cursor.execute("""
SELECT jobs.title, cities.name, jobs.salary
FROM jobs
JOIN cities ON jobs.city_id = cities.id
WHERE cities.name = '上海'
""")
for r in cursor.fetchall():
    print(r)

# ========== 8. 造一个没有岗位的城市 ==========
cursor.execute("INSERT OR IGNORE INTO cities (id, name) VALUES (5, '成都')")
conn.commit()
print()
print("=== 加了一个城市：成都（没岗位）===")

# ========== 9. INNER JOIN（默认）==========
print()
print("=== JOIN（默认 INNER）===")
cursor.execute("""
SELECT cities.name, jobs.title
FROM cities
JOIN jobs ON cities.id = jobs.city_id
""")
for r in cursor.fetchall():
    print(r)

# ========== 10. LEFT JOIN ==========
print()
print("=== LEFT JOIN ===")
cursor.execute("""
SELECT cities.name, jobs.title
FROM cities
LEFT JOIN jobs ON cities.id = jobs.city_id
""")
for r in cursor.fetchall():
    print(r)

# ========== 11. 找出没有岗位的城市 ==========
print()
print("=== 没有岗位的城市 ===")
cursor.execute("""
SELECT cities.name
FROM cities
LEFT JOIN jobs ON cities.id = jobs.city_id
WHERE jobs.id IS NULL
""")
print(cursor.fetchall())

# ========== 12a. 用 COUNT(*) ==========
print()
print("=== 每城市岗位数（COUNT(*)）===")
cursor.execute("""
SELECT cities.name, COUNT(*)
FROM cities
LEFT JOIN jobs ON cities.id = jobs.city_id
GROUP BY cities.name
""")
for r in cursor.fetchall():
    print(r)

# ========== 12b. 用 COUNT(jobs.id) ==========
print()
print("=== 每城市岗位数（COUNT(jobs.id)）===")
cursor.execute("""
SELECT cities.name, COUNT(jobs.id)
FROM cities
LEFT JOIN jobs ON cities.id = jobs.city_id
GROUP BY cities.name
""")
for r in cursor.fetchall():
    print(r)

print()
print("===北京的岗位===")
cursor.execute("""
SELECT jobs.title, cities.name, jobs.salary
FROM jobs
JOIN cities ON jobs.city_id = cities.id
WHERE cities.name = '北京'
ORDER BY jobs.salary DESC
""")
for r in cursor.fetchall():
    print(r)

print()
print("===每个城市有几个岗位===")
cursor.execute("""
SELECT cities.name, COUNT(jobs.id) AS 数量
FROM cities
LEFT JOIN jobs ON cities.id = jobs.city_id
GROUP BY cities.name
ORDER BY 数量 DESC
""")
for r in cursor.fetchall():
    print(r)

print()
print("===没有岗位的城市===")
cursor.execute("""
SELECT cities.name
FROM cities
LEFT JOIN jobs ON cities.id = jobs.city_id
WHERE jobs.id IS NULL
""")
for r in cursor.fetchall():
    print(r)

conn.close()