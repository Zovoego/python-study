# 最长公共前缀
# 给一个字符串数组 strs，找出它们共同的前缀；没有公共前缀就返回空字符串 ""。
# 代码块
# ["flower", "flow", "flight"]  → "fl"
# ["dog", "racecar", "car"]     → ""
# ["a"]                         → "a"
# ["", "b"]                     → ""
# ["ab", "a"]                   → "a"

def longest_common_prefix(strs):
    # if not strs:                                             # 二分前缀长度
    #     return ""
    # lo, hi = 0, min(len(s) for s in strs)
    # while lo < hi:
    #     mid = (lo + hi + 1) // 2
    #     prefix = strs[0][:mid]
    #     if all(s.startswith(prefix) for s in strs):
    #         lo = mid
    #     else:
    #         hi = mid - 1
    # return strs[0][:lo]

    # if not strs:                                             # 分治（把问题拆成两半）
    #     return ""
    # def lcp(a, b):
    #     i = 0
    #     while i < min(len(a), len(b)) and a[i] == b[i]:
    #         i += 1
    #     return a[:i]
    # def dc(lo, hi):
    #     if lo == hi:
    #         return strs[lo]
    #     mid = (lo + hi) // 2
    #     return lcp(dc(lo, mid), dc(mid + 1, hi))
    # return dc(0, len(strs) - 1)                                     # 思路：把数组从中间分成两半，分别求公共前缀，再把两边结果合并（取公共前缀）。时间同样是 O(n·m)。

    # if not strs:                         # zip(*strs) 按列（最简洁）
    #     return ""
    # for i, chars in enumerate(zip(*strs)):
    #     if len(set(chars)) > 1:       # 这一列字符不统一 → 到这里为止
    #         return strs[0][:i]
    # return min(strs, key=len)          # 所有列都一样 → 公共前缀就是最短串 , zip(*strs) 会把每个字符串同一位置的字符打包成一组，在最短串的长度处自动停止。

    # if not strs:                                               # 排序后只比首尾
    #     return ""
    # strs = sorted(strs)
    # first, last = strs[0], strs[-1]
    # i = 0
    # while i < len(first) and i < len(last) and first[i] == last[i]:
    #     i += 1
    # return first[:i]                                          # 原理：排序后公共前缀只取决于最小串和最大串——因为只比较这两个就能确定公共前缀，所以不需要逐个比较所有字符串。（"a"、"ab"、"ac" 排序后首="a" 尾="ac"，比到 a ✔）

    # if not strs:                                              # 横向扫描（最常用）
    #     return ""
    # prefix = strs[0]
    # for s in strs[1:]:
    #     while not s.startswith(prefix):
    #         prefix = prefix[:-1]      # 不匹配就砍掉最后一个字符
    #     if not prefix:                # 砍到空 → 没有公共前缀
    #         return ""
    # return prefix                                             # 思路：把 strs[0] 当作「候选前缀」，逐个和后面的字符串比较，不匹配就把候选前缀缩短。strs = ["flower","flow","flight"] 的过程：将候选前缀 flower 与 flow 比较，缩短为 flow；再将 flow 与 flight 比较，缩短为 flo，仍然不匹配；缩短为 fl，匹配 ✔。

    if strs == []:
        return ""
    # min_len = min(len(s) for s in strs)                       # 比较每一个字符串的数量，来确定遍历次数
    line = []
    for s in strs:
        line.append(len(s))
    min_len = min(line)
    for i in range(min_len):
        j = 1
        while j < len(strs):
            if strs[0][i] != strs[j][i]:
                return strs[0][:i]
            j += 1
    return strs[0][:min_len]

print(longest_common_prefix(["flower", "flow", "flight"]))
print(longest_common_prefix(["dog", "racecar", "car"]))
print(longest_common_prefix(["a"]))
print(longest_common_prefix(["", "b"]))
print(longest_common_prefix(["ab", "a"]))