# Python 学习记录 · 从零到 FastAPI

我从 2026 年 11 月 12 日起从零学 Python，一个月从 `print` 写到 FastAPI 接口和招聘数据采集，目标：AI 应用开发岗。

**方向已定（D30 决策，2026-12-13）：招聘信息助手**——手上有 100 条真实岗位数据（`data/jobs_100.csv`，6 字段 × 100 行），继续做「求职 / 招聘信息助手」这条线。

## 目录

| 目录 | 内容 |
|---|---|
| `src/basics/` | 基础语法，从 print 到类，按学习顺序排列 |
| `src/practice/` | 每天学习后的练习与盲测题（含 D15/D16 的补做练习） |
| `src/sql/` | SQLite 建表、插入、条件查询、分组统计、JOIN（D31：`d31_sqlite.py` 入库、`d31_query.py` 分组统计） |
| `src/pandas/` | Pandas 读 CSV、清洗、对比，以及 requests 入门 |
| `data/` | 采集与练习数据（`jobs_100.csv` = 100 条岗位数据，6 字段；`jobs_d31_clean.csv` = 清洗后 100 行 × 7 列；`jobs.db` = SQLite 库） |
| `main.py` | FastAPI 接口练习（D26 起：根接口、路径参数、查询参数；D27：Pydantic + POST；D32：`/jobs` 接 SQLite 真实数据 + `?city=` 过滤） |
| `docs/` | `errors.md` 报错手册、`journal.md` 学习日志、`problems.md` 题眼表、`补题计划.md` 每日刷题执行表、`问答记录.md` 问出口的问题与答案 |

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

**D32（2026-12-15）**：`/jobs` 接口接上 SQLite 真实数据——`get_jobs(city)` 参数化查询（`WHERE 城市 = ?`），`/jobs` 返回 `{"count": 100, "jobs": [...]}`，`/jobs?city=北京` 返回 8 条，空结果 `{"count": 0, "jobs": []}` 不报错；顺带刷了 66 加一、88 合并两个有序数组。

**D33（2026-12-16）**：DeepSeek 开放平台注册 + API Key 环境变量 + `openai` SDK 发第一个请求——`src/basics/d33_chat.py` 打印出模型回复；顺带补了 169 多数元素（字典计数 / 排序取中 / Boyer-Moore 投票）。

**D34（2026-12-17）**：大模型 API 第二课——`system` / `temperature` / `max_tokens` / `stream` 四个实验（`src/basics/d34_messages.py`）：system 控长度、temperature 0 vs 1 看随机性、max_tokens 截断与 `finish_reason`、stream 流式增量；顺带补了 21 合并两个有序链表（dummy 哨兵 + 双指针）、226 翻转二叉树（递归/前中后序等价）。

**D35（2026-12-18）**：命令行多轮对话——「记忆 = 每次把历史一起发」：`d35_memory_test.py` 对比（不带历史「不知道你的名字」vs 带历史「你好小明呀」）；`src/basics/d35_chat.py` 连聊 5 轮不丢上下文；顺带补了 13 罗马数字转整数（看下一位）、14 最长公共前缀（按列比较）。

**D36（2026-12-19）**：让大模型输出 JSON——`src/basics/d36_json.py`（system 三句 + few-shot，稳出 `{"city","min_salary","keyword"}`）；`d36_repair.py` 两层校验（`json.loads` + `validate`）+ 自修复（失败把错误发回、最多重试 2 次）；顺带补了 20 有效的括号、58 最后一个单词长度、344 反转字符串。

**D37（2026-12-20）**：栈 / 链表 / 树刷题——104 二叉树最大深度（递归 `1+max(左,右)`）、141 环形链表（快慢指针 `while fast and fast.next`）；W6 周复盘完成。

**D38（2026-12-21）**：命令行多轮对话工具升级——`/clear`、`/exit`、异常三分类（Key 错 `AuthenticationError` / 断网 `APIConnectionError` / 余额不足 402 预留）+ 兜底提示，出错 `history.pop()` 撤掉未回答的消息；刷题 160 相交链表（双指针换头）、206 反转链表（三指针）；读了提示工程六策略。

**D39（2026-12-22）**：命令行多轮对话工具加三个命令——`/summary`（临时 messages 总结，不动 history）、`/translate 你好世界`（独立 system 翻译、不进历史）、`/role 你是一个历史老师`（system 叠加，`/clear` 不清人设，`/role 默认` 恢复）+ 复盘「大模型 vs 普通程序」；W6 收尾，补题清零。

**D40（2026-12-23）**：Gradio 入门——`pip install gradio`（6.34.0）→ `gr.Interface` 最简 demo（`reverse_string` 倒序串，浏览器 `127.0.0.1:7860` 验证）→ `gr.ChatInterface` 对话框（`fn(message, history)` 多轮回复）；看清 gradio 6 的 `history` 是内容块列表（`content: [{'text': ..., 'type': 'text'}]`），不是 openai 风格 str，D41 接 W6 前用 `to_messages` 转换。

**D41（2026-12-24）**：`app.py` 把 W6 的 API 接进 Gradio——`to_messages`（gradio 内容块→openai messages）+ `chat` 生成器（先 yield「正在思考…」）+ 异常分类提示 + Key 启动检查；`ChatInterface` 加标题/免责说明、`Chatbot(buttons=[...])` 清空按钮（清 `demo.chatbot_value` 同步清内部历史）。浏览器里 2 轮记忆 ✔、清空后「不记得」✔。

**D42（2026-12-25）**：部署上线——Hugging Face 注册/登录被 418（网络层）挡住，改走 **Streamlit Community Cloud**：新建 `Zovoego/job-assistant` 仓库 + Streamlit 版 `app.py`（`st.chat_*` + `session_state` + 4 类异常兜底 + 清空对话）+ `requirements.txt`；Secrets 配 `DEEPSEEK_API_KEY`；公网地址 **https://job-assistant-ej5v7gtygdb2m6y2gjfdi.streamlit.app**（2 轮记忆 ✔、清空后不记得 ✔）。

**D43（2026-12-26）**：部署上线——Streamlit Cloud 的公开 app 仍要求查看者登录（匿名 303→404），HF 国内 418 → 改走 **ModelScope 创空间**（Gradio 版 `deploy/app.py` + `requirements.txt` + 精简 `README.md`，密文变量配 `DEEPSEEK_API_KEY`）；公网地址 **https://www.modelscope.cn/studios/Zovoego/job-assistant**（无痕窗口免登录可开、2 轮记忆 ✔、正在思考… ✔、清空 ✔）。

**D44（2026-12-27）**：★ 里程碑——公网链接发出去：无痕窗口免登录 ✔、手机 5G 流量打开 ✔、同学「可以使用」✔；刷题 53 最大子数组和（Kadane `cur/best`，O(n)/O(1)）、70 爬楼梯（`f(n)=f(n-1)+f(n-2)` 滚动，O(1) 空间）；W7 复盘 + 周总结。

**D45（2026-12-28）**：界面优化 + 错误兜底——ModelScope 版 `app.py` 加「一句话说明 + 3 个示例问题（examples）+ 首次响应约 5 秒提示」，重新上传 → 重新部署 → 无痕刷新验证示例可点 ✔；刷题 94 中序遍历（递归 + 栈迭代）、104 最大深度复习（闭卷 `1+max(左,右)`）。

**D46（2026-12-29）**：W7 收尾——按同学反馈（「更像聊天助手」「没有真实岗位数据源」）把定位改成「岗位助手」：`deploy/app.py` 加 SYSTEM 四段结构 + 无关拒答例外 + 示例问题 + 说明；该反馈的「真实数据源」留给 W8（RAG + 岗位库）。顺手按审查建议做了错误文案脱敏、500 字输入限制、`history[-10:]`、`temperature/max_tokens/timeout`、`concurrency_limit=2`，并修复 `except APIStatusError` 非 402 分支漏 yield 的 bug。本地 + 线上无痕 4 项验证全过 ✔；W7 验收「公网 URL，3 个同学能打开并正常对话」✔


**D47（2026-12-31）**：RAG 原理日——embedding 是「文字 → 固定长度向量，语义近则方向近」；余弦相似度 0.9 很像 / 0.1 几乎无关；RAG 7 步（文档→切块→向量→存库→问题→检索→生成）；为什么不能直接丢整篇文档（模型没你的资料 / 上下文窗口有限 / 贵慢且干扰）；手算余弦 2 题 + 口述 7 步。

**D48（2027-01-01）**：手写 embedding 检索——`src/basics/d48_embed.py`（SiliconFlow `BAAI/bge-m3`，1024 维）：读 `jobs_d31_clean.csv` 拼 20/100 段 → `embed` → 手写 `cosine` → 排序取 top3；验证了「检索上限 = 素材上限」：20 条库问北京/Python 只能凑 0.48 的无关结果（库里 0 条北京/0 条 Python），换匹配问题 0.60–0.72 命中、扩到 100 条库北京岗位召回 0.58。也踩了 CSV 表头 BOM 的坑（读也要 `utf-8-sig`）。

**D49（2027-01-01）**：chromadb 存向量 + 查询——`src/basics/d49_chroma.py`：`PersistentClient(path="data/chroma")` + 自定义 `EmbeddingFunction`（复用 bge-m3，避开默认 ONNX 模型下载）→ `col.add` 100 条 → `col.query` 返回 top3 + distance；重启再跑「已有数据，跳过: 100」幂等；实测 chroma 的 distance 是 L2 平方距离（`cos = 1 − d/2`，0.825 ↔ 0.587 与 D48 手算对上）；也发现「广州/运营/成都/测试」在库里其实没有真正匹配（关键词只在公司名里）。

**D50（2027-01-02）**：切块 + 元数据 + 入库 `jobs_kb`——按 `城市` 分组 51 篇 + `docs/journal.md` 长文，`split_text(size=500, overlap=50)` → 257 块（min 52 / max 500 / avg 421；journal 91715 字 → 204 块）；每条带元数据 `source/title/city`，幂等入库（再跑「已有数据，跳过: 257」）；发现混合库 top5 会混进 journal 块（journal 也含「北京」「Python」）→ 用 `where={"source": ...}` / `where={"city": "北京"}` 过滤后全是岗位块；同时看到「语义相似 ≠ 真相关」（北京问题 top5 仍有长安/桥西/四川）→ 交给 D51 的 Prompt 兜底。

之前走过的：FastAPI（D26–D27：路径/查询参数、Pydantic、POST）→ Python 基础语法（变量/循环/函数/类）→ 文件读写与 JSON → git → SQL（建表/查询/分组/JOIN）→ Pandas 清洗。

## 接下来

- W5 已完成 ✓（D33 已注册 DeepSeek 平台并跑通第一个 API 请求）
- W6 已完成 ✓（D34–D38：参数与流式、多轮对话、JSON 输出与自修复、工具命令与异常处理）
- W7 已完成 ✓（D40–D44：Gradio 入门 → 接 API → 部署上线 → 手机流量+同学试用；公网地址 https://www.modelscope.cn/studios/Zovoego/job-assistant）；D45 界面优化/示例问题/首次响应提示已完成；D46 按反馈改定位 + 收尾完成 ✔
- W8（进行中）：RAG 问答系统——D47 原理 ✓、D48 手写 embedding 检索 ✓、D49 chromadb 存向量+查询 ✓、D50 切块+元数据+入库 jobs_kb（257 块）与 where 过滤 ✓；接下来 D51 RAG 接入、D52 调优
- W9：项目打磨 + 第一版简历
