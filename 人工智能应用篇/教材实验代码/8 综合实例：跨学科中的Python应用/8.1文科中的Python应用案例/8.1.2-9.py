# -*- coding: utf-8 -*-
"""流体社区检测。P292/PDF304，代码行 1..2。"""

import networkx as nx
import matplotlib.pyplot as plt
from data._blocks import load_block

load_graph = load_block("8.1.2-2").load_graph
spring_positions = load_block("8.1.2-3").spring_positions
draw_communities = load_block("8.1.2-8").draw_communities


if __name__ == "__main__":
    G = load_graph()
    communities = nx.community.asyn_fluidc(G, 8, seed=0)
    draw_communities(G, spring_positions(G), communities)
    plt.show()
