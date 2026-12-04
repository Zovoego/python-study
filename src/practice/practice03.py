# practice03.py  ——  D3 自测（含提前学的 if / else）
# 规则：先写预测，再跑，跑之前不许改代码。

# ========== A 组：预测输出（可以一起跑）==========

# --- A1 ---
score = 85
if score >= 80:
    print("优秀")
print("结束")           

# --- A2 ---
score = 60
if score >= 80:
    print("优秀")
print("结束")

# --- A3 ---
print(10 == 10)
print(10 != 10)
print(5 > 3 and 2 > 4)
print(5 > 3 or 2 > 4)

# --- A4 ---
print(int("8") + 2)
print(float("8") + 2)
print(str(8) + "2")

# --- A5 ---
name = "  Tom  "
name = name.strip()
if name == "Tom":
    print("HELLO TOM")
else:
    print("WHO?")


# ========== B 组：会报什么错？（一次跑一个）==========

# B1
# if True:
# print("x")       

# B2
# if True
#     print("x")

# B3
# print(int("abc"))


# ========== C 组：这段错在哪？怎么改？ ==========
# 取消注释跑一下，然后说明原因

# age = input("几岁？")
# if age >= 18:
    # print("成年")


# ========== D 组：动手写 ==========

# D1：成绩判断
# 输入一个分数（可能是小数），及格线 60
# 输出「及格」或「不及格」
# 你的代码：
score = float(input("请输入你的分数:"))
if score >= 60:
    print("及格")
else:
    print("不及格")

# D2：登录判断（用 and）
# 正确的用户名是 admin，密码是 123
# 两个都对输出「登录成功」，否则输出「登录失败」
# 你的代码：
a = input("请输入用户名:")
b = input("请输入密码:")
if a == "admin" and b == "123":
    print("登录成功")
else:
    print("登录失败")