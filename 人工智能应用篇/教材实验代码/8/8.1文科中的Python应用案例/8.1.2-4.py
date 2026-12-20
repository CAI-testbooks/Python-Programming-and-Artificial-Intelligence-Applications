# -*- coding: utf-8 -*-
"""图的基本统计。P288/PDF300，代码行 1..26。"""

import networkx as nx
import numpy as np
from data._blocks import load_block

load_graph = load_block("8.1.2-2").load_graph


def describe_graph(G, source=0, target=42):
    print("节点数量：", G.number_of_nodes())
    print("连边数量：", G.number_of_edges())
    print("平均度：", np.mean([d for _, d in G.degree()]))
    print(f"{source} 到 {target} 的最短路径长度：", nx.shortest_path_length(G, source, target))
    print("直径：", nx.diameter(G, usebounds=True))
    print("平均最短路径长度（排除自身）：", nx.average_shortest_path_length(G))


if __name__ == "__main__":
    describe_graph(load_graph())
