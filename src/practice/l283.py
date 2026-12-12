def move_digit(nums):
    left = 0                                      # 交换法
    for right in range(len(nums)):
        if nums[right] != 0:
            nums[left], nums[right] = nums[right], nums[left]
            left = left + 1
    return nums

    # j = 0                                         #覆盖法
    # for i in range(len(nums)):
    #     if nums[i] != 0:
    #         nums[j] = nums[i]
    #         j = j + 1
    # for k in range(j, len(nums)):
    #         nums[k] = 0
    # return nums

    # nums.sort(key=lambda x: x == 0)                 #排序法
    # return nums

    # non_zero = [x for x in nums if x != 0]
    # non_zero = []
    # for x in nums:
    #     if x != 0:
    #         non_zero.append(x)
    # zeros = [0] * (len(nums) - len(non_zero))
    # return non_zero + zeros

print(move_digit([0, 1, 0, 3, 12]))   # [1, 3, 12, 0, 0]
print(move_digit([0, 0, 0]))         # [0, 0, 0]
print(move_digit([1, 2, 3]))         # [1, 2, 3]
print(move_digit([]))                # []