def majority_element(nums):
    candidate = None                               # Boyer-Moore 投票法
    count = 0
    for x in nums:
        if count == 0:          # 没人站了，当前数当候选人
            candidate = x
        if x == candidate:      # 自己人 → 票数 +1
            count += 1
        else:                   # 不同 → 抵消 -1
            count -= 1
    return candidate

    # count = {}
    # for num in nums:
    #     count[num] = count.get(num, 0) + 1
    #     # for k, v in count.items():                            # 超过一半来判定
    #     # if v > len(nums) // 2:
    #     #     return k
    # return max(count, key=count.get)

print(majority_element([3, 2, 3]))               # → 3
print(majority_element([2, 2, 1, 1, 1, 2, 2]))   # → 2
print(majority_element([1]))                     # → 1