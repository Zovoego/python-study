# practice09.py —— D9 自测：函数
# 规则：A/C 组先在心里写下答案，再跑；
#       B 组一次只取消一行注释，跑完再试下一行；
#       D 组自己手写代码，写完跑通再往下。

# ============ A 组：看懂函数（先猜，再跑）============

# --- A1 ---
# # 猜：打印什么？
# def f(x):
#     x = x + 1
#     x = x * 2
#     return x

# print(f(3))


# # --- A2 ---
# # 猜：会打印几行？分别是什么？
# def g(name):
#     print("你好，" + name)

# r = g("张三")
# print(r)


# # --- A3 ---
# # 猜：两个 print 分别打印什么？
# def h(n):
#     if n > 0:
#         return "正"
#     return "非正"
#     print("这行永远不执行")

# print(h(5))
# print(h(-1))


# # --- A4 ---
# # 猜：两个 print 分别打印什么？
# def describe(name, city="北京"):
#     return f"{name}在{city}"

# print(describe("张三"))
# print(describe("李四", "上海"))


# ============ B 组：会不会报错？为什么？（一次跑一个）============

# --- B1 ---
# total = 0
#
# def add(n):
#     total = total + n
#
# add(5)
# print(total)


# --- B2 ---
# def calc(a, b):
#     print(a + b)
#
# result = calc(3, 4) + 1
# print(result)


# ============ C 组：预测输出 ============

# --- C1 ---
# 猜：两行分别打印什么？
# x = 10
#
# def change():
#     x = 20
#     print("里面", x)
#
# change()
# print("外面", x)


# --- C2 ---
# 猜：三行分别打印什么？
# def categorize(bmi):
#     if bmi < 18.5:
#         return "偏瘦"
#     elif bmi < 24:
#         return "正常"
#     return "超重"
#
# print(categorize(17))
# print(categorize(22))
# print(categorize(25))


# ============ D 组：动手写 ============

jobs = [
    {"标题": "Python 开发", "城市": "北京", "薪资": "15-25K"},
    {"标题": "数据分析", "城市": "上海", "薪资": "12-20K"},
    {"标题": "爬虫工程师", "城市": "北京", "薪资": "18-28K"},
    {"标题": "算法工程师", "城市": "北京", "薪资": "25-40K"},
]


# --- D1：统计某个城市有几个岗位 ---
# 要求：写函数 count_city(job_list, city)，返回这个城市的岗位数量
# 例如：count_city(jobs, "北京") → 3
# 提示：函数里 count = 0，循环，命中就 +1，最后 return count
# 你的代码：
def count_city(job_list,city):
    count = 0
    for job in job_list:          # 改成参数名:
        if city == job["城市"]:
            count = count + 1
    return count

# --- D2：把 "15-25K" 变成数字 15 ---
# 要求：写函数 parse_salary(s)，返回薪资下限（整数）
# 例如：parse_salary("15-25K") → 15，parse_salary("25-40K") → 25
# 提示：先用 split("-") 拆开，取第 0 个，再想办法去掉 "K"
#       注意 "15" 可以直接 int()，"25K" 不行
# 你的代码：
def parse_salary(s):
    s = s.split("-")
    return int(s[0])            #还有更好的写法，用replace



# --- D3：算所有岗位的平均薪资下限 ---
# 要求：写函数 avg_salary(job_list)，返回平均下限（保留两位小数或整数都行）
# 例如：jobs 的下限是 15、12、18、25，平均 17.5
# 提示：用 D2 写的 parse_salary，遍历累加，最后除以数量
# 你的代码：
def avg_salary(job_list):
    total = 0
    for job in job_list:
        total = total + parse_salary(job["薪资"])
    avg = total / len(job_list)
    return avg



# --- 全部写完后，取消下面的注释验证 ---
print(count_city(jobs, "北京"))   # 期望 3
print(count_city(jobs, "上海"))   # 期望 1
print(parse_salary("15-25K"))     # 期望 15
print(avg_salary(jobs))           # 期望 17.5
# print(count_city([], "北京"))