# 给定字符串 s，验证它是不是回文：只考虑字母和数字字符，忽略大小写。
# "A man, a plan, a canal: Panama" → true（去掉标点空格后 amanaplanacanalpanama，正反一样）
# "race a car" → false（raceacar 反过来 racaecar）
# " " → true（空串算回文）

def Valid_palindrome(s):
    # cleaned = "".join(filter(str.isalnum, s)).lower()               #  filter 一行版
    # return cleaned == cleaned[::-1]

    cleaned = "".join(c.lower() for c in s if c.isalnum())            # 预处理 + 反转比较
    return cleaned == cleaned[::-1]

    # left = 0                      # 最优解
    # right = len(s) - 1            # ← 从最后一个字符的位置开始
    # while left < right:
    #     if not s[left].isalnum():
    #         left = left + 1
    #         continue
    #     if not s[right].isalnum():
    #         right = right - 1
    #         continue
    #     if s[left].lower() != s[right].lower():
    #         return False
    #     left = left + 1
    #     right = right - 1
    # return True

print(Valid_palindrome("A man, a plan, a canal: Panama"))
print(Valid_palindrome("race a car"))
print(Valid_palindrome(" "))