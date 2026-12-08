# d25_requests.py —— 请求一个接口
import requests

r = requests.get("https://api.github.com")

print("=== 1. 状态码 ===")
print(r.status_code)

print()
print("=== 2. 内容类型 ===")
print(r.headers["content-type"])

print()
print("=== 3. 原始文本前 200 字 ===")
print(r.text[:200])

print()
print("=== 4. 转成 Python 字典 ===")
data = r.json()
print(type(data))
print(data["current_user_url"])