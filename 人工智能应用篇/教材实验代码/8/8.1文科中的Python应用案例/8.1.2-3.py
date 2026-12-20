# -*- coding: utf-8 -*-
"""弹簧布局。P287/PDF299，代码行 1..4。"""

import matplotlib.pyplot as plt
import networkx as nx
from data._blocks import load_block

_block_8_1_2_2 = load_block("8.1.2-2")
load_graph = _block_8_1_2_2.load_graph
PLOT_OPTIONS = _block_8_1_2_2.PLOT_OPTIONS


def spring_positions(G):
    return nx.spring_layout(G, iterations=15, seed=1721)


def draw_spring(G):
    pos = spring_positions(G)
    fig, ax = plt.subplots(figsize=(15, 9))
    ax.axis("off")
    nx.draw_networkx(G, pos=pos, ax=ax, **PLOT_OPTIONS)


if __name__ == "__main__":
    draw_spring(load_graph())
    plt.show()
