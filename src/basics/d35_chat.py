import os
from openai import OpenAI

client = OpenAI(
    api_key=os.environ["DEEPSEEK_API_KEY"],
    base_url="https://api.deepseek.com",
)

history = []          # ← 历史列表，循环外初始化一次

while True:
    question = input("你：")
    if question in ("exit", "quit", "q", "退出"):
        break
    history.append({"role": "user", "content": question})
    resp = client.chat.completions.create(
        model="deepseek-chat",
        messages=history,          # ← 完整历史
    )
    answer = resp.choices[0].message.content
    print("AI：", answer)
    history.append({"role": "assistant", "content": answer})