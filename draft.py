# def majority(nums):
#     count = {}
#     n = len(nums)
#     for num in nums:
#         count[num] = count.get(num, 0) + 1
#         if count[num] > n // 2:
#             return num
#     return None


# def majority(nums):
#     sorted_nums = sorted(nums)
#     return sorted_nums[len(nums) // 2]


# print(majority([3, 2, 3]))                # 期望 3
# print(majority([2, 2, 1, 1, 1, 2, 2]))    # 期望 2

# a = "  新闻\n\n  头条  "
# print(repr(a.strip()))                 # '新闻\n\n  头条'
# print(repr(" ".join(a.split())))       # '新闻 头条'

# for i in range(2, -1, -1):
#     print(i)

# from collections import deque
# q = deque([1, 2, 3])
# print(q.popleft())   # 1
# print(q)             # deque([2, 3])

# for i in range(2):
#     print(i)

i = 0
while i < 10:
    i = i + 1
print(i)