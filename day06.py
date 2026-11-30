# day06.py —— D6：for 循环

jobs = ["Python", "Java", "Go", "Rust", "C++"]

# ---------- 1. 笨办法：一个一个写 ----------
# print(jobs[0])
# print(jobs[1])
# print(jobs[2])

# print("----------")

# ---------- 2. for：让代码自己重复 ----------
# for j in jobs:
    # print(j)

# print("----------")

# ---------- 3. range：没有列表的时候 ----------
# 下面这段先别跑，先想一想会输出什么
# for i in range(5):          
    # print(i)             #输出0, 1, 2, 3, 4
# print(range(5))
# ---------- 4. 累加 ----------
# 先把上面三节的代码注释掉，再放开这段
# result = 0
# for n in range(1, 6):
    # result = result * n
# print(result)
for i,j in enumerate(jobs,1):
    print(i,j)