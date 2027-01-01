import os
import csv
from openai import OpenAI
from math import sqrt

with open("data/jobs_d31_clean.csv", "r", encoding="utf-8-sig", newline="") as f:   # ① 读用 utf-8-sig
    rows = list(csv.reader(f))
header = rows[0]
texts = []
for row in rows[1: ]:
    d = dict(zip(header, row))
    texts.append(f"岗位：{d['岗位名']}｜公司：{d['公司']}｜城市：{d['城市']}｜薪资：{d['薪资']}｜学历：{d['学历']}｜招聘人数：{d['招聘人数']}")   # ② 键是「岗位名」

print(texts[0])        # 看格式
print(len(texts))      # 20

client = OpenAI(api_key=os.environ["SILICONFLOW_API_KEY"], base_url="https://api.siliconflow.cn/v1")

def embed(texts):
    resp = client.embeddings.create(model="BAAI/bge-m3", input=texts)
    return [d.embedding for d in resp.data]

vecs = embed(texts)
print("向量数:", len(vecs), "维度:", len(vecs[0]))

def cosine(a, b):
    return sum(x*y for x,y in zip(a,b)) / (sqrt(sum(x*x for x in a)) * sqrt(sum(y*y for y in b)))

question = "北京招 Python 的岗位有哪些"
qvec = embed([question])[0]
scores = [(cosine(qvec, v), i) for i, v in enumerate(vecs)]
scores.sort(reverse=True)
for score, i in scores[:3]:
    print(f"{score:.3f} | {texts[i]}")

# print("含北京的:", sum("北京" in t for t in texts))    # 预期 0
# print("含Python的:", sum("Python" in t for t in texts)) # 预期 0