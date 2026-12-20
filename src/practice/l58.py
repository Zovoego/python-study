# 给字符串 s（由若干单词和空格组成），返回最后一个单词的长度。单词指不含空格的最大子串。 例："Hello World"→5；" fly me to the moon "→4；"luffy is still joyboy"→6。

def length_of_last_word(s):
    # i = len(s) - 1                          # （从后往前扫描，O(1) 空间）, （先跳末尾空格 → 记一个 last 起点 → 再往回走数到空格 → 长度 = last - i。）
    # while i >= 0 and s[i] == " ":
    #     i -= 1
    # last = i
    # while i >= 0 and s[i] != " ":
    #     i -= 1
    # return last - i

    words = s.split()                             # 空串 "" 或全空格 → s.split() 返回 [] → s[-1] 会 IndexError。本题保证至少有一个单词，所以不会触发；想写得健壮就加 if not words: return 0。复杂度：split 版 O(n) 时间 / O(n) 空间（列表占空间）.
    if not words:                                 # # 空串 / 全是空格 → split() 返回 []
        return 0
    return len(words[-1])
    # return len(words[-1]) if words else 0

print(length_of_last_word("Hello World"))
print(length_of_last_word(" fly me to the moon "))
print(length_of_last_word("luffy is still joyboy"))
print(length_of_last_word(""))
print(length_of_last_word(" "))