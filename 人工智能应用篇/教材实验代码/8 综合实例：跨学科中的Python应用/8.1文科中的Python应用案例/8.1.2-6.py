# -*- coding: utf-8 -*-
"""度中心性直方图。P290/PDF302，代码行 1..11。"""

import networkx as nx
import matplotlib.pyplot as plt
from data._blocks import load_block

load_graph = load_block("8.1.2-2").load_graph


def draw_centrality_histogram(G):
    degree_centrality = nx.centrality.degree_centrality(G)
    print(sorted(degree_centrality.items(), key=lambda item: item[1], reverse=True)[:8])

    print(sorted(G.degree, key=lambda item: item[1], reverse=True)[:8])

    plt.figure(figsize=(15, 8))
    plt.hist(list(degree_centrality.values()), bins=25)
    plt.xticks(ticks=[0, 0.025, 0.05, 0.1, 0.15, 0.2])  # set the x axis ticks
    plt.title("Degree Centrality Histogram ", fontdict={"size": 35}, loc="center")
    plt.xlabel("Degree Centrality", fontdict={"size": 20})
    plt.ylabel("Counts", fontdict={"size": 20})


if __name__ == "__main__":
    draw_centrality_histogram(load_graph())
    plt.show()
