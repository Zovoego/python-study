import os

import gradio as gr
from openai import OpenAI
from openai import AuthenticationError, APIConnectionError, APIStatusError

key = os.environ.get("DEEPSEEK_API_KEY") or "missing"
if key == "missing":
    print("警告：没有找到环境变量 DEEPSEEK_API_KEY，请在空间「机密/环境变量」里配置")

client = OpenAI(
    api_key=key,
    base_url="https://api.deepseek.com",
)

SYSTEM = "你是招聘信息助手，不是闲聊助手。用户会描述想找的岗位（城市、薪资、岗位关键词），请按以下四段回答：\n1. 岗位方向：这类岗位通常叫什么、常见要求（1-2 句）\n2. 筛选建议：在招聘网站上的筛选条件（薪资/经验/学历）\n3. 简历重点：1-2 条可写进简历的建议\n4. 下一步：1 个可执行动作\n如果用户告诉你他的名字、偏好，或问「我叫什么」「刚才说了什么」这类关于对话本身的问题，按你记得的正常回答。只有与求职完全无关的闲聊/常识问题（天气、新闻、笑话等），才回一句「我只负责岗位和求职相关问题，比如：帮我找北京月薪 8000 以上的 Python 岗位」。不要编造实时岗位、公司或链接。回答控制在 200 字内。"

def to_messages(history):
    """把 Gradio 6 的历史（内容块列表）转成 OpenAI 的 messages 格式。"""
    msgs = []
    for item in history:
        content = item["content"]
        if isinstance(content, list):
            text = "".join(p.get("text", "") for p in content if isinstance(p, dict))
        else:
            text = str(content)
        msgs.append({"role": item["role"], "content": text})
    return msgs

def chat(message, history):
    if key == "missing":
        yield "（服务未配置，请稍后再试）"
        return
    if len(message) > 500:
        yield "问题有点长，请控制在 500 字以内。"
        return
    yield "正在思考…"
    msgs = (
        [{"role": "system", "content": SYSTEM}]
        + to_messages(history[-10:])
        + [{"role": "user", "content": message}]
    )
    try:
        resp = client.chat.completions.create(
            model="deepseek-chat",
            messages=msgs,
            temperature=0.7,
            max_tokens=800,
            timeout=30,
        )
        yield resp.choices[0].message.content
    except AuthenticationError as e:
        print(f"内部错误：{type(e).__name__} {e}")
        yield "（服务暂时不可用，请稍后再试）"
    except APIConnectionError as e:
        print(f"内部错误：{type(e).__name__} {e}")
        yield "（网络有点慢或暂时不可用，请稍后再试）"
    except APIStatusError as e:
        print(f"内部错误：{type(e).__name__} {e.status_code}")
        if e.status_code == 402:
            yield "（服务暂时繁忙，请稍后再试）"
            return
        yield "（服务暂时繁忙，请稍后再试）"
    except Exception as e:
        print(f"内部错误：{type(e).__name__} {e}")
        yield "（出错了，请稍后再试）"


clear_btn = gr.Button("清空")
chatbot = gr.Chatbot(buttons=["copy", clear_btn])
demo = gr.ChatInterface(
    fn=chat,
    chatbot=chatbot,
    title="招聘信息助手",
    description=(
        "输入城市、薪资、岗位关键词（如「北京 8000 以上的 Python 岗位」），给你岗位方向、筛选建议和简历重点。\n\n"
        "⚠️ 本应用回复由 AI 生成，仅供参考；不提供实时岗位数据（真实岗位库在 W8 接入）；请勿输入敏感个人信息。\n"
        "（首次响应可能较慢，约 5 秒，请稍等）"
    ),
    examples=[
        "帮我找北京月薪 8000 以上的 Python 岗位",
        "有没有成都的测试岗？",
        "我想找广州的运营岗位",
    ],
    concurrency_limit=2,
)

with demo:
    clear_btn.click(lambda: [], None, demo.chatbot_value)

demo.launch(server_name="0.0.0.0", server_port=7860)
