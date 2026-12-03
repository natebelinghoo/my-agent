import subprocess

from tool.tools import tool, _params


@tool(
    "run_shell",
    "在当前目录执行一条 shell 命令，返回退出码、标准输出和错误输出",
    _params(command="要执行的命令"),
)
def run_shell(command):
    p = subprocess.run(command, shell=True, capture_output=True, text=True, timeout=30)
    return f"[exit {p.returncode}]\n{p.stdout}\n{p.stderr}"
