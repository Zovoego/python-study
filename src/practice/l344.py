# 输入字符数组 s，原地反转它，不要返回新数组。 例：["h","e","l","l","o"]→["o","l","l","e","h"]；["H","a","n","n","a","h"]→["h","a","n","n","a","H"]。

def reverse_string(s):
    # s[:] = s[::-1]                                 # 切片赋值（原地修改）
    # return s

    # s.reverse()                                   # s.reverse()（列表自带原地反转）
    # return s

    # for i in range(len(s) // 2):                  # 只用一个循环，遍历到一半（比双指针少两个变量，等价）
    #     s[i], s[-i - 1] = s[-i - 1], s[i]
    #     return s
    
    left = 0                      # 双指针
    right = len(s) - 1
    while left < right:
        s[left], s[right] = s[right], s[left]
        left += 1
        right -= 1
    return s

print(reverse_string(["h", "e", "l", "l", "o"]))     # ["o", "l", "l", "e", "h"]
print(reverse_string(["H", "a", "n", "n", "a", "h"])) # ["h", "a", "n", "n", "a", "H"]
print(reverse_string(["a"]))                          # ["a"]
print(reverse_string([]))                             # []