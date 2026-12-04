# practice06.py  ——  D6 自测（for 循环）
# 规则：先写预测，再跑，跑之前不许改代码。

# ========== A 组：预测输出（可以一起跑）==========

# --- A1 ---
# nums = [1, 2, 3]
# total = 0
# for n in nums:
#     total = total + n
# print(total)

# # --- A2 ---
# for i in range(3):
#     print(i)

# # --- A3 ---
# for i in range(1, 4):
#     print(i)

# # --- A4 ---
# for i in range(2, 10, 3):
#     print(i)

# # --- A5 ---
# words = ["a", "b", "c"]
# for i, w in enumerate(words):
#     print(i, w)

# # --- A6 ---
# print("=== A6 上半 ===")
# total = 0
# for n in range(1, 4):
#     total = total + n
#     print(total)
# print("结束")

# print("=== A6 下半 ===")
# total = 0
# for n in range(1, 4):
#     total = total + n
# print(total)


# ========== B 组：会报什么错？（一次跑一个）==========

# B1
# for i in range(3)
#     print(i)

# B2
# for i in range(3):
# print(i)


# ========== C 组：输出不对，为什么？怎么改？==========
# 期望：6

# nums = [1, 2, 3]
# total = 0
# for n in nums:
#     total = n + total
# print(total)


# ========== D 组：动手写 ==========

# D1：1 到 100 的和
# 提示：range(1, 101)
# 你的代码：
# total = 0
# for n in range(1,101):
#     total = total + n
# print(total)

# D2：数一数有几个偶数
# nums = [3, 8, 12, 7, 20, 15]
# 用 for + if 遍历，数出偶数的个数
# 提示：先 count = 0，遇到偶数就 count = count + 1
# 你的代码：
# nums = [3, 8, 12, 7, 20, 15]
# count = 0
# for n in nums:
#     if n % 2 == 0:
#         count = count + 1
# print(f"偶数的个数：{count}个")

# D3：把列表拼成一句话
# words = ["我", "爱", "Python"]
# 用 for 拼成 "我爱Python" 并打印
# 提示：先 result = ""，每次 result = result + w
# 你的代码：
# words = ["我", "爱", "Python"]
# result = ""
# for w in words:
#     result = result + w
# print(result)