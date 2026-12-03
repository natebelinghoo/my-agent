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
                "function": {
                    "name": name,
                    "description": description,
                    "parameters": parameters,
                },
            },
            "func": func,
        }
        return func

    return decorator


def get_schemas():
    """获取所有工具的schema"""
    return [t["schema"] for t in TOOLS.values()]


def _params(**props):
    """辅助函数: 所有参数都是必填的字符串"""
    return {
        "type": "object",
        "properties": {
            k: {"type": "string", "description": v} for k, v in props.items()
        },
        "required": list(props),
    }
