# -*- coding: utf-8 -*-
"""构建语义网络。P284–P285/PDF296–PDF297，代码行 1..43。"""

from collections import defaultdict
import jieba
import matplotlib.pyplot as plt
from matplotlib import font_manager
from matplotlib.font_manager import FontProperties
import networkx as nx
from data.chapter_paths import chinese_font
from data._blocks import load_block

load_poems = load_block("8.1.1-1").load_poems
segment_and_count = load_block("8.1.1-2").segment_and_count


# 构建语义网络
def build_semantic_network(poems, word_counts):
    # 获取前20 个高频词汇
    top_words = set([word for word, _ in word_counts.most_common(20)])
    # 初始化共现字典
    co_occurrence = defaultdict(lambda: defaultdict(int))

    # 对每一首诗进行处理
    for poem in poems:
        words_in_poem = set(jieba.cut(poem)) & top_words
        # 对每个诗中的词汇进行共现统计
        for word1 in words_in_poem:
            for word2 in words_in_poem:
                if word1 != word2:
                    co_occurrence[word1][word2] += 1

    # 创建图对象
    G = nx.Graph()
    G.add_nodes_from(sorted(top_words))

    # 仅添加高频词汇的节点和边
    threshold = 1
    for word1, neighbors in co_occurrence.items():
        G.add_node(word1)
        for word2, weight in neighbors.items():
            if weight >= threshold:
                G.add_edge(word1, word2, weight=weight)

    return G


def plot_semantic_network(G):
    font = FontProperties(fname=chinese_font())
    font_manager.fontManager.addfont(font.get_file())
    family = font.get_name()  # 设置字体
    plt.figure(figsize=(12, 12))
    pos = nx.spring_layout(G, k=0.3, iterations=50, seed=1721)
    nx.draw_networkx_nodes(G, pos, node_size=500, node_color="skyblue", alpha=0.7)
    nx.draw_networkx_edges(G, pos, width=1.0, alpha=0.7)
    nx.draw_networkx_labels(G, pos, font_size=10, font_color="black", font_family=family)
    plt.title(" 唐诗意象语义网络", fontproperties=font)
    plt.axis("off")
    plt.show()


if __name__ == "__main__":
    poems = load_poems()
    G = build_semantic_network(poems, segment_and_count(poems))
    print(f"{G.number_of_nodes()} 个节点，{G.number_of_edges()} 条边")
    plot_semantic_network(G)
