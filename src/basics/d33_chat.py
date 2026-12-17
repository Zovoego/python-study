import os                                                                # import os —— 导入 os 模块，为了调 os.environ（读环境变量）。没有它，你读不到 DEEPSEEK_API_KEY
from openai import OpenAI                                                # from openai import OpenAI —— 从 openai 包里导入 OpenAI 这个类。它是 SDK 的入口，下一步要实例化


client = OpenAI(                                                         # client = OpenAI(...) —— 造出「电话机」：知道打给谁（base_url）、报什么身份（api_key）。后面所有请求都走它
    api_key=os.environ["DEEPSEEK_API_KEY"],                              # api_key=os.environ["DEEPSEEK_API_KEY"] —— 从环境变量里取 Key, os.environ 是一个"环境变量字典"；["DEEPSEEK_API_KEY"] 取键值，取不到会 KeyError, 这样代码里不出现 sk-——Key 不进代码、不进 git
    base_url="https://api.deepseek.com",                                 # base_url="https://api.deepseek.com" —— 换服务器地址。openai SDK 默认打 OpenAI 的服务器；DeepSeek 兼容 OpenAI 的接口格式，所以把地址一换、Key 一换就能调 DeepSeek
)
resp = client.chat.completions.create(                                   # client.chat.completions.create(...) —— 发请求并等回复，结果存进 resp, client.chat → 聊天类接口, .completions → "补全"（模型接着你的话往下说）, .create(...) → 真正发出去
    model="deepseek-chat",                                               # model="deepseek-chat" —— 指定模型（DeepSeek 的对话模型；我这边实际返回的 model 是 deepseek-flash 别名）
    messages=[{"role": "user", "content":"用一句话介绍自己"}],             # messages=[...] —— 对话列表，每条是 {"role": ..., "content": ...}：, role: user（用户说的）/ assistant（模型说的）/ system（人设、规则）, content: 文字内容 这里只有一条"用户说：用一句话介绍你自己"
)
print(resp.choices[0].message.content)                                   # 取回复文字——resp 是个嵌套对象, 所以 resp.choices[0].message.content 就是「第一个候选 · 消息 · 文字」。print 出来

# resp
# ├─ choices            ← 候选回答列表（可能 1 个或多个）
# │   └─ [0]            ← 第一个候选
# │       └─ message    ← 消息对象
# │           ├─ role   = "assistant"
# │           └─ content = "你好！我是DeepSeek……"   ← 要的文字
# ├─ model
# └─ usage              ← token 用量（prompt/completion/total）