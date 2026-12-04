import sqlite3

conn = sqlite3.connect("jobs.db")
cursor = conn.cursor()

cursor.execute("""
    SELECT city, MAX(salary) AS 最高薪资 FROM jobs
    GROUP BY city
    ORDER BY 最高薪资 DESC
""")
    

for r in cursor.fetchall():
    print(r)

conn.close()