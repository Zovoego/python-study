import requests
import csv
from bs4 import BeautifulSoup

# r = requests.get("https://www.baidu.com", timeout=10)

# print("状态码:", r.status_code)
# print("编码:", r.encoding)
# print("内容长度:", len(r.text))
# print("前 300 字:")
# print(r.text[:300])

r = requests.get("https://www.baidu.com", timeout=10)
r.encoding = r.apparent_encoding   # 让 requests 自己猜编码
# 或直接 r.encoding = "utf-8"
soup = BeautifulSoup(r.text, "html.parser")

print("标题:", soup.title.text if soup.title else "无")
links = soup.find_all("a")
print("链接数量:", len(links))
for a in links[:10]:
    print(a.get("href"), "|", a.text[:20])

headers = {
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36"
}

r2 = requests.get("https://www.baidu.com", timeout=10, headers=headers)
r2.encoding = r2.apparent_encoding
soup2 = BeautifulSoup(r2.text, "html.parser")

print("带 UA 的长度:", len(r2.text))
print("带 UA 的链接数:", len(soup2.find_all("a")))

texts = []
for a in soup2.find_all("a"):
    t = a.text.strip()          # strip() 去掉首尾空白
    if t:                        # 空的不要
        texts.append(t)

print("有文字的链接数:", len(texts))
print(texts[:15])

rows = []
for a in soup2.find_all("a"):
    t = a.text.strip()
    href = a.get("href")
    if t and href:
        rows.append([t, href])

with open("data/baidu_links.csv", "w", newline="", encoding="utf-8-sig") as f:
    w = csv.writer(f)
    w.writerow(["文字", "链接"])
    w.writerows(rows)

print("已保存:", len(rows), "行")

r3 = requests.get("https://www.baidu.com/robots.txt", timeout=10)
print(r3.text[:500])

# from bs4 import BeautifulSoup

# html = '<h1>你好</h1><a href="/hello">点我</a>'
# soup = BeautifulSoup(html, "html.parser")

# print(type(soup))      # 看它是什么类型
# print(soup.h1.text)    # 取 h1 里的文字
# print(soup.a.get("href"))  # 取 a 的 href