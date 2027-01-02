import os, csv, collections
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
groups = collections.defaultdict(list)
for row in rows[1:]:
    d = dict(zip(header, row))
    line = f"岗位：{d['岗位名']}｜公司：{d['公司']}｜薪资：{d['薪资']}｜学历：{d['学历']}｜招聘人数：{d['招聘人数']}"
    groups[d['城市']].append(line)

docs = [(city, f"城市：{city}\n" + "\n".join(lines)) for city, lines in groups.items()]
print("篇数:", len(docs))
print("最长一篇字数:", max(len(t) for _, t in docs), "| 最短:", min(len(t) for _, t in docs))
print("北京篇:", len(dict(docs)["北京"]), "字")

docs.append(("journal", open("docs/journal.md", encoding="utf-8").read()))
print("篇数:", len(docs))

def split_text(text, size=500, overlap=50):
    chunks, start = [], 0
    while start < len(text):
        chunks.append(text[start:start + size])
        start += size - overlap
    return chunks

all_chunks = []
for name, text in docs:
    all_chunks += split_text(text)
lens = [len(c) for c in all_chunks]
print("块数:", len(all_chunks), "| min:", min(lens), "| max:", max(lens), "| avg:", sum(lens) // len(lens))

db = chromadb.PersistentClient(path="data/chroma")
col = db.get_or_create_collection(name="jobs_kb", embedding_function=BgeEF())   # 新集合，别动 jobs_bge

ids, chunk_texts, metas = [], [], []
for name, text in docs:
    for i, ch in enumerate(split_text(text)):
        ids.append(f"{name}-{i}")
        chunk_texts.append(ch)
        metas.append({
            "source": "jobs_d31_clean.csv" if name != "journal" else "docs/journal.md",
            "title": f"{name}岗位" if name != "journal" else "journal",
            "city": name if name != "journal" else "",
        })

if col.count() == 0:
    col.add(ids=ids, documents=chunk_texts, metadatas=metas)
    print("已入库块:", col.count())
else:
    print("已有数据，跳过:", col.count())

res = col.query(query_texts=["北京招 Python 的岗位有哪些"], n_results=5,
                where={"city": "北京"})
for doc, dist, meta in zip(res["documents"][0], res["distances"][0], res["metadatas"][0]):
    print(f"{dist:.3f} | {meta['city']} | {doc[:60].replace(chr(10),' / ')}...")
