# 191. 位 1 的个数

def hammingWeight(n):
    count = 0
    while n:
        count = count + (n % 2)
        n = n // 2
    return count


print(hammingWeight(11))    # 11 的二进制是 1011 → 3
print(hammingWeight(128))   # 10000000 → 1
print(hammingWeight(0))     # 0