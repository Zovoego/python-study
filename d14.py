# d14.py —— D14：综合小工具（按城市出一份报告）
# 今天不学新东西，只把 D10–D13 学过的拼起来。
# 目标：输入一个城市名，输出这个城市的岗位报告，并存成文件。


class Job:
    def __init__(self, title, city, salary, exp):
        self.title = title
        self.city = city
        self.salary = salary
        self.exp = exp


jobs = [
    Job("Python 开发", "北京", "15-25K", "3-5年"),
    Job("数据分析", "上海", "12-20K", "1-3年"),
    Job("爬虫工程师", "北京", "18-28K", "3-5年"),
    Job("算法工程师", "深圳", "25-40K", "5-10年"),
    Job("测试开发", "上海", "10-16K", "1-3年"),
    Job("后端开发", "杭州", "14-22K", "3-5年"),
]


def parse_salary(s):
    """把 "15-25K" 变成 15（下限）"""
    low = s.split("-")[0]
    low = low.replace("K", "").replace("k", "")
    return int(low)


# ===============================================================
# 步骤 1：筛出某城市的岗位          【出口 2】
# ===============================================================

# jobs_in_city(jobs, "北京") -> [{...}, {...}]
# jobs_in_city(jobs, "广州") -> []
def jobs_in_city(job_list, city):
    lines = []
    for job in job_list:
        if job.city == city:
            lines.append(job)
    return lines


# ===============================================================
# 步骤 2：算一组岗位的平均薪资       【出口 1】
# ===============================================================

# avg_of([{...}, {...}]) -> 16.5
# 注意：如果传进来是空列表，你想让它返回什么？（这是今天要处理的边界）
def avg_of(items):
    total = 0
    for v in items:
        total = total + parse_salary(v.salary)
    return total / len(items)


# ===============================================================
# 步骤 3：找一组岗位里薪资最高的那个   【出口 3】
# ===============================================================

# top_of([{...}, {...}]) -> {"标题": "爬虫工程师", "薪资": "18-28K", ...}
# 注意：返回的是「整个字典」，不是标题——因为报告里要显示标题和薪资
def top_of(items):
    top = items[0]
    for job in items:
        if parse_salary(job.salary) > parse_salary(top.salary):
            top = job
    return top


# ===============================================================
# 步骤 4：拼成一份报告（多行文本）
# ===============================================================

# city_report(jobs, "北京") 大概长这样：
# --------------------------------------------------
# 北京｜2 个岗位
# --------------------------------------------------
# 1. Python 开发    15-25K    3-5年
# 2. 爬虫工程师      18-28K    3-5年
#
# 平均薪资：16.5K
# 最高薪资：爬虫工程师（18K）
# --------------------------------------------------
#
# 城市没有岗位时，返回一句「北京：没有找到岗位」，不要崩。
#
# 提示：lines = [] → 一行行 append → "\n".join(lines)
def city_report(job_list, city):
    table = jobs_in_city(job_list,city)
    if len(table) == 0:
        return f"{city}: 没有找到岗位"
    lines = []
    lines.append("-" * 50)
    lines.append(f"{city} | {len(table)}个岗位")
    lines.append("-" * 50)
    for i, job in enumerate(table, 1):
        lines.append(f"{i}. {job.title}   {job.salary}   {job.exp}")
    lines.append(f"平均薪资: {avg_of(table)}k")
    lines.append(f"最高薪资: {top_of(table).title}({parse_salary(top_of(table).salary)}k)")
    lines.append("-" * 50)
    return "\n".join(lines)


# ===============================================================
# 步骤 5：存成文件
# ===============================================================

# save_report(文本, "report_北京.txt") -> 写入文件，返回写了多少行
def save_report(text, filename):
    with open(filename, "w", encoding="utf-8") as f:
        f.write(text)
    return len(text.split("\n"))


# ===============================================================
# 步骤 6：主程序（写完之后一起跑）
# ===============================================================
#
city = input("输入城市名：")
text = city_report(jobs, city)
print()
print(text)

lines = save_report(text, f"report_{city}.txt")
print(f"已保存到 report_{city}.txt，共 {lines} 行")


import json

# with open("test_jobs.json", "w", encoding="utf-8") as f:
#     json.dump(jobs, f, ensure_ascii=False)


# data = [j.__dict__ for j in jobs]                                                #两种方法（存json），这个注释的是第一种
data = [
    {"标题": j.title, "城市": j.city, "薪资": j.salary, "经验": j.exp}
    for j in jobs
]
with open("test_jobs.json", "w", encoding="utf-8") as f:
    json.dump(data, f, ensure_ascii=False, indent=2)

print(data[0])


def load_jobs(fn):                                                        #从json读出来
    with open(fn, "r", encoding="utf-8") as f:
        raw = json.load(f)          # 读出来是「字典列表」

    jobs = []
    for d in raw:
        job = Job(d["标题"], d["城市"], d["薪资"], d["经验"])
        jobs.append(job)
    return jobs


jobs2 = load_jobs("test_jobs.json")
print(jobs2[0].title)      # 应该是 "Python 开发"
print(type(jobs2[0]))      # <class '__main__.Job'>