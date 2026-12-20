# -*- coding: utf-8 -*-
"""通过Abaqus启动。P322/PDF334，代码行 1..1。"""

import argparse
import os
import shutil
from pathlib import Path
import subprocess
import sys

DESCRIPTION = "通过 Abaqus/CAE 启动脚本。"
parser = argparse.ArgumentParser(description=DESCRIPTION)
parser.add_argument(
    "script", nargs="?", default=str(Path(__file__).resolve().with_name("8.3.1-15.py"))
)

parser.add_argument("--run", action="store_true", help="执行教材终端命令")
args = parser.parse_args()
command = ["abaqus", "cae", f"script={args.script}"]
print(subprocess.list2cmdline(command))
if args.run:
    abaqus = os.environ.get("ABAQUS_BAT_PATH") or shutil.which("abaqus")
    if not abaqus or not Path(abaqus).is_file():
        raise FileNotFoundError(
            "找不到 Abaqus 启动程序，请安装 Abaqus/CAE 并配置 PATH 或 ABAQUS_BAT_PATH。"
        )
    command[0] = abaqus
    subprocess.run(command, check=True)
