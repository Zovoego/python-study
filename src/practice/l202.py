# 202. 快乐数
# 19 → 1²+9²=82 → 8²+2²=68 → 6²+8²=100 → 1²+0²+0²=1  → 快乐数
# 2  → 4 → 16 → 37 → 58 → 89 → 145 → 42 → 20 → 4 → ... → 死循环，不是

def digit_square_sum(n):                                 #求和函数
    total = 0
    while n > 0:
        digit = n % 10
        total += digit ** 2
        n //= 10
    return total

def is_happy_math(n):                                     #第四版：数学解法算到4就一定不会是快乐数
    while n != 1 and n != 4:
        n = digit_square_sum(n)
    return n == 1

def is_happy_set(n):                                      #第三版（第二版的优化版本）
    seen = set()              # 只改这一处
    while n != 1 and n not in seen:
        seen.add(n)           # append → add
        n = digit_square_sum(n)
    return n == 1

# def is_happy(n):                                          #第二版(用两个函数)
#     seen = []
#     while n != 1 and n not in seen:
#         seen.append(n)
#         n = digit_square_sum(n)
#     return n == 1

def is_happy_list(n):
    seen = []                                             #第一版(不用for是因为for循环不知道什么时候结束)
    while n != 1 and n not in seen:
        seen.append(n)
        n = sum(int(d) ** 2 for d in str(n))
    return n == 1

# print(is_happy_list(19))   # True
# print(is_happy_list(2))    # False
# print(is_happy_list(1))    # True
for x in [19, 2, 1, 7]:
    print(x, is_happy_list(x), is_happy_set(x), is_happy_math(x))