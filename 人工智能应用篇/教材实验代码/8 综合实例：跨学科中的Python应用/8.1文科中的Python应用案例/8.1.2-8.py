# -*- coding: utf-8 -*-
"""桥与标签传播社区。P291/PDF303，代码行 1..14。"""

import matplotlib.pyplot as plt
import networkx as nx
from random import Random
from data._blocks import load_block

_block_8_1_2_2 = load_block("8.1.2-2")
load_graph = _block_8_1_2_2.load_graph
PLOT_OPTIONS = _block_8_1_2_2.PLOT_OPTIONS
spring_positions = load_block("8.1.2-3").spring_positions


def draw_bridges(G, pos):
    bridges = list(nx.bridges(G))
    local_bridges = list(nx.local_bridges(G, with_span=False))
    print(f"是否有桥：{bool(bridges)}，桥：{len(bridges)}，局部桥：{len(local_bridges)}")
    plt.figure(figsize=(15, 8))
    nx.draw_networkx(G, pos=pos, **PLOT_OPTIONS)
    nx.draw_networkx_edges(G, pos, edgelist=local_bridges, width=0.5, edge_color="lawngreen")
    nx.draw_networkx_edges(G, pos, edgelist=bridges, width=0.5, edge_color="r")
    plt.axis("off")


def draw_communities(G, pos, communities):
    rng = Random(1721)
    colors = {}
    communities = list(communities)
    for community in communities:
        color = f"#{rng.randint(0, 0xFFFFFF):06X}"
        for node in community:
            colors[node] = color
    plt.figure(figsize=(15, 9))
    plt.axis("off")
    nx.draw_networkx(G, pos=pos, node_color=[colors[node] for node in G], **PLOT_OPTIONS)
    print(f"社区数量：{len(communities)}")


if __name__ == "__main__":
    G = load_graph()
    pos = spring_positions(G)
    draw_bridges(G, pos)
    print("度同配系数：", nx.degree_assortativity_coefficient(G))
    print("度 Pearson 相关系数：", nx.degree_pearson_correlation_coefficient(G))
    draw_communities(G, pos, nx.community.label_propagation_communities(G))
    plt.show()
