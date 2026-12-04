# Python 学习记录 · 从零到 SQL

我从 2026 年 11 月起从零学 Python，21 天从 print 写到 SQL 分组统计，备战 AI 开发岗。

## 目录

| 目录 | 内容 |
|---|---|
| `src/basics/` | 学习 Python 的过程，从 print 到类，按学习顺序排列 |
| `src/practice/` | 每天学习过后，对应练习的题目 |
| `src/sql/` | SQLite 建表、查询、分组统计 |
| `docs/` | 踩过的坑和总结出来的方法 |

## 怎么跑

```bash
# 1. 建虚拟环境
python -m venv venv

# 2. 激活（Windows PowerShell）
.\venv\Scripts\activate

# 如果报「无法加载文件 Activate.ps1，因为在此系统上禁止运行脚本」，
# 先执行下面这行，再重新激活：
Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass

# 3. 装依赖
pip install -r requirements.txt

# 4. 跑一个看看
python src/sql/day21.py
```

需要 Python 3.10 或更高版本。

## 现在学到哪了

现在学到了数据库（SQLite，会建表、插入、条件查询、分组统计）。

## 接下来

马上要学习 JOIN、Pandas 等内容，之后还有 FastAPI、大模型 API、部署上线、RAG 问答系统等。