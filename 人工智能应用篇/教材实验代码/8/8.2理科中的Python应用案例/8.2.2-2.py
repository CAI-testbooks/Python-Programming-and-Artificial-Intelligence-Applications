# -*- coding: utf-8 -*-
"""读取单条序列。P308/PDF320，代码行 1..11。"""

from data.sequence_paths import require_data
from Bio import SeqIO

# 读取fasta 格式的DNA 序列
dag1_sequence = SeqIO.read(require_data("DAG1.fasta"), "fasta")

# 读取GenBank 格式的DNA 序列
capn3_sequence = SeqIO.read(require_data("CAPN3.gb"), "genbank")

# 打印每个序列的ID 和长度
print(f"ID: {dag1_sequence.id}, Length: {len(dag1_sequence.seq)}")
print(f"ID: {capn3_sequence.id}, Length: {len(capn3_sequence.seq)}")
