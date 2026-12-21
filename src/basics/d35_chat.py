import os
from openai import OpenAI
from openai import AuthenticationError, APIConnectionError, APIStatusError

client = OpenAI(
    api_key=os.environ["DEEPSEEK_API_KEY"],
    base_url="https://api.deepseek.com",
)

history = []          # ← 历史列表，循环外初始化一次

while True:
    question = input("你：")
    if question in ("exit", "quit", "q", "退出", "/exit"):
        break
    if question == "/clear":
        history.clear()
        print("（已清空历史）")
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

    try:
        resp = client.chat.completions.create(
        model="deepseek-chat",
        messages=history,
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
