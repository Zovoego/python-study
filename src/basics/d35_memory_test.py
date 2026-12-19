import os
from openai import OpenAI

client = OpenAI(
    api_key=os.environ["DEEPSEEK_API_KEY"],
    base_url="https://api.deepseek.com",
)

# 请求 1：告诉它一个信息
resp1 = client.chat.completions.create(
    model="deepseek-chat",
    messages=[{"role": "user", "content": "我叫小明，我在学 Python"}],
)
answer1 = resp1.choices[0].message.content
print("回复1：", answer1)

# 请求 2：不带任何历史，直接问
resp2 = client.chat.completions.create(
    model="deepseek-chat",
    messages=[{"role": "user", "content": "我叫什么名字？"}],
)
print("回复2：", resp2.choices[0].message.content)

# 请求 3：带上「第 1 轮 + 它的回答 + 这次的问题」一起发
resp3 = client.chat.completions.create(
    model="deepseek-chat",
    messages=[
        {"role": "user", "content": "我叫小明，我在学 Python"},
        {"role": "assistant", "content": answer1},
        {"role": "user", "content": "我叫什么名字？"},
    ],
)
print("回复3：", resp3.choices[0].message.content)