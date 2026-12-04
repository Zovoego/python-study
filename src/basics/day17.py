# day17.py —— D17：类

# ========== 1. 先看字典的问题 ==========
job = {"标题": "Python 开发", "城市": "北京", "薪资": "15-25K"}
# print(job["标题"])

# 键名写错了会怎样？把下面这行的注释去掉试试
# print(job["标提"])


# ========== 2. 空类：最简的类 ==========
# class Job:
#     pass


# j = Job()
# print(j)          # 这是什么？
# print(type(j))    # 这个呢？


# class Job:
#     pass

# j = Job()
# print(j.__dict__)       # <-- 新加：先看空的

# j.title = "Python 开发"
# print(j.__dict__)       # <-- 新加：再看装了什么

# print(j.title, j.city)


# ========== 3. 给它装数据 ==========
# j.title = "Python 开发"
# j.city = "北京"
# print(j.title, j.city)

# 属性名写错了会怎样？把下面这行的注释去掉试试
# print(j.titl)


# ========== 4. __init__：创建时就装好 ==========
# 先把 2、3 节注释掉，再放开这段
# class Job2:
#     def __init__(self, title, city, salary):
#         self.title = title
#         self.city = city
#         self.salary = salary

# j2 = Job2("Python 开发", "北京", "15-25K")
# print(j2.__dict__)
# print(j2.title, j2.city, j2.salary)
# print(type(j2))
# j3 = Job2("数据分析")


# # 1. 顺序反了，不报错
# j4 = Job2("北京", "Python 开发", "15-25K")
# print(j4.title, j4.city)

# # 2. 用关键字，乱序也对
# j5 = Job2(city="上海", title="数据分析", salary="12-20K")
# print(j5.title, j5.city)

# # 3. 关键字写错名字
# j6 = Job2(titel="Python 开发", city="北京", salary="15-25K")


# ========== 5. 方法：让对象自己会做事 ==========
class Job3:
    def __init__(self, title, city, salary):
        self.title = title
        self.city = city
        self.salary = salary

    def show(self):
        print(f"{self.title} | {self.city} | {self.salary}")

# j3 = Job3("数据分析", "上海", "12-20K")
# j3.show()
# # Job3.show(j3)
# print(j3.show)
# print(Job3.show)
# Job3.show(j3)


# ========== 6. 列表里装对象 ==========
# 放开这段前，先把第 5 节也放开（Job3 要在）
jobs = [
    Job3("Python 开发", "北京", "15-25K"),
    Job3("数据分析", "上海", "12-20K"),
    Job3("爬虫工程师", "北京", "18-28K"),
]
for one in jobs:
    one.show()