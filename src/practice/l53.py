# 给一个整数数组 nums，找一个连续的子数组（在数组里切出一段，必须连续、不能跳着挑），让这段数字加起来最大，返回这个最大值。

def max_sub_array(nums):
    cur = best = nums[0]                 # 我的写法拓展
    start = end = 0
    for i in range(1, len(nums)):
        if cur + nums[i] < nums[i]:      # 前面累计拖后腿 → 重开
            cur = nums[i]
            start = i
        else:
            cur += nums[i]
        if cur > best:
            best = cur
            end = i
    return best, nums[start:end + 1], (start, end)

    # dp = [nums[0]]           # DP 数组 O(n) 空间（你的 cur 开了数组）
    # for x in nums[1:]:
    #     dp.append(max(x, dp[-1] + x))
    # return max(dp)
# 和你现在的写法一模一样，只是不把每步存下来 → 省空间就是你的 O(1)。

    # def solve(lo, hi):            # 分治 O(n log n)
    #     if lo == hi:
    #         return nums[lo]
    #     mid = (lo + hi) // 2
    #     best = max(solve(lo, mid), solve(mid + 1, hi))
    #     # 跨中点的段：mid 往左最大 + mid+1 往右最大
    #     left = cur = nums[mid]
    #     for i in range(mid - 1, lo - 1, -1):
    #         cur += nums[i]
    #         left = max(left, cur)
    #     right = cur = nums[mid + 1]
    #     for i in range(mid + 2, hi + 1):
    #         cur += nums[i]
    #         right = max(right, cur)
    #     return max(best, left + right)
    # return solve(0, len(nums) - 1)
# 最大段只有三种位置：在左半 / 在右半 / 跨过中点。前两种递归，第三种向两边扩展。

    # best = nums[0]          # 前缀和 O(n)（换个角度：best = 最大前缀和 − 之前最小前缀和）
    # prefix = 0
    # min_prefix = 0          # 之前出现过的最小前缀和（空段=0）
    # for x in nums:
    #     prefix += x
    #     best = max(best, prefix - min_prefix)
    #     min_prefix = min(min_prefix, prefix)
    # return best
# [i..j] 的和 = prefix[j] − prefix[i-1]；要让这个差最大 → 让 prefix[i-1] 尽量小。一行扫描记录「最小前缀」。

    # best = nums[0]                         # 暴力 O(n²)（最直白）
    # for i in range(len(nums)):
    #     s = 0
    #     for j in range(i, len(nums)):
    #         s += nums[j]
    #         best = max(best, s)
    # return best
# 起点 i 固定，终点 j 往后扫，累加 s。好懂，但 n 大就慢。

    # cur = nums[0]      # 以当前位置结尾的最大和， 简化版
    # best = nums[0]     # 全局最大
    # for x in nums[1:]:
    #     cur = max(x, cur + x)      # ① 接上前面 / 从自己重新开始，取大的
    #     best = max(best, cur)      # ② 更新全局最大
    # return best

print(max_sub_array([-2,1,-3,4,-1,2,1,-5,4]))  # 6
print(max_sub_array([1]))                       # 1
print(max_sub_array([-3,-1,-2]))                # -1
