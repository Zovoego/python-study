# 两个非递减整数数组 nums1 和 nums2，m、n 分别是两者元素个数。
# 把 nums2 合并进 nums1，使合并后仍非递减。 最终结果要存放在 nums1 里（函数不返回新数组）——nums1 长度是 m+n，前 m 个是有效元素，后 n 个是占位 0
# nums1 = [1, 2, 3, 0, 0, 0], m = 3,  nums2 = [2, 5, 6], n = 3   # → [1, 2, 2, 3, 5, 6]
# nums1 = [1],                m = 1,  nums2 = [],        n = 0   # → [1]
# nums1 = [0],                m = 0,  nums2 = [1],       n = 1   # → [1]

def merge(nums1, m, nums2, n):
    # merged = []                             # 从前往后 + 新建数组（"谁小拿谁"）
    # i = j = 0
    # while i < m and j < n:
    #     if nums1[i] <= nums2[j]:      # 谁小先拿谁
    #         merged.append(nums1[i]); i += 1
    #     else:
    #         merged.append(nums2[j]); j += 1
    # merged += nums1[i:m] + nums2[j:]  # 一边先走完，另一边剩下的直接拼
    # nums1[:] = merged

    i = m - 1          # nums1 有效区末尾                  # 最优解
    j = n - 1          # nums2 末尾
    k = m + n - 1      # 要填的位置（从最后开始）
    while j >= 0:                                   # 只要 nums2 还有没放的
        if i >= 0 and nums1[i] > nums2[j]:                     # nums1[k] = max(nums1[i], nums2[j])          # 1. 比较 nums1[i] 与 nums2[j]，谁大谁放 nums1[k]
            nums1[k] = nums1[i]                     #（注意：i 可能先走到 -1，那时只能拿 nums2[j]）
            i = i -1                                # 2. 谁被拿走，谁减 1
        else:
            nums1[k] = nums2[j]
            j = j - 1
        k = k - 1
    return nums1

print(merge([1, 2, 3, 0, 0, 0], 3, [2, 5, 6], 3))
print(merge([1], 1, [], 0))
print(merge([0], 0, [1], 1))
print(merge([1,2,3,0,0,0], 3, [2,5,6], 3))   # [1,2,2,3,5,6]
print(merge([4,5,6,0,0,0], 3, [1,2,3], 3))   # [1,2,3,4,5,6]  ← 必须跑
print(merge([1], 1, [], 0))                  # [1]
print(merge([0], 0, [1], 1))                 # [1]