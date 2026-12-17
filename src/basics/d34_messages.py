import os
from openai import OpenAI

client = OpenAI(
    api_key=os.environ["DEEPSEEK_API_KEY"],
    base_url="https://api.deepseek.com",
)

# resp = client.chat.completions.create(
#     model="deepseek-chat",
#     messages = [
#     {"role": "system", "content": "你是一个严格的 Python 老师，回答必须控制在两句话内。"},
#     {"role": "user", "content": "什么是列表推导式？"},
# ]
#     # messages=[{"role": "user", "content":"什么是列表推导式？"}],
# )
# print(resp.choices[0].message.content)

# for t in (0, 1):
#     print(f"=== temperature={t} ===")
#     for i in range(3):
#         resp = client.chat.completions.create(
#             model="deepseek-chat",
#             messages=[{"role": "user", "content": "用一句话形容秋天"}],
#             temperature=t,
#         )
#         print(resp.choices[0].message.content)

# temperature 控制什么？
# 控制「采样随机性」——模型每次选下一个词时的「冒险程度」。
# 模型每一步产出的是「下一个词的概率分布」：高概率词 = 最可能，低概率词 = 冷门。
# temperature 高 → 分布被「压平」：冷门词也有机会被选中 → 表达更多样、更意外。
# temperature 低 → 分布更「尖」：几乎总分给最高概率的词 → 稳、可复现。
# 所以：0 = 尽量挑最稳的词（但服务端浮点/并行仍可能有细微差别）；1 = 默认的自然随机；更高会更发散。
# 怎么选：

#             场景                                         建议 temperature
# 写代码、JSON、事实问答、格式固定	                             0–0.3
#       日常问答、一般写作	                                0.8–1.2（默认 1）
#    起名、头脑风暴、创意文案	                                1.2–1.5

# 对应 xlsx 的「0 和 1 各跑一次，对比差别」——结论：0 更稳更一致，1 更多样；同题多跑几次看相似度。

# for mt in (20, 50, 200):
#     resp = client.chat.completions.create(
#         model="deepseek-chat",
#         messages=[{"role": "user", "content": "用一段话介绍一下杭州"}],
#         max_tokens=mt,
#     )
#     print(f"=== max_tokens={mt} finish={resp.choices[0].finish_reason} ===")
#     print(resp.choices[0].message.content)

# max_tokens 的单位是 token，不是「字符」。
# token 是模型眼睛里的「词块」：中文大致 1 个汉字 ≈ 1 token 上下，英文一个词 ≈ 1 个 token 多，符号/数字/换行也各算。
# 所以「20 tokens」不是「20 个汉字」的硬规则，只是中文里碰巧接近。真实用量看 usage 里的 prompt_tokens / completion_tokens / total_tokens

# finish_reason 的值：

# 值	                                 意思	                                           怎么处理
# stop	                       模型自己说完了（或碰到停止词）	                               正常
# length	                    碰到 max_tokens 被截断	                            不够就调大 / 检查是否要重试
# content_filter	                 被内容安全拦了	                                         换说法
# tool_calls	                     要调工具（以后学）	                                        —
# 经验：生产代码里看到 finish_reason == "length" 要警惕——回复是半截的。今天你亲眼看到了 length 就是「被截断」的信号。

# max_tokens 的用途：控成本（少花 token）、控长度、固定输出预算；配合 system 里的「两句话内」一起用更稳。

# stream=True 流式输出
stream = client.chat.completions.create(
    model="deepseek-chat",
    messages=[{"role": "user", "content": "用一段话介绍一下杭州"}],
    stream=True,
)
for chunk in stream:
    piece = chunk.choices[0].delta.content
    if piece:
        print(piece, end="", flush=True)
print(repr(chunk))

# stream 和 resp 的区别
#                              resp（非流式）	                             stream（流式）
# 拿到的对象	       ChatCompletion（一次给完整回复）	       迭代器，for chunk in stream 逐块拿 ChatCompletionChunk
#  取文字	           resp.choices[0].message.content	          chunk.choices[0].delta.content（每块一点点）
#  等多久	                  全部生成完才返回	                      生成一块、返回一块（所以「边想边说」）
#  用法	                            简单	                          要自己拼/自己 print(..., end="")
# for chunk in stream: 就是「把流式返回的每一块依次取出来」。

# chunk 里每次给多少字？
# 不一定——每个 chunk 的 delta.content 是「这一块新增的几个字」（通常 1–3 个字，取决于服务端怎么切）。你贴的最后一块 delta.content=''（空，只剩 finish_reason='stop' 和 usage）。

# 可以这样验证（把 print(repr(chunk)) 挪进循环）：
# texts = []
# for chunk in stream:
#     piece = chunk.choices[0].delta.content
#     if piece:
#         texts.append(piece)
#         print(piece, end="", flush=True)
# print()
# print("块数:", len(texts))
# print("拼起来:", "".join(texts))     # 应该等于完整回复

# delta 和 message 的区别（核心）
# 非流式：message = 完整回复——模型说完了才给你。
# 流式：delta = 增量——每块只给「新说的那几个字」。
# 关系：把每块的 delta.content 拼起来 = 完整的 message.content。
# 一句话：message 是「成品」，delta 是「零件」；流式就是让你看「零件一个个拼成成品」的过程。