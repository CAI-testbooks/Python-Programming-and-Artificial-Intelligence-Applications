# -*- coding: utf-8 -*-
"""绘制引导树。P310/PDF322，代码行 1..5。"""

from data.sequence_paths import require_data
from Bio import Phylo

# 读取并绘制进化树
tree = Phylo.read(require_data("opuntia.dnd"), "newick")
Phylo.draw(tree)
