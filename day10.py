# day10.py —— D10：综合 · 岗位报告
# 目标：不学新语法，用 D1–D9 的全部东西，写一个能跑的「岗位分析程序」。
# 结构：数据 → 清洗/解析 → 统计 → 输出

jobs = [
    {"标题": "Python 开发",    "城市": "北京", "薪资": "15-25K", "公司": "某科技"},
    {"标题": "数据分析",       "城市": "上海", "薪资": "12-20K", "公司": "某数据"},
    {"标题": "爬虫工程师",     "城市": "北京", "薪资": "18-28K", "公司": "某信息"},
    {"标题": "算法工程师",     "城市": "北京", "薪资": "25-40K", "公司": "某智能"},
    {"标题": "后端开发",       "城市": "深圳", "薪资": "20-35K", "公司": "某网络"},
    {"标题": "大模型应用开发", "城市": "北京", "薪资": "30-50K", "公司": "某 AI"},
    {"标题": "数据挖掘",       "城市": "上海", "薪资": "22-35K", "公司": "某电商"},
    {"标题": "AI 应用实习生",  "城市": "杭州", "薪资": "6-10K",  "公司": "某云"},
    {"标题": "Python 爬虫",    "城市": "深圳", "薪资": "14-22K", "公司": "某传媒"},
    {"标题": "数据工程师",     "城市": "上海", "薪资": "20-32K", "公司": "某金融"},
]


# ============ 第 1 步：解析薪资（昨天写过，直接拿来用）============
def parse_salary(s):
    low = s.split("-")[0]
    low = low.replace("K", "").replace("k", "")
    return int(low)


# ============ 第 2 步：统计每个城市（这一步是今天的新东西）============
def city_summary(job_list):
    """
    返回一个字典，形如：
    {
        "北京": {"数量": 4, "平均": 22.0},
        "上海": {"数量": 3, "平均": 18.0},
        ...
    }
    """
    # 提示：外层字典 + 内层字典
    #   先 counts = {}                    空字典
    #   遍历每个 job，拿到 city
    #   如果 city 不在 counts 里，就先初始化一个底：
    #       counts[city] = {"数量": 0, "薪资总和": 0}
    #   然后累加：数量 +1、薪资总和 + parse_salary(...)
    #   最后再遍历一遍 counts，把"薪资总和"变成"平均"
    #
    # 你的代码：
    counts = {}
    for job in job_list:
        city = job["城市"]
        if city not in counts:
            counts[city] = {"数量": 0, "薪资总和": 0}
        counts[city]["数量"] = counts[city]["数量"] + 1
        counts[city]["薪资总和"] = counts[city]["薪资总和"] + parse_salary(job["薪资"])
        for info in counts.values():
            info["平均"] = round(info["薪资总和"] / info["数量"], 1)
    return counts


# ============ 第 3 步：输出报告 ============
# def print_report(job_list):
#     """打印一份按平均薪资从高到低排序的报告"""
#     # 提示：
#     #   1. 先拿到 summary = city_summary(job_list)
#     #   2. 转成列表：items = list(summary.items())
#     #      形如 [("北京", {"数量": 4, "平均": 22.0}), ...]
#     #   3. 排序：items.sort(key=lambda x: x[1]["平均"], reverse=True)
#     #      （lambda 今天第一次见，先照抄，下面讲）
#     #   4. 逐行 print，格式自己定
#     # 你的代码：
#     summary = city_summary(job_list)
#     rows = []
#     for city,info in summary.items():
#         rows.append((info["平均"], city, info["数量"]))
#     rows.sort(reverse=True)
#     print("=" * 46)
#     print("岗位报告（按平均薪资从高到低）")
#     print("=" * 46)
#     for avg, city, count in rows:
#         print(f"{city}｜{count} 个岗位｜平均 {avg}K")
#     print("=" * 46)
    

# # ============ 第 4 步：跑起来 ============
# print_report(jobs)


# ---------- 临时验证用（做第 2 步时先放开这一段）----------
# for job in jobs:
#     print(job["城市"], "|", job["标题"], "|", parse_salary(job["薪资"]))
# print(city_summary(jobs))
def build_report(job_list):
    """生成报告内容，返回「一行的列表」"""
    summary = city_summary(job_list)

    rows = []
    for city, info in summary.items():
        rows.append((info["平均"], city, info["数量"]))
    rows.sort(reverse=True)

    lines = []
    lines.append("=" * 46)
    lines.append("岗位报告（按平均薪资从高到低）")
    lines.append("=" * 46)
    for avg, city, count in rows:
        lines.append(f"{city}｜{count} 个岗位｜平均 {avg}K")
    lines.append("=" * 46)
    return lines


def print_report(job_list):
    """打到屏幕上"""
    for line in build_report(job_list):
        print(line)


def save_report(job_list, filename="report.txt"):
    """写进文件"""
    lines = build_report(job_list)
    with open(filename, "w", encoding="utf-8") as f:
        f.write("\n".join(lines))
    print(f"已保存到 {filename}")
print_report(jobs)
print(build_report(jobs))
# save_report(jobs)