# 219. 存在重复元素 II
# 给数组 nums 和整数 k
# 判断是否存在 i != j，使 nums[i] == nums[j] 且 |i - j| <= k

# def contains_nearby_duplicate(nums, k):
#     last_seen = {}
#     for i, num in enumerate(nums):
#         if num in last_seen and i - last_seen[num] <= k:
#             return True
#         last_seen[num] = i
#     return False

# def contains_nearby_duplicate_window(nums, k):
#     window = set()
#     for i, num in enumerate(nums):
#         if num in window:
#             return True
#         window.add(num)
#         if len(window) > k:
#             window.remove(nums[i - k])
#     return False

def brute(nums, k):
    for i in range(len(nums)):
        for j in range(i + 1, min(i + k + 1, len(nums))):
            if nums[i] == nums[j]:
                return True
    return False

print(brute([1, 2, 3, 1], 3))      # True
print(brute([1, 0, 1, 1], 1))      # True
print(brute([1, 2, 3, 1, 2, 3], 2)) # False