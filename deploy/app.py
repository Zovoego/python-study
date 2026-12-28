import os

import gradio as gr
from openai import OpenAI
from openai import AuthenticationError, APIConnectionError, APIStatusError

key = os.environ.get("DEEPSEEK_API_KEY")
if not key:
    raise SystemExit('没有找到环境变量 DEEPSEEK_API_KEY：先 setx DEEPSEEK_API_KEY "sk-..."，再重开终端')

client = OpenAI(
    api_key=key,
    base_url="https://api.deepseek.com",
)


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


clear_btn = gr.Button("清空")
chatbot = gr.Chatbot(buttons=["copy", clear_btn])
demo = gr.ChatInterface(
    fn=chat,
    chatbot=chatbot,
    title="招聘信息助手",
    description=(
        "输入城市、薪资、岗位关键词（如「北京 8000 以上的 Python 岗位」），我会给你求职建议和岗位方向。\n\n"
        "⚠️ 本应用回复由 AI 生成，仅供参考，请自行核实；请勿输入敏感个人信息。\n"
        "（首次响应可能较慢，约 5 秒，请稍等）"
    ),
    examples=[
        "帮我找北京月薪 8000 以上的 Python 岗位",
        "有没有成都的测试岗？",
        "我想找广州的运营岗位",
    ],
)

with demo:
    clear_btn.click(lambda: [], None, demo.chatbot_value)

demo.launch()
