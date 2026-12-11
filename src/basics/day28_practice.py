import requests
import csv
from bs4 import BeautifulSoup

r = requests.get("https://www.runoob.com", timeout=10)
r.encoding = r.apparent_encoding
soup = BeautifulSoup(r.text, "html.parser")

print("标题:", soup.title.text if soup.title else "无")
links = soup.find_all("a")
print("链接数量:", len(links))
for a in links[:10]:
    print(a.get("href"), "|", a.text[:20])

rows = []
for a in links:
    t = " ".join(a.text.split())   # 把所有空白（含换行）压成单个空格
    # t = a.text.strip()
    href = a.get("href")
    if t and href:
        rows.append([t, href])

with open("data/runoob_links.csv", "w", newline="", encoding="utf-8-sig") as f:
    w = csv.writer(f)
    w.writerow(["文字", "链接"])
    w.writerows(rows)

print("已保存:", len(rows), "行")