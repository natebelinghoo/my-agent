import subprocess


def run_shell(command: str) -> str:
    if input(f"\n[需要确认]是否执行命令: {command} (y/n): ").strip().lower() != "y":
        return "用户取消执行"
    try:
        p = subprocess.run(
            command, shell=True, capture_output=True, text=True, timeout=60
        )
    except subprocess.TimeoutExpired:
        return "命令执行超时(60s)"
    return (p.stdout or p.stderr)[-4000:] or "无输出"
