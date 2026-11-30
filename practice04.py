# practice04.py  ——  D4 自测
# 规则：先写预测，再跑，跑之前不许改代码。

# ========== A 组：预测输出（可以一起跑）==========

# --- A1 ---
n = 75
if n >= 90:
    print("A")
elif n >= 80:
    print("B")
elif n >= 60:
    print("C")
else:
    print("D")

# --- A2 ---
n = 75
if n >= 60:
    print("及格")
if n >= 70:
    print("中等")
if n >= 90:
    print("优秀")

# --- A3 ---
age = 20
has_card = True
if age >= 18 and has_card:
    print("可以考驾照")
else:
    print("不行")

# --- A4 ---
print(not True)
print(not (5 > 3))
print(True and not False)

# --- A5 ---
x = 5
if x > 0:
    print("正数")
    if x > 10:
        print("而且很大")
print("结束")


# ========== B 组：会报什么错？（一次跑一个）==========

# B1
# age = "18"
# if age >= 18:
#     print("成年")

# B2
# x = 5
# if x = 5:
#     print("ok")


# ========== C 组：这段输出不对，为什么？怎么改？==========
# 输入 95 的时候，它输出「及格」，但应该是「优秀」

# score = 95
# if score >= 60:
#     print("及格")
# elif score >= 90:
#     print("优秀")


# ========== D 组：动手写 ==========

# D1：景区门票
# 身高 < 1.2 米  → 免费
# 身高 1.2 到 1.5 米 → 半价 50 元
# 身高 1.5 米以上 → 全价 100 元
# 用 float(input(...)) 拿身高，输出票价
# 你的代码：
height = float(input("请输入你的身高（米）："))
if height >= 1.5:
    print("全价100元")
elif height >= 1.2:
    print("半价50元")
else:
    print("免费")


# D2：挑战 —— 闰年判断
# 能被 4 整除，但不能被 100 整除  → 是闰年
# 或者能被 400 整除               → 也是闰年
# 其余不是
# 提示：用 and / or 组合条件，整除用 year % 4 == 0
# 你的代码：
year = int(input())
if year % 4==0 and year % 100 !=0:
    print("是闰年")
elif year % 400 ==0:
    print("是闰年")
else:
    print("不是闰年")