# day07.py —— D7：while 循环

# ---------- 1. 最简单的 while ----------
# i = 1
# while i <= 5:
#     print(i)
#     i = i + 1

# print("结束了，i =", i)

# ---------- 2. 死循环（小心！）----------
# 下面这段放开跑，2 秒后按 Ctrl+C 停
# i = 1
# while i <= 5:
#     print(i)

# ---------- 3. 猜数字 ----------
# 先把上面两段注释掉，再放开这段
import random

secret = random.randint(1, 10)
count = 0

# while True:
#     guess = int(input("猜一个 1-10 的数："))
#     count = count + 1

#     if count >4:
#         print(f"你的5次机会用完了,答案是{secret}")
#         break
#     elif guess > secret:
#         print("大了")
#     elif guess < secret:
#         print("小了")
#     else:
#         print(f"猜对了！你用了 {count} 次")
#         break
# print(random.randint(1, 10))
# print(random.randint(1, 10))
# print(random.randint(1, 10))
while True:
    guess = int(input("猜一个 1-10 的数："))
    count = count + 1

    if guess == secret:                      # ① 最优先：猜中了
        print(f"猜对了！你用了 {count} 次")
        break

    if count >= 5:                            # ② 次数用完
        print(f"机会用完了，答案是 {secret}")
        break

    if guess > secret:                        # ③ 都没中，给提示
        print("大了")
    else:
        print("小了")