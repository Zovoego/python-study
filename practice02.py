# practice02.py  ——  D2 自测
# 规则：先写预测（写在注释里），再跑，最后对照。
#      跑之前不许改代码。猜错了才说明那里没懂。

# ========== A 组：预测输出（可以一起跑）==========

# --- A1 ---
x = "5"
y = x
x = "8"
print(x + y)          # 预测：85

# --- A2 ---
s = " Python "
print(len(s))         # 预测：8
print(s.strip())      # 预测：Python
print(len(s.strip())) # 预测：6

# --- A3 ---
print("a-b-c".split("-"))        # 预测：['a', 'b', 'c']
print("a-b-c".split("-")[1])     # 预测：['b']

# --- A4 ---
t = "Hello"
print(t.replace("l", "L"))   # 预测：HeLLo
print(t)                     # 预测：Hello

# --- A5 ---
a = 5
b = "5"
print(a * 2)          # 预测：10
print(b * 2)          # 预测：55


# ========== B 组：会不会报错？为什么？ ==========
# 一次只取消一行（选中按 Ctrl+/），跑完再试下一行

print("10" + 5)       #会报错，字符串和数字不能直接相加
# print(int("10") + 5)          #不会报错，int()将字符串转化为了数字


# ========== C 组：这段错在哪？怎么改？ ==========
# 取消注释跑一下，然后说明错误原因和两种改法

# age = "20"
# print(age + 1)             #字符串和数字不能直接相加，将age转化为数字即可(int(age))或者将数字转化为字符串str(1)


# ========== D 组：动手写 ==========

# D1：把下面的值洗干净，输出全小写、没有空格的形式
# 要求输出：python
# raw = "  PYTHON  "
# 你的代码：
raw = "  PYTHON  "
raw = raw.strip().lower()
print(raw)


# D2：拆开这条记录，输出下面这一行
# 输入：record = "苹果,3,5"
# 输出：买了 3 个苹果，总价 15 元
# 提示：3 和 5 拆出来是字符串，要用 int() 转成数字才能相乘
# record = "苹果,3,5"
# 你的代码：
record = "苹果,3,5"
record = record.split(",")
fruit = record[0]
quantity = record[1]
price = record[2]
print(f"买了 {quantity} 个 {fruit}，总价 {int(quantity) * int(price)} 元")