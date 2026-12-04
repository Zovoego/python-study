# d16_json_demo.py —— dumps / loads 的六个观察
#
# 跑一遍，逐条看输出。每一节都有一句"你要观察什么"。

import json

print("===== 1. 它到底是字符串还是字典 =====")
text = json.dumps({"a": 1})
print("打印出来:", text)
print("类型:    ", type(text))

back = json.loads(text)
print("转回来:  ", back)
print("类型:    ", type(back))
# 观察：两个 print 长得几乎一样，但一个带双引号、一个带单引号
# 双击引号的那个是 JSON 字符串，单引号的那个是 Python 字典


print()
print("===== 2. 字符串的证据：能切片，有长度 =====")
print("text[0]  =", text[0])
print("text[-1] =", text[-1])
print("len(text)=", len(text))
print("text[:4] =", text[:4])
# 观察：字典不能 text[0]，字符串可以


print()
print("===== 3. dumps 会不会把原字典改掉 =====")
job = {"标题": "Python 开发"}
text2 = json.dumps(job, ensure_ascii=False)
print("原字典:      ", job)
print("生成的字符串:", text2)
print("原字典还是原样吗:", job == {"标题": "Python 开发"})
# 观察：dumps 是"造一个新字符串"，不碰原对象
# 和 sorted() 一样（返回新的，不动原来那个）


print()
print("===== 4. 真实用途：把收到的字符串变成能用的数据 =====")
response = '{"status": "ok", "count": 3}'
print("拿到的原文:", response)
print("它的类型:  ", type(response))

data = json.loads(response)
print("转成字典:  ", data)
print("算一下:    data['count'] * 2 =", data["count"] * 2)
# 观察：字符串没法 data["count"]，转成字典才行
# 这就是 D17 调 API 时每天要做的事


print()
print("===== 5. 另一个用途：把对象变成字符串才能发出去 =====")
payload = {"city": "北京", "count": 2}
text3 = json.dumps(payload, ensure_ascii=False)
print("要发出去的内容:", text3)
print("类型:          ", type(text3))
# 观察：HTTP 只能传文字，传不了 Python 字典
# 所以发之前要 dumps，收之后要 loads


print()
print("===== 6. 调试技巧：把嵌套字典打印成树 =====")
nested = {
    "北京": {"数量": 4, "平均": 22.0},
    "上海": {"数量": 3, "平均": 18.0},
}
print("普通 print（挤成一行）:")
print(nested)

print()
print("用 dumps 缩进（能看清层级）:")
print(json.dumps(nested, ensure_ascii=False, indent=2))
# 观察：数据完全一样，只是后者更容易看
# 以后 print 嵌套结构，都可以用这一招


print()
print("===== 7. 故意犯错 =====")
response = '{"status": "ok", "count": 3}'
print(response["count"])