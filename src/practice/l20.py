# 给定只含 ()、[]、{} 的字符串 s，判断是否有效：左括号必须用相同类型的右括号闭合，而且必须按正确顺序闭合。 例："()"→true，"()[]{}"→true，"(]"→false，"([)]"→false，"{[]}"→true。

def valid_parentheses(s):
    # while "()" in s or "[]" in s or "{}" in s:                         # 反复替换掉“成对括号”（暴力消除，最短）
    #     s = s.replace("()", "").replace("[]", "").replace("{}", "")
    # return s == ""

    # pairs = {"(": ")", "[": "]", "{": "}"}               # 左括号入栈时，把“期望的右括号”压进去（另一种常见面试写法)
    # stack = []
    # for ch in s:
    #     if ch in pairs:
    #         stack.append(pairs[ch])          # 压入应该匹配的右括号
    #     else:
    #         if not stack or stack[-1] != ch: # 看栈顶是不是它
    #             return False
    #         stack.pop()
    # return not stack

    # stack = []                                 # 栈 + “配对串”判断（不用字典，直接把 stack[-1] 和当前字符拼起来查）
    # for ch in s:
    #     if ch in "([{":
    #         stack.append(ch)
    #     else:
    #         if not stack or stack[-1] + ch not in ("()", "[]", "{}"):
    #             return False
    #         stack.pop()
    # return not stack

    pairs = {")": "(", "]": "[", "}": "{"}             # 栈加字典
    stack = []
    for ch in s:
        if ch in "([{":              # 左括号 → 入栈
            stack.append(ch)
        else:                        # 右括号（题目只有 6 种字符）
            if not stack:            # ① 栈空：多了一个右括号
                return False
            if stack[-1] != pairs[ch]:   # ② 栈顶不配
                return False
            stack.pop()              # ③ 配对成功 → 弹出
    return not stack                 # 遍历完栈空才是 True（防 "(" 这种剩余）

    # pairs = {")": "(", "]": "[", "}": "{"}
    # stack = []
    # for ch in s:
    #     if ch == "(" or "[" or "{":
    #         stack.append(ch)
    #     if ch == ")" or "]" or "}":


print(valid_parentheses("()"))
print(valid_parentheses("()[]{}"))
print(valid_parentheses("(]"))
print(valid_parentheses("([)]"))
print(valid_parentheses("{[]}"))
print(valid_parentheses("("))    # 期望 False（遍历完栈里还剩左括号）
print(valid_parentheses(""))     # 期望 True（空串）