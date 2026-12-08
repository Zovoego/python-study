# d25_pandas.py —— D25：选列、筛行、缺失值、去重
import pandas as pd

df = pd.read_csv("data/jobs_sample.csv", encoding="utf-8")

print("=== 1. 选一列 ===")
print(df["标题"])

print()
print("=== 2. 选多列（注意两层方括号）===")
print(df[["标题", "薪资"]])

print()
print("=== 3. 筛行：只看北京 ===")
print(df[df["城市"] == "北京"])

print()
print("=== 4. 筛行 + 选列 ===")
print(df[df["城市"] == "北京"][["标题", "薪资"]])

print()
print("=== 5. 看看有没有空值 ===")
print(df.isnull().sum())

# print()
# print(df["城市"] == "北京")

print("=== 6. 手动造两个空值 ===")
df.loc[2, "薪资"] = None      # 第 2 行薪资变空
df.loc[5, "城市"] = None      # 第 5 行城市变空
print(df.isnull().sum())

# print()
# print(df.dropna())              # 删掉任何含空的行
# print()
# print(df.fillna("待定"))         # 把空填成"待定"
# print()
# print(df.drop_duplicates())     # 去重

print()
print("原表：", len(df))
print()
print("dropna：", len(df.dropna()))
print()
print("fillna：", len(df.fillna("待定")))
print()
print("drop_duplicates：", len(df.drop_duplicates()))

print()
print("=== 7. 造一行重复 ===")
df.loc[10] = df.loc[0]       # 把第 0 行复制到第 10 行
print("现在有", len(df), "行")
print("去重后", len(df.drop_duplicates()), "行")

print()
print("=== 8. 存回 ===")
# clean = df.dropna()
clean = df.dropna().drop_duplicates().reset_index(drop=True)
clean.to_csv("data/jobs_clean.csv", index=False, encoding="utf-8-sig")
print("已保存，共", len(clean), "行")