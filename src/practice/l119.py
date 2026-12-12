def generate(rowIndex):
    row = [1]                                            # 组合数公式（数学解法）
    for k in range(1, rowIndex + 1):
        row.append(row[-1] * (rowIndex - k + 1) // k)
    return row

    # row = [1] * (rowIndex + 1)                           #迭代版
    # for i in range(1, rowIndex + 1):
    #     for j in range(i - 1, 0, -1):   # ← 注意方向
    #         row[j] = row[j] + row[j - 1]
    # return row

    # if rowIndex == 0:                                  #递归版
    #     return [1]
    # elif rowIndex == 1:
    #     return [1, 1]
    # else:
    #     prev_row = generate(rowIndex - 1)
    #     current_row = [1] * (rowIndex + 1)
    #     for j in range(1, rowIndex):
    #         current_row[j] = prev_row[j - 1] + prev_row[j]
    #     return current_row

print(generate(0))    # 期望 [1]
print(generate(1))    # 期望 [1, 1]
print(generate(2))    # 期望 [1, 2, 1]
print(generate(3))    # 期望 [1, 3, 3, 1]
print(generate(4))    # 期望 [1, 4, 6, 4, 1]