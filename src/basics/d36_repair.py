import os
import json
from openai import OpenAI

client = OpenAI(
    api_key=os.environ["DEEPSEEK_API_KEY"],
    base_url="https://api.deepseek.com",
)

SYSTEM = ("你是一个招聘查询助手。")

messages = [
    {"role": "system", "content": SYSTEM},
    {"role": "user", "content": "帮我找北京月薪 8000 以上的 Python 岗位"},
]

# for attempt in range(3):
#     resp = client.chat.completions.create(model="deepseek-chat", messages=messages)
#     raw = resp.choices[0].message.content
#     print(f"--- 第 {attempt + 1} 次输出 ---")
#     print(raw)

#     try:
#         data = json.loads(raw)
#         print("解析成功:", data)
#         break
#     except json.JSONDecodeError as e:
#         print("解析失败:", e)
#         messages.append({"role": "assistant", "content": raw})
#         messages.append({
#             "role": "user",
#             "content": f"你上次的输出无法被 json.loads 解析，错误：{e}。"
#                        f"请只输出一个 JSON 对象本体，不要任何解释、不要 markdown 代码块。",
#         })

# REQUIRED = {"city": str, "min_salary": int, "keyword": str}

# def validate(data):
#     problems = []
#     for k, t in REQUIRED.items():
#         if k not in data:
#             problems.append(f"缺少字段 {k}")
#         elif not isinstance(data[k], t):
#             problems.append(f"字段 {k} 类型错误：{type(data[k]).__name__}，应为 {t.__name__}")
#     extra = set(data) - set(REQUIRED)
#     if extra:
#         problems.append(f"多出字段：{extra}")
#     return problems

# messages.append({
#     "role": "user",
#     "content": f"你上次的输出无法被 json.loads 解析，错误：{e}。"
#                f"请只输出一个 JSON 对象本体，包含且仅包含字段："
#                f"city（字符串）、min_salary（整数）、keyword（字符串），"
#                f"不要任何解释、不要 markdown 代码块。",
# })

REQUIRED = {"city": str, "min_salary": int, "keyword": str}

def validate(data):
    problems = []
    for k, t in REQUIRED.items():
        if k not in data:
            problems.append(f"缺少字段 {k}")
        elif not isinstance(data[k], t):
            problems.append(f"字段 {k} 类型错误：{type(data[k]).__name__}，应为 {t.__name__}")
    extra = set(data) - set(REQUIRED)
    if extra:
        problems.append(f"多出字段：{sorted(extra)}")
    return problems

for attempt in range(3):
    resp = client.chat.completions.create(model="deepseek-chat", messages=messages)
    raw = resp.choices[0].message.content
    print(f"--- 第 {attempt + 1} 次输出 ---")
    print(raw)

    error = None
    try:
        data = json.loads(raw)
        problems = validate(data)
        if not problems:
            print("解析成功:", data)
            break
        error = "字段校验失败：" + "；".join(problems)
    except json.JSONDecodeError as e:
        error = f"json 解析失败：{e}"

    print("失败原因:", error)
    messages.append({"role": "assistant", "content": raw})
    messages.append({
        "role": "user",
        "content": f"你上次的输出有问题：{error}。请只输出一个 JSON 对象本体，"
                   f"包含且仅包含字段：city（字符串）、min_salary（整数）、keyword（字符串），"
                   f"不要任何解释、不要 markdown 代码块。",
    })