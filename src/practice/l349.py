# nums1 = [1,2,2,1], nums2 = [2,2] → [2]（结果去重）
# 两个数组的交集

def deduplication(nums1, nums2):
    # a, b = sorted(set(nums1)), sorted(set(nums2))                       # 双指针写法
    # i = j = 0
    # res = []
    # while i < len(a) and j < len(b):
    #     if a[i] == b[j]:
    #         res.append(a[i]); i += 1; j += 1
    #     elif a[i] < b[j]:
    #         i += 1
    #     else:
    #         j += 1
    # return res

    # s = set(nums1)                                 # 结果用 set 收集
    # result = set()
    # for x in nums2:
    #     if x in s:
    #         result.add(x)
    # return list(result)

    # return list(set(nums1) & set(nums2))              # 集合交集一行写

    l = set(nums1)                                       # 我的写法，将第一个去重之后在进行遍历，有相同的数字就在遍历完成后删除
    seen = []
    for x in nums2:
        if x in l:
            seen.append(x)
            l.remove(x)
    return seen

print(deduplication([1,2,2,1], [2,2]))    # [2]
print(deduplication([4,9,5], [9,4,9,8,4]))  # [9,4] 或 [4,9]，顺序不限