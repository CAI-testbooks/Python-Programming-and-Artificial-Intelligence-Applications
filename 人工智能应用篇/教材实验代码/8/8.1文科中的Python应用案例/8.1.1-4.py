# -*- coding: utf-8 -*-
"""情感分析。P283/PDF295，代码行 1..18。"""

from snownlp import SnowNLP
import matplotlib.pyplot as plt
from matplotlib.font_manager import FontProperties
from data.chapter_paths import chinese_font
from data._blocks import load_block

load_poems = load_block("8.1.1-1").load_poems


# 情感分析
def sentiment_analysis(poems):
    sentiment_scores = []
    for poem in poems:
        s = SnowNLP(poem)
        sentiment_scores.append(s.sentiments)  # 情感得分范围在0~1 之间

    return sentiment_scores


def plot_sentiment_distribution(sentiment_scores):
    font = FontProperties(fname=chinese_font())
    plt.hist(sentiment_scores, bins=20, color="skyblue", edgecolor="black")
    plt.title(" 唐诗情感得分分布", fontproperties=font)  # 设置中文字体
    plt.xlabel(" 情感得分", fontproperties=font)
    plt.ylabel(" 频率", fontproperties=font)
    plt.show()


if __name__ == "__main__":
    sentiment_scores = sentiment_analysis(load_poems())
    print(f"已评分 {len(sentiment_scores)} 首")
    plot_sentiment_distribution(sentiment_scores)
