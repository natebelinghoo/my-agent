from pathlib import Path
from tool.tools import tool, _params


@tool("read_file", "读取文件内容", _params(path="文件路径"))
def read_file(path) -> str:
    return Path(path).read_text(encoding="utf-8")


@tool(
    "write_file",
    "把内容写入文件，已存在则覆盖，目录不存在会自动创建",
    _params(path="文件路径", content="文件内容"),
)
def write_file(path, content):
    p = Path(path)
    p.parent.mkdir(parents=True, exist_ok=True)
    p.write_text(content, encoding="utf-8")
    return f"文件{path}写入成功({len(content)}字符)"
