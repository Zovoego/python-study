import os, csv
import chromadb
from chromadb import EmbeddingFunction
from openai import OpenAI

client = OpenAI(api_key=os.environ["SILICONFLOW_API_KEY"], base_url="https://api.siliconflow.cn/v1")

def embed(texts):
    resp = client.embeddings.create(model="BAAI/bge-m3", input=list(texts))
    return [d.embedding for d in resp.data]

class BgeEF(EmbeddingFunction):
    def __call__(self, input):
        return embed(input)
    def name(self):
        return "bge-m3"

with open("data/jobs_d31_clean.csv", "r", encoding="utf-8-sig", newline="") as f:
    rows = list(csv.reader(f))
header = rows[0]
texts = []
for row in rows[1:]:
    d = dict(zip(header, row))
    texts.append(f"岗位：{d['岗位名']}｜公司：{d['公司']}｜城市：{d['城市']}｜薪资：{d['薪资']}｜学历：{d['学历']}｜招聘人数：{d['招聘人数']}")

db = chromadb.PersistentClient(path="data/chroma")
col = db.get_or_create_collection(name="jobs_bge", embedding_function=BgeEF())

if col.count() == 0:
    col.add(ids=[str(i) for i in range(len(texts))], documents=texts)
    print("已入库:", col.count())
else:
    print("已有数据，跳过:", col.count())

res = col.query(query_texts=["广州的运营岗位"], n_results=3)
for doc, dist in zip(res["documents"][0], res["distances"][0]):
    print(f"{dist:.3f} | {doc}")