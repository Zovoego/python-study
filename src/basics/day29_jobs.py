import requests
import time
import csv
from bs4 import BeautifulSoup

all_rows = []
for page in range(1,6):
    headers = {
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36"
    }
    url = f"https://www.ciiczhaopin.com/position/list?page={page}"
    r = requests.get(url, headers=headers, timeout=10)
    r.encoding = r.apparent_encoding
    soup = BeautifulSoup(r.text, "html.parser")
    links = soup.find_all("li", class_="position-info-item")
    print(f"第 {page} 页: {len(links)} 条")

    for li in links:
        name = li.find("h3", class_="job-name")
        name = name.find("a").get("title") if name else ""
        
        company = li.find("div", class_="info-company")
        company = company.find("h3").find("a").get("title") if company else ""
        
        salary = li.find("span", class_="job-salary")
        salary = salary.get("title") if salary else ""

        edu = li.find("span", class_="job-education")
        edu = edu.get("title") if edu else ""
        
        num = li.find("span", class_="job-recruitment-number")
        num = num.get("title") if num else ""
        
        addr = li.find("span", class_="job-address")
        addr = addr.get("title") if addr else ""
        city = addr.split("|")[-1] if addr else ""

        all_rows.append((name, company, city, salary, edu, num))

    time.sleep(1)                               # 礼貌延时，别连发

print("总计:", len(all_rows))

with open("data/jobs_100.csv", "w", newline="", encoding="utf-8-sig") as f:
    w = csv.writer(f)
    w.writerow(["岗位名", "公司", "城市", "薪资", "学历", "招聘人数"])
    w.writerows(all_rows)
print("已保存:", len(all_rows), "条")

with open("data/jobs_100.csv", newline="", encoding="utf-8-sig") as f:
    rows = list(csv.reader(f))
print("数据行:", len(rows) - 1)
print("每行列数:", {len(r) for r in rows})   # 应该只有 {6}
    

# headers = {
# "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36"
# }
    
# r = requests.get("https://www.ciiczhaopin.com/position/list", headers=headers, timeout=10)
# r.encoding = r.apparent_encoding
# soup = BeautifulSoup(r.text, "html.parser")
    
# print("标题:", soup.title.text if soup.title else "无")
# links = soup.find_all("li", class_="position-info-item")
# print((links)[0].prettify())
# print("职位数量:", len(links))
# # for li in links:
#     a = li.find("a")
#     if a:
#         print(a.get("href"), "|", a.text.strip()[:100])

# for li in links:
#     name = li.find("h3", class_="job-name")
#     name = name.find("a").get("title") if name else ""

#     company = li.find("div", class_="info-company")
#     company = company.find("h3").find("a").get("title") if company else ""

#     salary = li.find("span", class_="job-salary")
#     salary = salary.get("title") if salary else ""

#     addr = li.find("span", class_="job-address")
#     addr = addr.get("title") if addr else ""
#     city = addr.split("|")[-1] if addr else ""

#     edu = li.find("span", class_="job-education")
#     edu = edu.get("title") if edu else ""

#     num = li.find("span", class_="job-recruitment-number")
#     num = num.get("title") if num else ""

#     # 学历、招聘人数同样取
#     print("岗位:", name)
#     print("公司:", company)
#     print("城市:", city)
#     print("薪资:", salary)
#     print("学历:", edu)
#     print("招聘人数:", num)
#     print("-" * 40)
