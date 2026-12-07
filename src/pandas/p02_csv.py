# p02_csv.py —— 读一份真实的 CSV
import pandas as pd

df = pd.read_csv(r"data\jobs_sample.csv", encoding="utf-8")

print("=== 读进来是什么 ===")
print(df)

print()
print("形状:", df.shape)

print()
print("=== info() ===")
df.info()

print()
print("=== 列名 ===")
print(list(df.columns))