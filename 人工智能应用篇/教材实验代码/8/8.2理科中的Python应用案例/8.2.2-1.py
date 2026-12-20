# -*- coding: utf-8 -*-
"""安装Biopython。P306/PDF318，代码行 1..1。"""

import argparse
import subprocess
import sys

DESCRIPTION = "在当前 Python 环境中安装 Biopython。"
parser = argparse.ArgumentParser(description=DESCRIPTION)

parser.add_argument("--run", action="store_true", help="执行教材终端命令")
args = parser.parse_args()
command = [sys.executable, "-m", "pip", "install", "biopython"]
print(subprocess.list2cmdline(command))
if args.run:
    subprocess.run(command, check=True)
