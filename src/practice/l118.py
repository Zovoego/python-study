# 118. 杨辉三角
# 输入 5，输出：
# [
#   [1],
#   [1, 1],
#   [1, 2, 1],
#   [1, 3, 3, 1],
#   [1, 4, 6, 4, 1]
# ]

def generate(numRows):
    # res, row = [], [1]                         # 每行用“上一行 + 两个虚拟 0”错位相加
    # for _ in range(numRows):
    #     res.append(row)
    #     row = [a + b for a, b in zip([0] + row, row + [0])]
    # return res

    # res = [[1]]                         # 相邻和 + 补 1
    # for i in range(1, numRows):
    #     prev = res[-1]
    #     row = [1] + [prev[j] + prev[j + 1] for j in range(len(prev) - 1)] + [1]
    #     res.append(row)
    # return res

    res = [[1]]                                           # 递推式写法
    for i in range(1, numRows):
        prev = res[-1]
        row = [1] * (i + 1)
        for j in range(1, i):
            row[j] = prev[j - 1] + prev[j]
        res.append(row)
    return res

print(generate(1))    # 期望 [[1]]
print(generate(3))    # 期望 [[1], [1,1], [1,2,1]]
print(generate(5))    # 期望上面那 5 行