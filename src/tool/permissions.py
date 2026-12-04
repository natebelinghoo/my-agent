# permissions.py
import os
import re
import sys
from dataclasses import dataclass
from enum import Enum
from pathlib import Path
from textwrap import indent

# Agent 只允许碰这个目录 默认是启动时的当前目录
WORKSPACE = Path(os.environ.get("NAMI_WORKSPACE", os.getcwd())).resolve()

class Risk(Enum):
    SAFE = "safe"        # 只读: 直接放行
    CONFIRM = "confirm"  # 有副作用: 问人
    DENY = "deny"        # 永远不允许

# 工具风险登记表 没登记的工具一律按 CONFIRM 处理
TOOL_RISK = {
    "list_dir": Risk.SAFE,
    "read_file": Risk.SAFE,
    "write_file": Risk.CONFIRM,
    "run_shell": Risk.CONFIRM,
    "fetch_url": Risk.CONFIRM
}

REMEMBERABLE={"write_file"}

SHELL_DENY_PATTERNS=[
    r"\brm\s+(-[a-zA-Z]*[rf][a-zA-Z]*\s+)+(/|~|\*)",  # rm -rf / ~ *
    r"\bsudo\b",
    r"\bmkfs\b",
    r"\bdd\s+if=",
    r":\(\)\s*\{",                                    # fork bomb
    r"(curl|wget)\b.*\|\s*(sh|bash)\b",               # curl ... | sh
    r">\s*/dev/sd",
]

def resolve_in_workspace()->Path|None:
    