# -*- coding: utf-8 -*-
"""度中心性节点图。P290/PDF302，代码行 1..4。"""

import networkx as nx
import matplotlib.pyplot as plt
from data._blocks import load_block

load_graph = load_block("8.1.2-2").load_graph
spring_positions = load_block("8.1.2-3").spring_positions


def draw_centrality_map(G, pos):
    degree_centrality = nx.degree_centrality(G)
    node_size = [v * 1000 for v in (degree_centrality[node] for node in G)]
    plt.figure(figsize=(15, 8))
    nx.draw_networkx(G, pos=pos, node_size=node_size, with_labels=False, width=0.15)
    plt.axis("off")


if __name__ == "__main__":
    G = load_graph()
    draw_centrality_map(G, spring_positions(G))
    plt.show()
