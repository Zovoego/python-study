# d25_try.py —— D25：try/except 三个实验
import json

# ============ 实验 1：读不存在的文件 ============
# print("=== 1. 不加 try，看它怎么崩 ===")
# with open("不存在的文件.txt", "r", encoding="utf-8") as f:
#     print(f.read())

# print("这一行还能跑吗？")


# ---------- 跑完上面，把下面解注释，再跑一次 ----------
# print()
# print("=== 2. 加 try，看它怎么活 ===")
# try:
#     with open("不存在的文件.txt", "r", encoding="utf-8") as f:
#         print(f.read())
# except FileNotFoundError:
#     print("接住了：文件不存在")
# print("程序没有崩，继续往下走")


# ============ 实验 2：int("abc") ============
# print()
# print("=== 3. int('abc') 不加 try ===")
# print(int("abc"))

# print()
# print("=== 4. int('abc') 加 try ===")
# try:
#     print(int("abc"))
# except ValueError:
#     print("接住了：'abc' 转不成整数")


# ============ 实验 3：json.load 坏文本 ============
# print()
# print("=== 5. json.load 坏文本，不加 try ===")
# with open("坏数据.json", "w", encoding="utf-8") as f:
#     f.write("{这不是合法的json")
# with open("坏数据.json", "r", encoding="utf-8") as f:
#     print(json.load(f))

print()
print("=== 6. json.load 坏文本，加 try ===")
try:
    with open("坏数据.json", "r", encoding="utf-8") as f:
        print(json.load(f))
except json.JSONDecodeError:
    print("接住了：这不是合法的 JSON")
