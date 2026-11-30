# d16_practice.py —— D15/D16 练习：文件 + JSON
#
# 规则：先想清楚「读还是写」「字符串还是字典」，再动手。
# 写不出来留 pass，不要瞎编。

import json
import os


# ============================================================
# A 组：文本文件
# ============================================================

# --- A1 数一数文件有多少行 ---
# count_lines("notes.txt") -> 2
# 提示：for line in f 逐行数，不要用 read().split("\n")（会多一个空串）

def count_lines(filename):
    with open(filename, "r", encoding="utf-8") as f:
        lines = []
        for line in f:
            lines.append(line)
    return len(lines)
    pass


# --- A2 在文件末尾追加一行，返回追加后总共几行 ---
# append_line("notes.txt", "第五行") -> 3
# 提示：用 "a" 模式写；写完再读一遍数行数（两次 open）

def append_line(filename, text):
    with open(filename, "a", encoding="utf-8") as f:
        f.write(text + "\n")

    with open(filename, "r", encoding="utf-8") as f:
        lines = []
        for line in f:
            lines.append(line)
    return len(lines)


# ============================================================
# B 组：JSON
# ============================================================

# --- B1 读一个 JSON 文件，返回里面的列表 ---
# load_jobs("jobs.json") -> [{...}, {...}]
# load_jobs("不存在.json") -> []        ← 文件不存在不要崩
# 提示：try / except FileNotFoundError

def load_jobs(filename):
    try:
        with open(filename, "r", encoding="utf-8") as f:
            line = json.load(f)
        return line
    except FileNotFoundError:
        return[]


# --- B2 把一个列表存成 JSON 文件，返回存了几条 ---
# save_jobs("out2.json", [{"a": 1}]) -> 1
# 提示：ensure_ascii=False, indent=2

def save_jobs(filename, jobs):
    with open(filename, "w", encoding="utf-8") as f:
        json.dump(jobs, f,ensure_ascii=False, indent=2)

    with open(filename, "r", encoding="utf-8") as f:
        count = json.load(f)
        return(len(count))


# ============================================================
# C 组：读 -> 改 -> 写（真实项目里最常见的动作）
# ============================================================

# --- C1 往 JSON 文件里追加一条岗位，返回追加后总数 ---
# add_job("jobs.json", {"标题": "测试工程师", "城市": "深圳", "薪资": "10-15K"}) -> 3
# 提示：三步 —— 读出来（B1）、append 一条、存回去（B2）
#       注意：如果文件不存在，B1 会返回 []，正好可以当起点


jobs = [
    {"标题": "Python 开发", "城市": "北京", "薪资": "15-25K"},
    {"标题": "数据分析", "城市": "上海", "薪资": "12-20K"},
]
save_jobs("jobs.json", jobs)
print(load_jobs("jobs.json"))


def add_job(filename, job):
    # lines = load_jobs(filename).append(job)            #append无法赋值，只负责改，这一行已经删除了原来的东西D
    lines = load_jobs(filename)
    lines.append(job)
    save_jobs(filename, lines)
    return len(lines)


# ============================================================
# 验证区：写完再取消注释
# ============================================================

# print("A1", count_lines("notes.txt"))                 # 期望 2
# print("A2", append_line("notes.txt", "第五行"))        # 期望 3
# print("B1", load_jobs("jobs.json"))                   # 期望 2 条
# print("B1", load_jobs("不存在.json"))                  # 期望 []
# print("B2", save_jobs("out2.json", [{"a": 1}]))       # 期望 1
print("C1", add_job("jobs.json", {"标题": "测试工程师", "城市": "深圳", "薪资": "10-15K"}))   # 期望 3
print("C1", load_jobs("jobs.json"))                   # 期望 3 条，最后一条是测试工程师
print(len(load_jobs("jobs.json")))