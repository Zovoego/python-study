# 给定大小为 n 的数组 nums，返回其中的多数元素——出现次数大于 n/2 的元素。假设数组非空且一定存在多数元素。

# def majority_element(nums, lo=0, hi=None):                       #  分治（经典算法题，面试会考）
#     if hi is None:
#         hi = len(nums)
#     if hi - lo == 1:
#         return nums[lo]
#     mid = (lo + hi) // 2
#     left = majority_element(nums, lo, mid)
#     right = majority_element(nums, mid, hi)
#     if left == right:
#         return left
#     # 验证谁是多数
#     lc = sum(1 for i in range(lo, hi) if nums[i] == left)
#     rc = sum(1 for i in range(lo, hi) if nums[i] == right)
#     return left if lc > (hi - lo) // 2 else (right if rc > (hi - lo) // 2 else None)

# import random

# def majority_element(nums):                       # 随机抽样
#     n = len(nums)
#     while True:
#         x = random.choice(nums)          # 随机抓一个
#         if nums.count(x) > n // 2:       # 验一下
#             return x

# from collections import Counter                      # 标准库版

# def majority_element(nums):
#     return Counter(nums).most_common(1)[0][0]

def majority_element(nums):
    # n = len(nums)                           # 位运算（按 bit 统计，O(32n)）
    # res = 0
    # for bit in range(32):
    #     ones = sum(1 for x in nums if (x >> bit) & 1)
    #     if ones > n // 2:
    #         res |= 1 << bit
    # return res

    # nums.sort()                              # 排序 + 扫描
    # return nums[len(nums) // 2]

    # candidate = None                               # Boyer-Moore 投票法
    # count = 0
    # for x in nums:
    #     if count == 0:          # 没人站了，当前数当候选人
    #         candidate = x
    #     if x == candidate:      # 自己人 → 票数 +1
    #         count += 1
    #     else:                   # 不同 → 抵消 -1
    #         count -= 1
    # return candidate

    count = {}
    for num in nums:
        count[num] = count.get(num, 0) + 1
        # for k, v in count.items():                            # 超过一半来判定
        # if v > len(nums) // 2:
        #     return k
    return max(count, key=count.get)

print(majority_element([3, 2, 3]))               # → 3
print(majority_element([2, 2, 1, 1, 1, 2, 2]))   # → 2
print(majority_element([1]))                     # → 1

# 快选（Quickselect，期望 O(n)）               # 排序取中的优化
# 多数元素排序后必在 n//2 位置，所以「找第 n/2 小的数」就是它；用快排的 partition 每次丢掉一半，期望 O(n)。实现比投票法复杂，面试提一句就行