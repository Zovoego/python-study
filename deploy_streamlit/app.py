import os

import streamlit as st
from openai import OpenAI, AuthenticationError, APIConnectionError, APIStatusError

st.set_page_config(page_title="招聘信息助手", page_icon="💼")


def get_key():
    """Streamlit Cloud 用 st.secrets；本地用环境变量。"""
    try:
        return st.secrets["DEEPSEEK_API_KEY"]
    except Exception:
        return os.environ.get("DEEPSEEK_API_KEY")


key = get_key()
if not key:
    st.error("没有配置 DEEPSEEK_API_KEY：本地用 setx，Streamlit Cloud 用 App settings → Secrets 配。")
    st.stop()

client = OpenAI(api_key=key, base_url="https://api.deepseek.com")

st.title("招聘信息助手")
st.caption("⚠️ 本应用回复由 AI 生成，仅供参考，请自行核实；请勿输入敏感个人信息。")

if "messages" not in st.session_state:
    st.session_state.messages = []

with st.sidebar:
    if st.button("清空对话"):
        st.session_state.messages = []
        st.rerun()

for m in st.session_state.messages:
    with st.chat_message(m["role"]):
        st.markdown(m["content"])

prompt = st.chat_input("想问什么？例如：帮我找北京月薪 8000 以上的 Python 岗位")
if prompt:
    st.session_state.messages.append({"role": "user", "content": prompt})
    with st.chat_message("user"):
        st.markdown(prompt)
    with st.chat_message("assistant"):
        placeholder = st.empty()
        placeholder.markdown("正在思考…")
        try:
            resp = client.chat.completions.create(
                model="deepseek-chat",
                messages=st.session_state.messages,
            )
            answer = resp.choices[0].message.content
        except AuthenticationError:
            answer = "（Key 无效或已删除，请检查 Secrets 里的 DEEPSEEK_API_KEY）"
        except APIConnectionError:
            answer = "（网络连不上或超时，请稍后重试）"
        except APIStatusError as e:
            if e.status_code == 402:
                answer = "（余额不足，请到平台充值后重试）"
            else:
                answer = f"（接口报错 {e.status_code}，请稍后再试）"
        except Exception as e:
            answer = f"（出错了：{type(e).__name__}，请稍后再试）"
        placeholder.markdown(answer)
    st.session_state.messages.append({"role": "assistant", "content": answer})
