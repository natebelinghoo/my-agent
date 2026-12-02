def _tool(name, desc, props):
    return {
        "type": "function",
        "function": {
            "name": name,
            "description": desc,
            "parameters": {
                "type": "object",
                "properties": {
                    k: {"type": "string", "description": v} for k, v in props.items()
                },
                "required": list(props),
            },
        },
    }


TOOLS = [
    _tool("read_files", "读取文件内容", {"path": "文件路径"}),
    _tool("write_files", "写入文件内容", {"path": "文件路径", "content": "文件内容"}),
    _tool("run_shell", "执行shell命令", {"command": "shell命令"}),
]
