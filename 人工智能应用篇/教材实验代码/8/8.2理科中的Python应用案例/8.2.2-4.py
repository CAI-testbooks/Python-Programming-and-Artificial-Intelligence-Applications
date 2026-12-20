# -*- coding: utf-8 -*-
"""ClustalW多序列比对。P308–P309/PDF320–PDF321，代码行 1..12。"""

import os
import shutil
import subprocess

from Bio import AlignIO
from data.sequence_paths import DATA, require_data


def align_opuntia():
    executable = (
        os.environ.get("CLUSTALW_EXE") or shutil.which("clustalw2") or shutil.which("clustalw")
    )
    if not executable:
        raise FileNotFoundError(
            "缺少 ClustalW。请将 clustalw 或 clustalw2 加入 PATH，"
            "或设置 CLUSTALW_EXE 为可执行文件的完整路径。"
        )
    source = require_data("opuntia.fasta")
    output = DATA / "opuntia.aln"
    subprocess.run(
        [
            executable,
            f"-INFILE={source.name}",
            "-TYPE=DNA",
            f"-OUTFILE={output.name}",
            "-OUTPUT=CLUSTAL",
        ],
        cwd=DATA,
        check=True,
    )
    return AlignIO.read(output, "clustal")


if __name__ == "__main__":
    alignment = align_opuntia()
    print(alignment)
