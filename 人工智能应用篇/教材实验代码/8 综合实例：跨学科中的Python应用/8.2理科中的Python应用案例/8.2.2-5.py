# -*- coding: utf-8 -*-
"""提取保守位点。P309–P310/PDF321–PDF322，代码行 1..19。"""

from collections import Counter
from Bio import AlignIO
from data.sequence_paths import require_data


def consensus_and_conserved(alignment, threshold=0.7):
    consensus = []
    conserved = []
    for col in range(alignment.get_alignment_length()):
        column = alignment[:, col]
        counts = Counter(base for base in column if base not in "-.")
        if not counts:
            consensus.append("X")
            continue
        top = counts.most_common()
        base, count = top[0]
        unique = len(top) == 1 or count > top[1][1]
        consensus.append(base if unique and count / sum(counts.values()) >= threshold else "X")
        if count == len(alignment):
            conserved.append((col, base))
    return "".join(consensus), conserved


if __name__ == "__main__":
    alignment = AlignIO.read(require_data("opuntia.aln"), "clustal")
    print(alignment)
    consensus, conserved = consensus_and_conserved(alignment)
    print(f"Consensus Sequence: {consensus}")
    for col, base in conserved:
        print(f"Conserved column at position {col}: {base}")
