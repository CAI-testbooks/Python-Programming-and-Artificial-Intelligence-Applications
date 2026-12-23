# -*- coding: utf-8 -*-
"""创建网络与随机布局。P287/PDF299，代码行 1..7。"""

import matplotlib.pyplot as plt
import networkx as nx
from data._blocks import load_block

load_facebook = load_block("8.1.2-1").load_facebook

PLOT_OPTIONS = {"node_size": 10, "with_labels": False, "width": 0.15}


def load_graph():
    facebook = load_facebook()
    return nx.from_pandas_edgelist(facebook, "start_node", "end_node")


def draw_random(G):
    fig, ax = plt.subplots(figsize=(15, 9))
    ax.axis("off")
    nx.draw_networkx(G, pos=nx.random_layout(G, seed=1721), ax=ax, **PLOT_OPTIONS)


if __name__ == "__main__":
    draw_random(load_graph())
    plt.show()
