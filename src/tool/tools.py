import subprocess
import urllib.request
from pathlib import Path

MAX_OUTPUT = 8000
TOOLS = {}

def tool(name, description, parameters):
    """装饰器: 把函数注册为工具"""
    def decorator(func):
        TOOLS[name] = {
            "schema": {
                "type": "function",
                "function":{
                    "name": name,
                    "description": description,
                    "parameters": parameters,
                }
            },
            "func": func,
        }
        return func
    return decorator


def execute(name, args):
    """执行工具: 永远返回字符串，永远不抛异常"""
    if name not in TOOLS:
        return f"Error: 不存在工具'{name}'，可用的工具: {', '.join(TOOLS)}"
    try:
        result = str(TOOLS[name]["func"](**args))
    except Exception as e:  # noqa: BLE001
        return f"Error: {type(e).__name__}: {e}"
    if len(result) > MAX_OUTPUT:
        return result[:MAX_OUTPUT] + f"\n...(已截断，共 {len(result)} 字符)"
    return result

def get_schemas():
    """获取所有工具的schema"""
    return [t["schema"] for t in TOOLS.values()]


def _params(**props):
    """辅助函数: 所有参数都是必填的字符串"""
    return {
        "type": "object",
        "properties": {k:{"type": "string", "description": v} for k, v in props.items()},
        "required": list(props)
    }