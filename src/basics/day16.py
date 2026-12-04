# day16.py —— D16：JSON
# 跑完点开 job.json 看一眼内容

import json

job = {
    "标题": "Python 开发",
    "城市": "北京",
    "薪资": "15-25K",
    "标签": ["急招", "双休", "五险一金"],      # ← CSV 存不了这种嵌套
}

# # ========== 1. 存成文件 ==========
# with open("job.json", "w", encoding="utf-8") as f:
    # json.dump(job, f, ensure_ascii=False, indent=2)
# print("写好了")


# # ========== 2. 读回来 ==========
# # 放开这段：读回来应该还是字典，标签还是列表
# with open("job.json", "r", encoding="utf-8") as f:
#     data = json.load(f)

# print(data)
# print(type(data))          # <class 'dict'>
# print(data["标签"])        # ['急招', '双休', '五险一金']


# ========== 3. 字符串形式（不落文件） ==========
# 放开这段：dumps / loads 是给「字符串」用的，不是文件
text = json.dumps(job, ensure_ascii=False)
print(text)

back = json.loads(text)
print(back == job)         # True


# ========== 4. 列表也能存 ==========
# 放开这段：不只是字典，整个列表的列表也能存
jobs = [
    {"标题": "Python 开发", "城市": "北京", "薪资": "15-25K"},
    {"标题": "数据分析", "城市": "上海", "薪资": "12-20K"},
]

with open("jobs.json", "w", encoding="utf-8") as f:
    json.dump(jobs, f, ensure_ascii=False, indent=2)

with open("jobs.json", "r", encoding="utf-8") as f:
    loaded = json.load(f)

print(loaded)
print(type(loaded))        # <class 'list'>
print(type(loaded[0]))     # <class 'dict'>
