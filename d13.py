# d13.py —— D13：一次遍历，得到一张表
# 目标：从「数一个」变成「建一张表，然后随便查」
# 规则：每个函数先想「表长什么样」，再动手。

jobs = [
    {"标题": "Python 开发", "城市": "北京", "薪资": "15-25K", "经验": "3-5年"},
    {"标题": "数据分析",    "城市": "上海", "薪资": "12-20K", "经验": "1-3年"},
    {"标题": "爬虫工程师",  "城市": "北京", "薪资": "18-28K", "经验": "3-5年"},
    {"标题": "算法工程师",  "城市": "深圳", "薪资": "25-40K", "经验": "5-10年"},
    {"标题": "测试开发",    "城市": "上海", "薪资": "10-16K", "经验": "1-3年"},
    {"标题": "后端开发",    "城市": "杭州", "薪资": "14-22K", "经验": "3-5年"},
]


def parse_salary(s):
    """把 "15-25K" 变成 15（下限）"""
    low = s.split("-")[0]
    low = low.replace("K", "").replace("k", "")
    return int(low)


# ===============================================================
# 组 A：计数 —— 字段名变成参数
#   套路：空字典 → 遍历 → d[k] = d.get(k, 0) + 1 → return 它
# ===============================================================

# ---- A1 按任意字段数一数 ----
# count_by(jobs, "城市") -> {"北京": 2, "上海": 2, "深圳": 1, "杭州": 1}
# count_by(jobs, "经验") -> {"3-5年": 3, "1-3年": 2, "5-10年": 1}
# 提示：job[field] —— field 是个字符串变量，不是写死的 "城市"
def count_by(job_list, field):
    d = {}
    for job in job_list:
        a = job[field]
        d[a] = d.get(a,0) + 1
    return d



# ---- A2 按城市数一数（用 A1 的思路，但自己写一遍）----
# count_city_all(jobs) -> {"北京": 2, "上海": 2, "深圳": 1, "杭州": 1}
def count_city_all(job_list):
    d = {}
    for job in job_list:
        city = job["城市"]
        d[city] = d.get(city, 0) + 1
    return d


# ===============================================================
# 组 B：分组 —— 比计数多留住东西
#   套路：空字典 → 遍历 → 没有就建空列表 → append → return
# ===============================================================

# ---- B1 把岗位按城市分堆 ----
# group_by(jobs, "城市") -> {"北京": [{...}, {...}], "上海": [{...}, {...}], ...}
# 提示：值是「列表」，列表里装「整个字典」
def group_by(job_list, field):
    d = {}
    for job in job_list:
        k = job[field]
        if k not in d:
            d[k] = []
        d[k].append(job)
    return d


# ---- B2 分堆，但每堆只留标题 ----
# group_titles(jobs, "城市") -> {"北京": ["Python 开发", "爬虫工程师"], ...}
def group_titles(job_list, field):
    d = {}
    for job in job_list:
        k = job[field]
        if k not in d:
            d [k] = []
        d[k].append(job["标题"])
    return d


# ===============================================================
# 组 C：用表回答查询
# ===============================================================

# ---- C1 查表：某城市有哪些岗位标题 ----
# titles_in(jobs, "北京") -> ["Python 开发", "爬虫工程师"]
# titles_in(jobs, "广州") -> []
# 提示：先调 B2 建表，再从表里取
def titles_in(table, city):
    return table.get(city, [])
table = group_titles(jobs, "城市")


# ---- C2 用表找：平均薪资最高的城市 ----
# best_city(jobs) -> "深圳"（平均 25）
# 提示：先按城市分组，再算每组的平均，再用出口 3 找最大
def avg_salary_of(v):
    total = 0
    for job in v:
        total = total + parse_salary(job["薪资"])
    return total / len(v)


def best_city(job_list):
    d = group_by(job_list, "城市")            #创建了一个字典      
    best_name = ""                            #定义最大的名字
    best_avg = 0                              #定义最大平均数
    for k,v in d.items():
        # print(k,v,len(v))                   #这行是来看遍历结果的，
        avg = avg_salary_of(v)
        if avg > best_avg:
            best_avg = avg
            best_name = k
    return best_name



# ===============================================================
# 组 D：字典当映射用
# ===============================================================

# ---- D1 标题 -> 薪资下限 ----
# salary_map(jobs) -> {"Python 开发": 15, "数据分析": 12, ...}
def salary_map(job_list):
    d = {}
    for job in job_list:
        k = job["标题"]
        d[k] = parse_salary(job["薪资"])
    return d


# ===============================================================
# 验证（写完再取消注释）
# ===============================================================
# print(count_by(jobs, "城市"))       # {'北京': 2, '上海': 2, '深圳': 1, '杭州': 1}
# print(count_by(jobs, "经验"))       # {'3-5年': 3, '1-3年': 2, '5-10年': 1}
# print(count_city_all(jobs))         # {'北京': 2, '上海': 2, '深圳': 1, '杭州': 1}
# print(group_by(jobs, "城市"))       # {'北京': [{...}, {...}], ...}
# print(group_titles(jobs, "城市"))   # {'北京': ['Python 开发', '爬虫工程师'], ...}
# print(titles_in(jobs, "北京"))      # ['Python 开发', '爬虫工程师']
# print(titles_in(jobs, "广州"))      # []
print(best_city(jobs))              # 深圳
# print(salary_map(jobs))             # {'Python 开发': 15, ...}