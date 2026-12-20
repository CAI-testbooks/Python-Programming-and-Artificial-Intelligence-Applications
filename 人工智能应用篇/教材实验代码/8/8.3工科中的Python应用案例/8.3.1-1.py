# -*- coding: utf-8 -*-
"""安装abqpy。P322/PDF334，代码行 1..1。"""

import argparse
import subprocess
import sys

DESCRIPTION = "安装教材指定的 abqpy 2022 系列。"
parser = argparse.ArgumentParser(description=DESCRIPTION)

parser.add_argument("--run", action="store_true", help="执行教材终端命令")
args = parser.parse_args()
command = [sys.executable, "-m", "pip", "install", "-U", "abqpy==2022.*"]
print(subprocess.list2cmdline(command))
if args.run:
    subprocess.run(command, check=True)
