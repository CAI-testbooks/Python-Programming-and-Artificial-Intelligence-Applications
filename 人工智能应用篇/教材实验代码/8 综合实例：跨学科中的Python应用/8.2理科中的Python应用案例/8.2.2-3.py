# -*- coding: utf-8 -*-
"""读取多条序列。P308/PDF320，代码行 1..5。"""

from Bio import SeqIO
from data.sequence_paths import require_data

# 读取DNA 序列
sequences = SeqIO.parse(require_data("DNA_sequences.gb"), "genbank")
# 打印每个序列的ID 和长度
for seq in sequences:
    print(f"ID: {seq.id}, Length: {len(seq.seq)}")
