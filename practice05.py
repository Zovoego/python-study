# practice05.py  ——  D5 自测（列表）
# 规则：先写预测，再跑，跑之前不许改代码。

# ========== A 组：预测输出（可以一起跑）==========

# --- A1 ---
nums = [10, 20, 30, 40, 50]
print(nums[1:3])
print(nums[-2:])
print(nums[:2])

# --- A2 ---
nums = [1, 2, 3]
nums.append(4)
nums.insert(0, 0)
nums.remove(2)
print(nums)

# --- A3 ---
nums = [3, 1, 2]
result = nums.sort()
print(result)
print(nums)

# --- A4 ---
nums = [3, 1, 2]
print(sorted(nums))
print(nums)

# --- A5 ---
nums = [10, 20, 30]
x = nums.pop()
print(x)
print(nums)

# --- A6 ---
nums = [1, 2, 3]
print(nums[1:100])


# ========== B 组：会报什么错？（一次跑一个）==========

# B1
# nums = [1, 2, 3]
# print(nums[5])

# B2
# nums = [1, 2, 3]
# print(nums["a"])


# ========== C 组：输出不对，为什么？怎么改？==========
# 期望输出 ['Python', 'Java', 'Go']

# jobs = ["Python", "Java"]
# jobs = jobs.append("Go")
# print(jobs)


# ========== D 组：动手写 ==========

# D1：算购物清单
# prices = [12.5, 30, 8.8, 45]
# 输出四行：
#   总价：96.3
#   最贵：45
#   最便宜：8.8
#   升序： [8.8, 12.5, 30, 45]
# 提示：sum / max / min / sorted，注意总价保留 1 位小数
# 你的代码：
prices = [12.5, 30, 8.8, 45]
print(f"总价：{sum(prices):.1f}")
print(f"最贵：{max(prices)}")
print(f"最便宜：{min(prices)}")
print(sorted(prices))

# D2：拆分 + 修改
# raw = "Python, Java, Go, Rust"
# 1. 拆成列表
# 2. 把 Rust 删掉
# 3. 在末尾加一个 C++
# 4. 打印最终的列表和长度
# 你的代码：
raw = "Python, Java, Go, Rust"
raw = raw.split(", ")
print(raw)
raw.remove("Rust")
raw.append("C++")
print(raw)
print(len(raw))