import os
import gradio as gr
from openai import OpenAI
from openai import AuthenticationError, APIConnectionError, APIStatusError

key = os.environ.get("DEEPSEEK_API_KEY")
if not key:
    raise SystemExit("没有找到环境变量 DEEPSEEK_API_KEY：先 setx DEEPSEEK_API_KEY \"sk-...\"，再重开终端")

client = OpenAI(
    api_key=key,
    base_url="https://api.deepseek.com",
)

def to_messages(history):        # ← 这块你自己写
    msgs = []
    for item in history:
        content = item["content"]
        if isinstance(content, list):
            text = "".join(p.get("text", "") for p in content if isinstance(p, dict))
        else:
            text = str(content)
        msgs.append({"role": item["role"], "content": text})
    return msgs

# 行	                                                                                                                           在干什么
# def to_messages(history):	                                                                                      定义函数；参数是 Gradio 传进来的历史（内容块列表）
# msgs = []	                                                                                                              准备一个空列表，装转换后的结果
# for item in history:	                                                                   一条一条遍历历史消息（每条形如 {'role': ..., 'content': [...], 'metadata': None, 'options': None}）
# content = item["content"]	                                                                                         取出这条消息的内容（Gradio 6 里它是列表）
# if isinstance(content, list):	                                                                                                  判断是不是列表
# text = "".join(p.get("text", "") for p in content if isinstance(p, dict))	              把列表里每一块 {'text': '你好', 'type': 'text'} 的 text 取出来拼成一个字符串；p.get("text", "") 没有 text 就当空串；if isinstance(p, dict) 过滤掉非字典
# else: text = str(content)	                                                                                  兜底：万一 content 不是列表（比如已经是字符串），直接转字符串
# msgs.append({"role": item["role"], "content": text})	                                                         组成一条 OpenAI 格式的消息：role 照抄，content 换成字符串
# return msgs	                                                                                                                   返回结果

# 输入 → 输出：

# python

# # 输入（Gradio 6 的 history）
# [{'role': 'user', 'metadata': None, 'content': [{'text': '你好', 'type': 'text'}], 'options': None},
#  {'role': 'assistant', 'metadata': None, 'content': [{'text': '你好呀', 'type': 'text'}], 'options': None}]

# # 输出（OpenAI 的 messages）
# [{'role': 'user', 'content': '你好'},
#  {'role': 'assistant', 'content': '你好呀'}]
# 为什么必须有这一层：Gradio 6 的 content 是内容块列表（能放文本/图片等），而 DeepSeek/OpenAI 的 messages 要求 content 是字符串——格式不一样，直接传会出错。所以每次调 API 前，先 to_messages(history) 翻一遍，再拼上当前 {"role": "user", "content": message} 一起发。

# 顺带：isinstance(x, list)、isinstance(p, dict) 这种「判断类型再处理」的写法，就是对付“格式不确定”的通用招——见 journal 的 [划边界] 标签。

def chat(message, history):
    yield "正在思考…"
    msgs = to_messages(history) + [{"role": "user", "content": message}]
    try:
        resp = client.chat.completions.create(model="deepseek-chat", messages=msgs)
        yield resp.choices[0].message.content
    except AuthenticationError:
        yield "（Key 无效或已删除，请检查环境变量 DEEPSEEK_API_KEY）"
    except APIConnectionError:
        yield "（网络连不上或超时，请稍后重试）"
    except APIStatusError as e:
        if e.status_code == 402:
            yield "（余额不足，请到平台充值后重试）"
            return
        yield f"（接口报错 {e.status_code}，请稍后再试）"
    except Exception as e:
        yield f"（出错了：{type(e).__name__}，请稍后再试）"

# yield 是「产出一个值，但函数不结束」——它是 Python 的生成器写法。

# 和 return 的区别
#                      return	                         yield
# 交出值之后	        函数结束	         函数暂停在这一行，之后还能继续往下跑
# 能交几次	             1 次	              多次（每遇到一次 yield 就交一次）
# 调用方拿到什么	     值本身	               一个「生成器」，要逐个取才会拿到值
# python

# def f():
#     yield "第一句"
#     yield "第二句"

# for x in f():
#     print(x)
# # 输出：第一句 / 第二句
# 在这个 chat 里它在干嘛
# Gradio 的 ChatInterface 很聪明：如果发现 fn 是个生成器（里面有 yield），它就把每 yield 出来的值当成"当前气泡内容"来更新。所以：

# python


# def chat(message, history):
#     yield "正在思考…"          # ① 立刻显示「正在思考…」（还没调 API）
#     msgs = ...
#     try:
#         resp = client.chat.completions.create(...)
#         yield resp.choices[0].message.content   # ② 答案来了 → 替换气泡
#     except AuthenticationError:
#         yield "（Key 无效…) "   # ③ 出错 → 气泡显示提示，不崩
# 时间线：

# 代码块


# 用户发消息
#    ↓
# yield "正在思考…"  → 界面马上显示「正在思考…」（函数暂停）
#    ↓（Gradio 继续驱动函数往下走）
# 调用 API，等 1~5 秒
#    ↓
# yield 答案         → 界面把气泡替换成真正回复
# 如果这里用 return 而不是 yield：return "正在思考…" 一返回函数就结束了，API 根本没机会调；也做不到"先显示提示、再换答案"。

# 所以：yield = 分阶段交结果——先交一个"占位"、再交最终答案；中间还可以交错误提示。这就是「正在思考…」能实现的原理。
# （题外：生成器还常用于流式输出——每来几个字 yield 一次，界面就一个字一个字蹦出来。你现在是"两段式"：先提示、后整段 replied。）
    
# def chat(message, history):
#     msgs = to_messages(history) + [{"role": "user", "content": message}]
#     resp = client.chat.completions.create(model="deepseek-chat", messages=msgs)
#     return resp.choices[0].message.content

# ① def chat(message, history): —— 定义函数。两个参数是 Gradio 自动传进来的：

# message：用户刚发的这句话（字符串），比如「我叫什么名字？」
# history：之前的对话记录（Gradio 的内容块列表，就是你昨天 print 出来的那种）
# ② msgs = to_messages(history) + [{"role": "user", "content": message}] —— 拼出要发给大模型的完整消息列表：

# to_messages(history)：把 Gradio 格式的历史 → 转成 openai 的 messages 格式；
# + [{"role": "user", "content": message}]：把当前这句追加到末尾；
# 所以 msgs = 历史 + 当前问题——这就是模型能「记得我是小明」的原因（记忆 = 每次把历史一起发）。
# ③ resp = client.chat.completions.create(model="deepseek-chat", messages=msgs) —— 调 DeepSeek API：指定模型 deepseek-chat，把 msgs 发过去，结果存进 resp。这就是 W6 学的那个调用。

# ④ return resp.choices[0].message.content —— 从返回对象里取出模型回复的文字，返回给 Gradio 显示成气泡。

# 再加上你之前的 yield "正在思考…" 和 try/except：先让界面显示「正在思考…」，然后调 API，最后把答案 yield 出去；出错就 yield 一句提示。

# 而且 ChatInterface 收到这个返回值后，会自动把它作为 assistant 消息加进 history——下一次它再调 chat 时，history 里就有这一轮了。这就是"多轮对话"的闭环。

clear_btn = gr.Button("清空")
chatbot = gr.Chatbot(buttons=["copy", clear_btn])
demo = gr.ChatInterface(
    fn=chat,
    chatbot=chatbot,
    title="招聘信息助手",
    description="⚠️ 本应用回复由 AI 生成，仅供参考，请自行核实；请勿输入敏感个人信息。",
)

with demo:
    clear_btn.click(lambda: [], None, demo.chatbot_value)

demo.launch()