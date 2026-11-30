import csv

data = ["Python 开发, 实习", "北京"]     # 注意第一个字段里有逗号

# 写法 A：自己拼
with open("a.csv", "w", encoding="utf-8") as f:
    f.write(",".join(data))

# 写法 B：交给 writer
with open("b.csv", "w", encoding="utf-8", newline="") as f:
    w = csv.writer(f)
    w.writerow(data)