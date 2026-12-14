# 给一个整数数组 nums，如果任一值出现至少两次返回 True，全部不同返回 False
# nums = [1, 2, 3, 1]   # → True
# nums = [1, 2, 3, 4]   # → False
# nums = [1, 1, 1, 3, 3, 4, 3, 2, 4, 2]  # → True

def duplicate_number(nums):
    seen = set()                                           # 集合法(标准写法)
    for x in nums:
        if x in seen:
            return True
        seen.add(x)
    return False

    # line = sorted(nums)                                  # 排序法
    # for i in range(len(nums) - 1):
    #     if line[i] == line[i + 1]:
    #         return True
    # return False

print(duplicate_number([1, 2, 3, 1]))
print(duplicate_number([1, 2, 3, 4]))
print(duplicate_number([1, 1, 1, 3, 3, 4, 3, 2, 4, 2]))
print(duplicate_number([1, 2, 2, 3]))