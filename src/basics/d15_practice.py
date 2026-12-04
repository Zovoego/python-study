# d15_practice.py —— D15 练习：文件读写
# 数据文件用 day15.py 生成的 jobs.csv
# 规则：能跑就行，不许翻笔记超过 30 秒

import csv

# ================= A 组：txt =================

# A1 读一个文本文件，返回去掉 \n 的行列表
# read_lines("notes.txt") -> ['只有这一行', '第四行']
# 提示：open + for line in f + strip + append
def read_lines(filename):
    # with open(filename, "r", encoding="utf-8") as f:        #这个是我写的第一版，有问题
    #     text = f.read()                                     # ← 整个文件一次读进来，是一个字符串
    # return text.strip()                                     # ← strip 只去首尾空白，中间那个 \n 还在
    lines = []
    with open(filename, "r", encoding="utf-8") as f:
        for line in f:            # ← 一行一行来
            lines.append(line.strip())
    return lines
# print(repr(read_lines("notes.txt")))


# A2 把一个列表写成文件，返回写了几行
# write_lines("out.txt", ["a", "b", "c"]) -> 3
# 提示："w" 模式，每行末尾要自己加 "\n"
def write_lines(filename, lines):                      # 名字是“写行”，该返回“写了几行”这个数字
    with open(filename, "w", encoding="utf-8") as f:
        for line in lines:
            # f.write(line)             # ← 没加换行
            f.write(line + "\n")        # ← 自己加
    return len(lines)
    # return f"返回写了{len(lines)}行"
# print(write_lines("out.txt", ["a", "b", "c"]))             #函数返回数据，调用方负责显示。
n = write_lines("out.txt", ["a", "b", "c"])
# print(f"写了 {n} 行")


# ================= B 组：CSV =================

# B1 读 jobs.csv，返回字典列表
# read_jobs("jobs.csv") ->
# [{'标题': 'Python 开发', '城市': '北京', '薪资': '15-25K'},
#  {'标题': '数据分析',   '城市': '上海', '薪资': '12-20K'}]
#
# 提示：list(csv.reader(f)) 一次拿到所有行
#       第一行是表头，从第二行开始才是数据
#       每个 job 可以用 dict(zip(表头, 这一行)) 拼出来
#         zip 把两个列表按位置配对：zip(['a','b'], [1,2]) -> [('a',1), ('b',2)]
#       （不想用 zip，就写 for i in range(len(表头)) 的老办法）
def read_jobs(filename):
    with open(filename, "r", encoding="utf-8") as f:
        rows = list(csv.reader(f))              # [['标题','城市','薪资'], ['Python 开发','北京','15-25K'], ...]
        header = rows[0]
        jobs = []
        for row in rows[1: ]:
            # job ={}
            # for i in range(len(header)):                # ← 这里把 header 和 row 配对，拼成一个字典
            #     job[header[i]] = row[i]
            job = dict(zip(header, row))
            jobs.append(job)
        return jobs


# B2 把字典列表写成 CSV（第一行是表头），返回写了几行
# write_jobs("out.csv", jobs) -> 3
# 提示：先 writerow(["标题","城市","薪资"])，再逐个 writerow 每个 job 的三个值
def write_jobs(filename, jobs):
    with open(filename, "w", encoding="utf-8", newline="") as f:
        w = csv.writer(f)
        w.writerow(["标题", "城市", "薪资"])
        # line = []                         这个应该放入循环内部，不然就会在同一行
        for job in jobs:
            w.writerow([job["标题"], job["城市"], job["薪资"]])
        #     line = []                             75，76，77，78，79这几行可以用同一行表示
        #     line.append(job["标题"])
        #     line.append(job["城市"])
        #     line.append(job["薪资"])
        #     w.writerow(line)
        # w.writerow(line)                    和72行同一个道理
    return len(jobs) + 1


# ================= C 组：边界 =================

# C1 读文件，不存在就返回空列表（不报错）
# safe_read("不存在.txt") -> []
#
# 提示（二选一）：
#   ① os.path.exists(filename) 先判断，再决定读不读
#   ② try / except FileNotFoundError（D18 才学，可以先照着写）
def safe_read(filename):
    try:
        with open(filename, "r", encoding="utf-8") as f:
        # text = f.read().split("\n")            这样写会导致输出结果里带空串，有以下三种改法
        #     lines = []                               96到99为第一种
        #     for line in f:
        #         lines.append(line.strip())
        # return lines
        #     text = f.read().strip().split("\n")         100到101为第二种
        # return text
            return [x for x in f.read().split("\n") if x]        #第三种
    except FileNotFoundError:
        return []


# ================= 验证 =================

jobs = read_jobs("jobs.csv")
# print(jobs)
# print(len(jobs))          # 2

# print(read_lines("notes.txt"))        # ['只有这一行', '第四行']
# print(write_lines("out.txt", ["a", "b", "c"]))   # 3
write_jobs("out.csv", jobs)       # []
print(safe_read("notes.txt"))      # ['只有这一行', '第四行']
print(safe_read("不存在.txt"))      # []