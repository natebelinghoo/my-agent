from pathlib import Path
from tool.tools import tool, _params


@tool(
    "list_dir", "列出某个目录下的文件和子目录。", _params(path="目录路径，当前目录写 .")
)
def list_dir(path):
    p = Path(path)
    return (
        "\n".join(sorted(x.name + ("/" if x.is_dir() else "") for x in p.iterdir()))
        or "(空目录)"
    )
