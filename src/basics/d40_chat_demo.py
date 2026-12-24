import gradio as gr                  # 导入 gradio 库，并给它起别名 gr。

def chat(message, history):
    print("history =", history)   # 先看它长什么样
    return "你说的是：" + message

demo = gr.ChatInterface(fn=chat)            # 创建「聊天界面」对象。
demo.launch()

# ChatInterface 是 Gradio 的聊天界面封装：自动帮你画出聊天记录区、输入框、发送按钮，并管理"消息历史"。
# fn=chat 告诉它：每次用户发消息时，调用 chat(message, history) 这个函数。
# 返回的界面对象存到变量 demo（后面 launch 要用它）。
# 它内部流程：收输入 → 调 chat(message, history) → 把返回值显示成气泡 → 把「用户消息 + 助手回复」加进 history 传给下一次。

# 终端会打印 Running on local URL: http://127.0.0.1:7860，浏览器打开就能聊（你刚才的 app.py 里还有 chatbot=、title=、description=、with demo: 那些参数/扩展，是在这个基础上加的）。
# launch() 是阻塞的：程序一直运行（等请求），要停就在终端按 Ctrl+C；launch(share=True) 会额外生成一个临时公网链接（后面部署会讲）。