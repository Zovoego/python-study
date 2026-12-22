import gradio as gr

def chat(message, history):
    print("history =", history)   # 先看它长什么样
    return "你说的是：" + message

demo = gr.ChatInterface(fn=chat)
demo.launch()