# 191. 位 1 的个数

def hammingWeight(n):
    return bin(n).count("1")               # Python 一行写法

    # count = 0                    # 经典技巧：n & (n - 1)标准答案
    # while n:
    #     n &= n - 1         # 消掉最低位的 1
    #     count += 1
    # return count

    # count = 0                 # 位运算版
    # while n:
    #     count += n & 1     # 只看最低位是不是 1
    #     n >>= 1            # 右移一位
    # return count

    # count = 0                          # 十进制写法
    # while n:
    #     count = count + (n % 2)
    #     n = n // 2
    # return count


print(hammingWeight(11))    # 11 的二进制是 1011 → 3
print(hammingWeight(128))   # 10000000 → 1
print(hammingWeight(0))     # 0