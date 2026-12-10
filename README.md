# Python 学习记录 · 从零到 FastAPI

我从 2026 年 11 月 12 日起从零学 Python，一个月（D1–D26）从 `print` 写到 FastAPI 接口，目标：AI 应用开发岗。

## 目录

| 目录 | 内容 |
|---|---|
| `src/basics/` | 基础语法，从 print 到类，按学习顺序排列 |
| `src/practice/` | 每天学习后的练习与盲测题（含 D15/D16 的补做练习） |
| `src/sql/` | SQLite 建表、插入、条件查询、分组统计、JOIN |
| `src/pandas/` | Pandas 读 CSV、清洗、对比，以及 requests 入门 |
| `main.py` | FastAPI 接口练习（D26 起：根接口、路径参数、查询参数） |
| `docs/` | `errors.md` 报错手册、`journal.md` 学习日志、`problems.md` 题眼表 |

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
# FastAPI 练习另需：pip install fastapi uvicorn

# 4. 跑一个看看
python src/pandas/d25_dirty.py
# 或启动接口（D26 起）
uvicorn main:app --reload
```

需要 Python 3.10 或更高版本。

## 现在学到哪了

**D26（2026-12-09）**：FastAPI 入门——能写 `GET /` 接口、路径参数与查询参数，用 `uvicorn` 启动并在浏览器/`/docs` 里调通。

之前走过的：Python 基础语法（变量/循环/函数/类）→ 文件读写与 JSON → git → SQL（建表/查询/分组/JOIN）→ Pandas 清洗。

## 接下来

- W5 剩余：`requests` + `BeautifulSoup` 采集岗位数据，100 条落 CSV
- W6：调用大模型 API（DeepSeek / 通义）
- W7：Gradio / Streamlit 部署到公网
- W8：RAG 问答系统
- W9：项目打磨 + 第一版简历
