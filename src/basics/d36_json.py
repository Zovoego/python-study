import os
import json
from openai import OpenAI

client = OpenAI(
    api_key=os.environ["DEEPSEEK_API_KEY"],
    base_url="https://api.deepseek.com",
)

resp = client.chat.completions.create(
    model="deepseek-chat",
        messages = [
            {"role": "system", "content": "你是一个招聘查询助手。"
             "字段：city（字符串，没提到就空字符串）、min_salary（整数，没提到就 0）、keyword（字符串，没提到就空字符串）"},
             {"role": "user", "content": "帮我找北京月薪 8000 以上的 Python 岗位"},
    ]
)
print(resp.choices[0].message.content)

data = json.loads(resp.choices[0].message.content)   # 字符串 → dict
print(data)                        # {'city': '北京', ...}
# print([repr(k) for k in data])
# print([hex(ord(c)) for c in list(data.keys())[0]])   # 正常 city 应是 ['0x63','0x69','0x74','0x79']
# print([hex(ord(c)) for c in "city"])                 # 你手打的那串
print(data["city"], data["min_salary"], data["keyword"])
print(type(data["min_salary"]))    # 应该是 int
