# day08.py —— D8：字典

# ---------- 1. 列表的麻烦 ----------
# job_list = ["Python 开发", "某科技", "15-25K", "北京"]
# print(job_list[0])
# print(job_list[2])

# ---------- 2. 字典 ----------
# job = {
#     "标题": "Python 开发",
#     "公司": "某科技",
#     "薪资": "15-25K",
#     "城市": "北京",
# }

# print(job["标题"])
# print(job["薪兹"])
# print(job)
# print(job.get("薪兹"))             # 再跑这个
# print(job.get("薪兹", "面议"))      # 最后这个
job = {
    "标题": "Python 开发",
    "公司": "某科技",
    "薪资": "15-25K",
    "城市": "北京",
}

# job["薪资"] = "20-30K"
# job["学历"] = "本科"
# del job["城市"]

# print(job)
# print(len(job))
# for k in job:
#     print(k)          # 只有键

# for v in job.values():
#     print(v)          # 只有值

for k, v in job.items():
    print(f"{k}：{v}")  # 键和值都有
# jobs = [
#     {"标题": "Python 开发", "城市": "北京", "薪资": "15-25K"},
#     {"标题": "数据分析",   "城市": "上海", "薪资": "12-20K"},
#     {"标题": "爬虫工程师", "城市": "北京", "薪资": "18-28K"},
# ]
# for job in jobs:
#     if job["城市"] in ["北京","上海"]:
#         print(job["标题"])