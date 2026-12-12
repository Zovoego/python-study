# 只出现一次的数字
#给你一个非空整数数组，除了某个元素只出现一次以外，其余每个元素均出现两次。找出那个只出现了一次的元素。
#例：[2,2,1] → 1；[4,1,2,1,2] → 4；[1] → 1 要求：O(n) 时间、O(1) 空间（不许开新列表/字典）

def appears_only_once(nums):
    # s = sum(set(nums))                                  # 数学法
    # return 2 * s - sum(nums)

    # nums.sort()                                            # 排序后两两比较
    # for i in range(0, len(nums) - 1, 2):
    #     if nums[i] != nums[i + 1]:
    #         return nums[i]
    # return nums[-1]          # 最后一个落单

    # s = set()                               #哈希表
    # for x in nums:
    #     if x in s:
    #         s.remove(x)     # 第二次出现，成对删掉
    #     else:
    #         s.add(x)
    # return s.pop()          # 剩下那个就是答案

    res = 0                        # 异或解法(最优解)
    for x in nums:
        res = res ^x
    return res

print(appears_only_once([2, 2, 1]))
print(appears_only_once([4, 1, 2, 1, 2]))
print(appears_only_once([1]))