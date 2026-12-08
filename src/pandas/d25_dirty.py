# d25_dirty.py —— D25 下午：真实脏数据全流程
import sys
import pandas as pd

try:
    df = pd.read_csv("data/jobs_dirty.csv", encoding="utf-8")
except FileNotFoundError:
    print("接住了：找不到 data/jobs_dirty.csv，先退出")
    sys.exit()

print("读到了", len(df), "行")

print()
print("=== 1. 先看整体 ===")
print("形状：", df.shape)

print()
print("=== 2. 看缺失 ===")
print(df.isnull().sum())

print()
print("=== 3. 一行一行看（关键）===")
print(df.to_string())

print()
print("=== 城市有哪些不同写法 ===")
print(df["城市"].unique())

print()
print("=== 有几行重复 ===")
print(df.duplicated().sum())

# print()
# df["城市"] = df["城市"].str.strip()
# df["城市"] = df["城市"].str.replace("北京市", "北京")
# print(df["城市"].unique())

print()
print("=== 4. 开始清洗 ===")

# 1. 去空格、统一城市名
df["城市"] = df["城市"].str.strip()
df["城市"] = df["城市"].str.replace("北京市", "北京")

# 2. 空字符串 → NaN（不然 dropna 认不出）
df = df.replace("", pd.NA)

# 3. 删全空行
df = df.dropna(how="all")

# 4. 删没有标题的行
df = df.dropna(subset=["标题"])

# 5. 经验空 → 填"不限"
df["经验"] = df["经验"].fillna("不限")

# 6. 去重
df = df.drop_duplicates()

# 7. 行号重排
df = df.reset_index(drop=True)

print("清洗后：", df.shape)
print(df.to_string())

print()
print("=== 5. 存回 ===")
df.to_csv("data/jobs_clean_full.csv", index=False, encoding="utf-8-sig")
print("已保存，共", len(df), "行")