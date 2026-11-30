# day03.py  ——  D3：让程序问你问题
# 运行：Ctrl+F5，然后在下面的终端里打字，按回车

# ---------- 1. 最简单的对话 ----------
# name = input("你叫什么？")
# print("你好，" + name + "！")

# ---------- 2. 这里藏着昨天那个坑 ----------
# 第一步跑通后再取消注释
# age = int(input("你几岁？"))
# print(age + 1)
height = float(input("你多高?"))
weight = float(input("你多重?"))
bmi = weight / (height ** 2)
print(f"你的BMI是:{bmi:.2f}")
if bmi >= 24:
    print("你有点胖哦")
else:
    print("你很健康")