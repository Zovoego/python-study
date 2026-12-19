# 罗马数字转整数
# 符号	 I	 V	  X	   L	C	 D	  M
# 值     1   5   10   50   100	500	 1000
# 规则：
# 一般从左到右相加：VI = 5+1 = 6，XII = 10+1+1 = 12
# 例外：小的在大的前面是减：IV = 5−1 = 4，IX = 10−1 = 9，XL = 40，XC = 90，CD = 400，CM = 900
# 输入 s 是 1–3999 的罗马数字字符串，返回整数
# III      → 3
# IV       → 4
# IX       → 9
# LVIII    → 58
# MCMXCIV  → 1994

val = {"I": 1, "V": 5, "X": 10, "L": 50, "C": 100, "D": 500, "M": 1000}

def roman_to_int(s):
    # total, prev = 0, 0
    # for ch in s:
    #     cur = val[ch]
    #     total += cur
    #     if prev < cur:             # 判断，小的在大的前面是减
    #         total -= 2 * prev      # 前面加过一次 prev，现在要把它变 -prev，所以减 2 次
    #     prev = cur
    # return total

    total = 0                                   # 优化版
    for i in range(len(s)):
        cur = val[s[i]]
        if i + 1 < len(s) and cur < val[s[i + 1]]:
            total -= cur
        else:
            total += cur
    return total

    # total = val[s[0]]                           # 我写的，有问题，最后一个，不对
    # for i in range(1, len(s)):
    #     if total >= val[s[i]]:
    #         total = total + val[s[i]]
    #     else:
    #         total = val[s[i]] - total
    # return total

print(roman_to_int("III"))
print(roman_to_int("IV"))
print(roman_to_int("IX"))
print(roman_to_int("LVIII"))
print(roman_to_int("MCMXCIV"))