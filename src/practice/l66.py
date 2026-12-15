# 给一个非负整数的数组 digits（每一位是一个数字，最高位在最前面），对它加一，返回结果数组

def plus_one(digits):
    # i = len(digits) - 1                # （第二种解法）先找第一个不是 9 的
    # while i >= 0 and digits[i] == 9:   # 从后往前把所有 9 先变 0
    #     digits[i] = 0
    #     i -= 1
    # if i >= 0:
    #     digits[i] += 1                 # 第一个不是 9 的 +1，停
    # else:
    #     digits.insert(0, 1)            # 全是 9
    # return digits

    for i in range(len(digits) - 1, -1, -1):                   # 下面的优化版本（同时这个也是标准写法）
        if digits[i] < 9:          # 先判断再加一，少一次 += 1
            digits[i] += 1
        return digits
    digits[i] = 0
    return [1] + digits

    # for d in range(len(digits) - 1, - 1, - 1):          # 1. 从最后一位往前看（range(len(digits)-1, -1, -1)）
    #     digits[d] = digits[d] + 1                       # 2. 这一位 +1：
    #     if digits[d] < 10:                              #- 如果 < 10 → 不进位了，直接 return digits
    #         return digits
    #     else:
    #         digits[d] = 0                               #- 如果 == 10 → 这一位变 0，继续看前一位（进位）
    #     continue
    # return [1] + digits                                 # 3. 循环走完（每位都进位）= 全是 9 → 最前面插 1，return


print(plus_one([1, 2, 3]))        # → [1, 2, 4]
print(plus_one([4, 3, 2, 1]))     # → [4, 3, 2, 2]
print(plus_one([9]))              # → [1, 0]
print(plus_one([9, 9]))           # → [1, 0, 0]