# d12.py —— D12：遍历的三种出口
# 规则：先想「这题要交什么」，再动手写。
# 每道题上面标了出口编号，写完自己对一下。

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
# 出口 1：交回「一个数」
#   套路：准备一个变量 → 遍历 → 每轮更新它 → return 它
# ===============================================================

# ---- 1-1 最高薪资是多少 ----
# highest_salary(jobs) -> 25
# （注意：parse_salary 取的是下限，所以 25-40K 算 25）
def highest_salary(job_list):
    # highest = 0    原来的代码，下面是改了过后的
    highest = parse_salary(job_list[0]["薪资"])
    for job in job_list:
        if parse_salary(job["薪资"]) > highest:
            highest = parse_salary(job["薪资"])
    return highest


# ---- 1-2 平均薪资下限 ----
# avg_salary(jobs) -> 15.67 左右
def avg_salary(job_list):
    total = 0
    for job in job_list:
        total = total + parse_salary(job["薪资"])
    avg = round(total / len(job_list), 2)
    return avg


# ---- 1-3 北京有几个岗位 ----
# count_city(jobs, "北京") -> 2
def count_city(job_list, city):
    count = 0
    for job in job_list:
        if job["城市"] == city:
            count = count + 1
    return count


# def lowest_salary(job_list):
#     lowest = 0                 # ← 没改,如果比较最小的话就不行
#     for job in job_list:
#         if parse_salary(job["薪资"]) < lowest:
#             lowest = parse_salary(job["薪资"])
#     return lowest


# ===============================================================
# 出口 2：交回「一个新列表」
#   套路：准备空列表 → 遍历 → 满足条件就 append → return 它
# ===============================================================

# ---- 2-1 薪资下限 >= 18 的岗位标题 ----
# titles_above(jobs, 18) -> ['爬虫工程师', '算法工程师']
def titles_above(job_list, n):
    titles = []
    for job in job_list:
        if parse_salary(job["薪资"]) >= n:
            titles.append(job["标题"])
    return titles


# ---- 2-2 所有城市的名字（去重，保持出现顺序） ----
# all_cities(jobs) -> ['北京', '上海', '深圳', '杭州']
# 提示：用列表判断 "in" 去重
def all_cities(job_list):
    result = []
    for job in job_list:
        if job["城市"] not in result:
            result.append(job["城市"])
    return result


# ===============================================================
# 出口 3：交回「一个元素（或它的某个字段）」
#   套路：先假设第一个 → 遍历 → 更好就替换 → return 它
# ===============================================================

# ---- 3-1 薪资最高的那个岗位的标题 ----
# top_title(jobs) -> '算法工程师'
def top_title(job_list):
    top = job_list[0]
    for job in job_list:
        if parse_salary(job["薪资"]) > parse_salary(top["薪资"]):
            top = job
    return top["标题"]


# ---- 3-2 找第一个北京的岗位标题，找不到返回 "没有" ----
# first_in_city(jobs, "北京") -> 'Python 开发'
# first_in_city(jobs, "广州") -> '没有'
# 提示：找到就可以直接 return，不用等循环跑完
def first_in_city(job_list, city):
    for job in job_list:
        if job["城市"] == city:
            return job["标题"]
    return "没有"


# ===============================================================
# 验证（写完再取消注释）
# ===============================================================
# print(highest_salary(jobs))        # 25
# print(avg_salary(jobs))           # 15.666...
# print(count_city(jobs, "北京"))     # 2
# print(titles_above(jobs, 18))      # ['爬虫工程师', '算法工程师']
# print(all_cities(jobs))            # ['北京', '上海', '深圳', '杭州']
# print(top_title(jobs))             # 算法工程师
# print(first_in_city(jobs, "北京"))  # Python 开发
# print(first_in_city(jobs, "广州"))  # 没有
print(first_in_city(jobs, "北京"))   # Python 开发
print(first_in_city(jobs, "深圳"))   # 算法工程师
print(first_in_city(jobs, "广州"))   # 没有