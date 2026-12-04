# Python 学习记录 · D1–D21

2026 年 11 月 12 日起，从零开始学 Python。每天一个脚本，全部记录在这里。

**目标岗位**：AI 应用开发 / 大模型应用（不考研，走工程路线）

---

## 这个仓库是什么

不是教程，是**我的学习轨迹**。每个文件都是一天的成果，写得不好看，但都跑通过。

| 目录 | 内容 |
|---|---|
| `src/basics/` | D1–D17：语法、容器、函数、文件、JSON、类 |
| `src/practice/` | 练习题（每天一份，含自测题） |
| `src/sql/` | D20–D21：SQLite 建表、查询、分组统计 |
| `docs/errors.md` | 报错速查：11 种 Python 错误 + SQL 速查 + 默认写法 |
| `docs/journal.md` | 错题本 + 方法库，按天记录 |

---

## 怎么跑

```bash
# 1. 建虚拟环境
python -m venv venv

# 2. 激活（Windows PowerShell）
.\venv\Scripts\activate
# 如果报「禁止运行脚本」：Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass

# 3. 装依赖
pip install -r requirements.txt

# 4. 跑任意脚本（从仓库根目录跑，数据文件在根目录）
python src/sql/day21.py
```

---

## 项目结构

```
PythonStudy/
├── README.md
├── requirements.txt
├── .gitignore
├── jobs.db / jobs.csv / *.json    ← 脚本用的示例数据
├── src/
│   ├── basics/
│   │   ├── day01.py ~ day17.py    每天一课
│   │   ├── d11_review.py / d11_traps.py   D11 复盘盲测与陷阱题
│   │   ├── d12.py ~ d14.py        补课：函数 + 容器组合
│   │   └── d15_practice.py / d16_practice.py
│   ├── practice/
│   │   └── practice01.py ~ practice09.py
│   └── sql/
│       ├── day20.py               建表 + 插入数据
│       ├── day20_query.py         条件查询
│       ├── day21.py               分组统计
│       └── day21_compare.py       WHERE vs HAVING 对比
└── docs/
    ├── errors.md
    └── journal.md
```

---

## 进度

| 阶段 | 日期 | 内容 |
|---|---|---|
| D1–D4 | 11/12–11/15 | `print`、变量、字符串、`input`、`if/elif` |
| D5–D8 | 11/16–11/19 | 列表、`for`、`while`、字典 |
| D9–D14 | 11/20–11/25 | 函数、参数、`return`、作用域、函数组合 |
| D15–D16 | 11/26–11/28 | 文件读写、CSV、JSON |
| D17 | 11/30 | 类、`__init__`、方法 |
| D18 | 12/01 | venv、pip、git 全流程 |
| D19 | 12/02 | 推上 GitHub |
| D20–D21 | 12/03–12/04 | SQLite：建表、查询、分组统计 |

---

## 现在会什么

**Python**

- 数据类型：`str` / `int` / `float` / `list` / `dict` / `tuple` / `set`
- 控制流：`if/elif/else`、`for`、`while`、`break` / `continue`
- 函数：定义、参数、默认参数、`return`、作用域、函数组合
- 文件：`open` 三种模式、`with`、CSV（`csv` 模块）、JSON（`json` 模块）
- 类：`class`、`__init__`、`self`、方法、对象转 JSON

**工具**

- `venv` + `pip` + `requirements.txt`（环境隔离）
- `git`：`init` / `add` / `commit` / `push` / `restore` / `log` / `show`
- GitHub：建仓库、远程推送

**SQL（SQLite）**

- 建表、插入、删除
- 查询：`WHERE` / `ORDER BY` / `LIMIT`
- 分组：`GROUP BY` / `COUNT` / `SUM` / `AVG` / `MAX` / `MIN` / `HAVING`

---

## 学习方式

1. **先猜后跑** —— 每段代码先预测输出，再运行对照
2. **故意犯错** —— 主动制造错误，看报错长什么样
3. **写错题本** —— `docs/journal.md` 记「想歪了」「踩坑了」的事
4. **闭卷验证** —— 每隔几天不看笔记重做一遍

---

## 接下来

- W4 剩余：SQL 多表连接（`JOIN`）、Pandas 入门
- W5：FastAPI、数据采集
- W6：大模型 API
- W7：部署上线（**关键节点**）
- W8：RAG 问答系统
- 2027 年 2 月：春招投递
