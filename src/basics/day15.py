# day15.py —— D15：读写文件
# 跑完记得点左边的 notes.txt / jobs.csv 看一眼内容

# ========== 1. "w" 会清空 ==========
# 先跑这一段，看 notes.txt 里有几行
# with open("notes.txt", "w", encoding="utf-8") as f:
#     f.write("第一行\n")
#     f.write("第二行\n")
#     f.write("第三行\n")

# print("写了 3 行")


# ---- 第 1 节看明白了，再放开这段 ----
# 它也是 "w"，会把上面 3 行全冲掉
# with open("notes.txt", "w", encoding="utf-8") as f:
#     f.write("只有这一行\n")
# print("又写了 1 行")


# ========== 2. "a" 追加 ==========
# 放开这段：在末尾加一行，前三行还在
# with open("notes.txt", "a", encoding="utf-8") as f:
#     f.write("第四行\n")
# print("追加了 1 行")


# ========== 3. 读全部 ==========
# 放开这段：把文件内容整个读进来
# with open("notes.txt", "r", encoding="utf-8") as f:
#     text = f.read()
# print(repr(text))


# ========== 4. 逐行读（最常用） ==========
# 放开这段：一行一行读，每行末尾带着 \n
# with open("notes.txt", "r", encoding="utf-8") as f:
#     for line in f:
#         print(repr(line.strip()))


# ========== 5. CSV ==========
# 放开这段：写一个表格文件，再读回来
import csv

rows = [
    ["标题", "城市", "薪资"],
    ["Python 开发", "北京", "15-25K"],
    ["数据分析", "上海", "12-20K"],
]

with open("jobs.csv", "w", encoding="utf-8", newline="") as f:
    writer = csv.writer(f)
    writer.writerows(rows)

print("csv 写好了")

with open("jobs.csv", "r", encoding="utf-8") as f:
    for row in csv.reader(f):
        print(row)
