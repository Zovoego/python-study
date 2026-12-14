# 判断 t 是否为 s 的字母异位词：两个字符串中每个字母出现的次数相同，顺序可以不同
# s = "anagram", t = "nagaram"   # → True
# s = "rat",     t = "car"       # → False

# from collections import Counter                 # Counter版

# def is_anagram(s, t):
#     return Counter(s) == Counter(t)

def is_anagram(s, t):
    if len(s) != len(t):                             # 26 个槽位的计数数组
        return False
    count = [0] * 26                 # 26 个桶：a→0, b→1, ..., z→25
    for ch in s:
        count[ord(ch) - ord("a")] += 1
    for ch in t:
        count[ord(ch) - ord("a")] -= 1
    return all(c == 0 for c in count)

    # if len(s) != len(t):
    #     return False
    # rows = {}
    # for row1 in s:
    #     rows[row1] = rows.get(row1, 0) + 1
    # for row2 in t:
    #     rows[row2] = rows.get(row2, 0) - 1
    # # for  v in rows.values():
    # #     if v != 0:
    # #         return False
    # # return True
    # return all(v == 0 for v in rows.values())

    # if len(s) != len(t):      # （第一版的优化）长度就差 → 直接 False，省一轮排序
    #     return False
    # return sorted(s) == sorted(t)   # 不用 if/else，直接返回比较结果

    # n = sorted(s)                   # 第一版
    # m = sorted(t)
    # if n == m:
    #     return True
    # return False

print(is_anagram("anagram", "nagaram"))  # True
print(is_anagram("rat", "car"))          # False
print(is_anagram("a", "ab"))             # False（长度不同）