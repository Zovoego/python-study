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
    result = []
    for i in range(numRows):
        if i == 0:
            result.append([1])
        else:
            row = [1] * (i + 1)
            for j in range(1, i):
                row[j] = result[i - 1][j - 1] + result[i - 1][j]
            result.append(row)
    return result


print(generate(1))    # 期望 [[1]]
print(generate(3))    # 期望 [[1], [1,1], [1,2,1]]
print(generate(5))    # 期望上面那 5 行