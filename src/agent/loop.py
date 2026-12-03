# loop.py
import json
import os

from dotenv import load_dotenv
from openai import OpenAI

from tool.tools import execute, get_schemas

load_dotenv()

client = OpenAI(
    api_key=os.getenv("OPENAI_API_KEY"),
    base_url=os.getenv("OPENAI_BASE_URL")
)
model = os.getenv("OPENAI_MODEL")
MAX_STEPS = 20


SYSTEM_PROMPT = ("你是一个能使用工具的助手, 在用户当前目录下完成任务"
                "必要时调用工具, 完成后用简洁的语言汇报结果")

def run(user_input, messages) -> None:
    messages.append({"role": "user", "content": user_input})

    for _ in range(MAX_STEPS):
        resp = client.chat.completions.create(
            model=model, messages=messages, tools=get_schemas()
        )
        msg = resp.choices[0].message
        messages.append(msg.model_dump(exclude_none=True))

        # 没有工具调用, 说明模型给出了最终回答
        if not msg.tool_calls:
            return msg.content or ""

        # 模型可能一轮里请求多个工具, 每个都必须回应
        for call in msg.tool_calls:
            name = call.function.name
            try:
                args = json.loads(call.function.arguments or "{}")
            except json.JSONDecodeError:
                result = "Error: 参数不是合法的 JSON"
            else:
                print(f"{name}{call.function.arguments[:80]}")
                result = execute(name, args)
            messages.append(
                {"role": "tool", "tool_call_id": call.id, "content": result}
            )

    return "(达到最大步数，已停止)"


if __name__ == "__main__":
    messages = [{"role": "system", "content": SYSTEM_PROMPT}]
    while True:
        q = input("你>").strip()
        if q in("exit", "quit"):
            break
        print("\n" + run(q, messages) + "\n")