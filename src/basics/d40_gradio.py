import gradio as gr

def reverse_string(strs):
    return strs[::-1]

demo = gr.Interface(fn=reverse_string, inputs="text", outputs="text", title="input", description="output")
demo.launch()