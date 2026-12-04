# day09.py —— D9：函数（第 2 段）

# ---------- 3. print 还是 return ----------


# def calc_bmi(height, weight):
#     return weight / (height ** 2)


# bmi = calc_bmi(1.75, 75)
# print("用 return 拿到的值：", bmi)
# print(f"格式化一下：{bmi:.2f}")

# print()


# def calc_bmi_print(height, weight):
#     print(weight / (height ** 2))


# bmi2 = calc_bmi_print(1.75, 75)
# print("用 print 拿到的值：", bmi2)

# # ---------- 4. 有了返回值，函数才能被组合 ----------
# print()


# def bmi_category(bmi):
#     if bmi < 18.5:
#         return "偏瘦"
#     elif bmi < 24:
#         return "正常"
#     elif bmi < 28:
#         return "超重"
#     else:
#         return "肥胖"


# value = calc_bmi(1.75, 75)
# print(f"BMI {value:.2f}，属于：{bmi_category(value)}")
# def test():
#     print("第一行")
#     return "我是返回值"
#     print("第三行")

# result = test()
# print(result)


# ---------- 5. 作用域：函数里改的，外面看不见 ----------
# print()
# total = 0


# def try_change():
#     total = 100
#     print("函数里 total =", total)


# try_change()
# print("函数外 total =", total)


# ---------- 6. 那个经典错误 ----------
# print()
# count = 0


# def inc():
#     count = count + 1


# inc()
count = 0

def show2():
    print("开始了")     # ← 新加的
    print(count)
    count = 1

show2()