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
    
}