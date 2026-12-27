# 楼梯有 n 阶，每次可以爬 1 阶 或 2 阶。爬到第 n 阶有多少种不同走法？

import math
from functools import lru_cache

def climb_stairs_formula(n):
    # f(n) 是斐波那契 F(n+1)（F1=1,F2=1）
    def fib(k):                       # 通项公式（数学解法，浮点有误差）
        s = math.sqrt(5)
        return (1 / s) * (((1 + s) / 2) ** k - ((1 - s) / 2) ** k)
    return round(fib(n + 1))

@lru_cache(maxsize=None)
def climb_stairs_memo(n):           # 递归 + 记忆化（把算过的存起来）
    if n <= 2:
        return n
    return climb_stairs_memo(n - 1) + climb_stairs_memo(n - 2)
# @lru_cache 自动缓存每个 n 的结果 → 每个 n 只算一次，O(n) 时间 / O(n) 空间。

def climb_stairs(n):
    # if n <= 2:             # 矩阵快速幂（斐波那契的 O(log n) 玩法）
    #     return n
    # def mul(A, B):
    #     return [[A[0][0]*B[0][0] + A[0][1]*B[1][0], A[0][0]*B[0][1] + A[0][1]*B[1][1]],
    #             [A[1][0]*B[0][0] + A[1][1]*B[1][0], A[1][0]*B[0][1] + A[1][1]*B[1][1]]]
    # def power(M, k):
    #     R = [[1, 0], [0, 1]]
    #     while k:
    #         if k & 1:
    #             R = mul(R, M)
    #         M = mul(M, M)
    #         k >>= 1
    #     return R
    # M = power([[1, 1], [1, 0]], n - 2)
    # return M[0][0] * 2 + M[0][1] * 1
# [f(n), f(n-1)] 满足矩阵递推 M = [[1,1],[1,0]]，快速幂把乘方降到 log 次。

    # if n <= 2:                # DP 数组版（就是你的 cur 开了数组）
    #     return n
    # dp = [0] * (n + 1)
    # dp[1], dp[2] = 1, 2
    # for i in range(3, n + 1):
    #     dp[i] = dp[i - 1] + dp[i - 2]
    # return dp[n]
# 你的滚动写法就是把 dp 这个数组压成两个变量。

    # if n <= 2:                 # 纯递归（最直白，但慢）
    #     return n
    # return climb_stairs(n - 1) + climb_stairs(n - 2)
# n=10 能跑；n=40 就爆炸——因为 f(5) 会被重复算很多次，O(2ⁿ)。

    if n <= 2:            # 滚动写法
        return n          # n=1 返回 1，n=2 返回 2
    a, b = 1, 2           # f(1), f(2)
    for _ in range(3, n + 1):
# _ 只是变量名，不是特殊语法——它约定表示「这个循环变量我不用，只是借用循环次数」。
# for _ in range(3, n + 1): → 循环 n-2 次（n=10 时 range(3,11) 走 3..10，共 8 次，依次算出 f(3)…f(10)）
# 循环里根本没用到这个值 → 命名 _ 表示「闲置 / 不关心」
# 完全等价写法：
# python
# for i in range(3, n + 1):    # i 不用也没关系
#     a, b = b, a + b
# 同一个约定也在解包里常见：a, _ = f()（只要第一个返回值）。
# _ 是合法变量名；在 Python 里它没有魔法，只是给人看的意图：「这里不需要这个值」。
        a, b = b, a + b   # 滚动：新的 b = 旧 a + 旧 b
    return b

print(climb_stairs(2))   # 2
print(climb_stairs(3))   # 3
print(climb_stairs(10))  # 89