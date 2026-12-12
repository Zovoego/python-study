# 给定 nums = [n] + 其余 n 个不重复数字，值域 0..n，找出 0..n 中缺失的那个。 
# 例：[3,0,1] → 2；[0,1] → 2；[9,6,4,2,3,5,7,0,1] → 8
# 丢失的数字

def lack(nums):
    # nums.sort()                                    # 排序法
    # for i, x in enumerate(nums):
    #     if x != i:
    #         return i
    # return len(nums)

    # full = set(range(len(nums) + 1))             #  哈希集合法
    # return (full - set(nums)).pop()

    res = 0                          # 异或法
    for i in range(len(nums) + 1):   # 0..n 全部异或
        res = res ^ i
    for x in nums:                   # 数组元素也异或
        res = res ^ x
    return res                       # 成对消掉，剩缺的数

    # n = len(nums)               #这三个都是数学法 
    # total = n * (n + 1) // 2    
    # return total - sum(nums)

    # n = sum(num for num in nums)
    # m = sum(i for i in range(1, len(nums) + 1))
    # return m - n

    # n = 0
    # m = 0
    # for num in nums:
    #     n = n + num
    # for i in range(1, len(nums) + 1):
    #     m = m + i
    # return m - n


print(lack([3, 0, 1]))         # 预期 2
print(lack([0, 1]))            # 预期 2
print(lack([9, 6, 4, 2, 3, 5, 7, 0, 1]))             # 预期 8