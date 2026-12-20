# -*- coding: utf-8 -*-
"""最短路径分布。P289/PDF301，代码行 1..20。"""

import networkx as nx
import numpy as np
import matplotlib.pyplot as plt
from data._blocks import load_block

load_graph = load_block("8.1.2-2").load_graph


def draw_path_lengths(G):
    # 我们知道最短路径的最大长度（直径）
    # 创建一个数组用于存储从0 到（包括）直径的值
    path_lengths = np.zeros(len(G), dtype=np.int64)

    # 将频率分布表示为百分比（忽略路径长度为0 的情况）
    for _, pls in nx.all_pairs_shortest_path_length(G):
        pl, cnts = np.unique(list(pls.values()), return_counts=True)
        path_lengths[pl] += cnts

    diameter = int(np.flatnonzero(path_lengths)[-1])
    path_lengths = path_lengths[: diameter + 1]

    # 绘制频率分布图（忽略路径长度为0 的情况），以百分比表示
    freq_percent = 100 * path_lengths[1:] / path_lengths[1:].sum()

    # Plot the frequency distribution (ignoring path lengths of 0) as a percentage
    fig, ax = plt.subplots(figsize=(15, 8))
    ax.bar(np.arange(1, diameter + 1), height=freq_percent)
    ax.set_title("Distribution of shortest path length in G", fontdict={"size": 35}, loc="center")
    ax.set_xlabel("Shortest Path Length", fontdict={"size": 22})
    ax.set_ylabel("Frequency (%)", fontdict={"size": 22})


if __name__ == "__main__":
    draw_path_lengths(load_graph())
    plt.show()
