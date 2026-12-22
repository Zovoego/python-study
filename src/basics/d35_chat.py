import os
from openai import OpenAI
from openai import AuthenticationError, APIConnectionError, APIStatusError

client = OpenAI(
    api_key=os.environ["DEEPSEEK_API_KEY"],
    base_url="https://api.deepseek.com",
)

history = []          # ← 历史列表，循环外初始化一次
role_prompt = ""   # 当前角色，空 = 默认助手

while True:
    question = input("你：")
    if question in ("exit", "quit", "q", "退出", "/exit"):
        break

    if question == "/clear":
        history.clear()
        print("（已清空历史）")
        continue

    if question == "/summary":
        if not history:
            print("（还没有对话可总结）")
            continue
        msgs = [
            {"role": "system", "content": "你是对话总结助手。把下面的对话总结成 3-5 条要点，每条不超过一句话。"},
        ] + history + [
            {"role": "user", "content": "请总结上面的对话。"},
        ]
        resp = client.chat.completions.create(model="deepseek-chat", messages=msgs)
        print("摘要：", resp.choices[0].message.content)
        continue

    if question == "/translate" or question.startswith("/translate "):                # question.startswith("/translate ") 是字符串方法 .startswith() 的调用：检查 question 是否以 "/translate " 开头，返回 True 或 False， 如果只判断到 "/translate"，那么 /translates、/translateXYZ 之类也会命中——因为它们也是以 /translate 开头， startswith("命令 ") 表示「以命令+空格开头」——命令后面必须有东西；单独命令用 == 兜住。
        text = question[len("/translate"):].strip()
        if not text:
            print("用法：/translate 要翻译的文字")
            continue
        msgs = [
            {"role": "system", "content": "你是翻译助手。把用户输入翻译成英文，只输出译文，不要解释。"},
            {"role": "user", "content": text},
        ]
        resp = client.chat.completions.create(model="deepseek-chat", messages=msgs)
        print("译文：", resp.choices[0].message.content)
        continue

    if question == "/role" or question.startswith("/role "):
        role = question[len("/role"):].strip()
        if role in ("默认", "reset", "默认助手"):
            role_prompt = ""
            print("（已恢复默认助手）")
            continue
        if not role:
            print("用法：/role 你希望的角色，例如：/role 你是一个历史老师（或 /role 默认 恢复默认）")
            continue
        role_prompt = role
        print("（已切换角色：", role_prompt, "）")
        continue

    history.append({"role": "user", "content": question})
    # resp = client.chat.completions.create(
    #     model="deepseek-chat",
    #     messages=history,          # ← 完整历史
    # )
    # try:
#         resp = client.chat.completions.create(
#             model="deepseek-chat",
#             messages=history,
#             )
#     except Exception as e:
#         print("异常类型：", type(e).__name__)
# # type(e) → 拿到 e 的类（比如 AuthenticationError 这个类）
# # .__name__ → 类的名字字符串（"AuthenticationError"）
# # print(a, b) → 多个参数用空格连起来打印
# # 所以输出是：异常类型： AuthenticationError——你看到的那个结果。

#         print("status_code：", getattr(e, "status_code", None))
# # getattr(对象, "属性名", 默认值) = 安全地取属性：
# # 有 status_code 这个属性 → 返回它的值（AuthenticationError 有 → 401）
# # 没有这个属性 → 不报错，返回你给的默认值 None（APIConnectionError 没有 status_code → None）
# # 为什么不用 e.status_code？因为 APIConnectionError 根本没这个属性，直接写 e.status_code 会抛 AttributeError——用 getattr(..., None) 就不会。
#         print("消息：", str(e)[:200])
# # str(e) → 把异常对象转成人可以读的文字（就是那句 Error code: 401 - Authentication Fails, ...）
# # [:200] → 只取前 200 个字符，防止某些报错超长刷屏
#         continue
# # 这是 while True: 循环里的跳过本轮：回到循环开头，重新 input("你：")，等你下一条输入。
# # 没有它的话，except 块执行完，程序会继续往下走（去执行 answer = resp... 那几行）——但 resp 根本没赋值 → NameError。所以出错后必须 continue 回到循环开头。

    msgs = ([{"role": "system", "content": role_prompt}] if role_prompt else []) + history
    try:
        resp = client.chat.completions.create(
            model="deepseek-chat",
            messages=msgs,
        )
    except AuthenticationError:
        print("❌ Key 无效或已删除，检查环境变量 DEEPSEEK_API_KEY")
        history.pop()            # 把刚才那条 user 消息撤掉，别污染历史
        continue
    except APIConnectionError:
        print("❌ 网络连不上或超时，检查网络后重试")
        history.pop()
        continue
    except APIStatusError as e:
        if e.status_code == 402:
            print("❌ 账户余额不足，去平台充值")
        else:
            print("❌ 接口返回错误：", e.status_code, str(e)[:120])
        history.pop()
        continue
    except Exception as e:
        print("❌ 其他错误：", type(e).__name__, str(e)[:120])
        history.pop()
        continue

    answer = resp.choices[0].message.content
    print("AI：", answer)
    history.append({"role": "assistant", "content": answer})
