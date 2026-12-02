import os
import sys

from openai import OpenAI


def run(task: str) -> None:
    messages = [
        {"role": "system", "content": SYSTEM_PROMPT},
        {"role": "user", "content": task},
    ]
    for step in range(1, MAX_STEPS + 1):
        resp = client.chat.completions.create(
            model=OPENAI_MODEL, messages=messages, tool=TOOLS
        )
        msg = resp.choices[0].message
        messages.append(msg.model_dump(exclude_none=True))

        # if the message is a tool call, execute the tool
        if not msg.tool_calls:
            print(f"\n[完成，共 {step} 步]\n{msg.content}")
            return

        for call in msg.tool_calls:
            name = call.name
            print(f"[第 {step} 步] {name}({call.function.arguments[:80]})")
            try:
                args = json.loads(call.function.arguments)
                result = TOOL_FUNCS[name](**args)
            except Exception as e:
                result = f"工具执行出错：{type(e).__name__}: {e}"

            messages.append(
                {"role": "tool", "tool_call_id": call.id, "content": result}
            )

    print(f"\n[达到 {MAX_STEPS} 步上限，已停止]")
