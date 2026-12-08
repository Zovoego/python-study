import pandas as pd

print("=== 对比实验 ===")
raw = pd.read_csv("data/jobs_dirty.csv", encoding="utf-8")
raw["城市"] = raw["城市"].str.strip()
raw = raw.replace("", pd.NA)

print("原数据：", len(raw), "行")
print("默认 dropna() 后：", len(raw.dropna()), "行")
print("默认 dropna 后的重复行数：", raw.dropna().duplicated().sum())
print()
print("默认 dropna 后剩什么：")
print(raw.dropna()[["标题", "经验"]].to_string())