import sys
import pandas as pd

pd.set_option("display.unicode.east_asian_width", True)   # 中文按 2 格宽算
pd.set_option("display.unicode.ambiguous_as_wide", True)  # •、— 这类歧义字符也按宽算
pd.set_option("display.width", 200)                       # 别折行

try:
    df = pd.read_csv("data/jobs_100.csv", encoding="utf-8-sig")
except FileNotFoundError:
    print("接住了：找不到 data/jobs_100.csv，先退出")
    sys.exit()

print()
df["薪资"] = df["薪资"].fillna("面议")
df["薪资类型"] = "月薪"                              # 先给所有行一个默认值
df.loc[df["薪资"].str.contains("元/天"), "薪资类型"] = "日薪"
df.loc[df["薪资"] == "面议", "薪资类型"] = "面议"

print()
print(df.to_string())

print()
print(df["薪资类型"].value_counts())                # 3. 验证：月薪 92 / 面议 6 / 日薪 2

print()
df.to_csv("data/jobs_d31_clean.csv", index=False, encoding="utf-8-sig")  # 4. 存盘