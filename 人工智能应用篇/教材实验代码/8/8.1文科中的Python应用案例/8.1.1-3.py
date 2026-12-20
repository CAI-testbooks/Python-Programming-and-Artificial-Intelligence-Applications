# -*- coding: utf-8 -*-
"""生成词云图。P282/PDF294，代码行 1..12。"""

from wordcloud import WordCloud
import matplotlib.pyplot as plt
from data.chapter_paths import chinese_font
from data._blocks import load_block

load_poems = load_block("8.1.1-1").load_poems
segment_and_count = load_block("8.1.1-2").segment_and_count


# 生成词云图
def generate_wordcloud(word_counts):
    # 指定支持中文的字体路径
    font_path = chinese_font()

    wordcloud = WordCloud(
        font_path=font_path, width=800, height=400, background_color="white"
    ).generate_from_frequencies(word_counts)
    plt.figure(figsize=(10, 5))
    plt.imshow(wordcloud, interpolation="bilinear")
    plt.axis("off")
    plt.show()


if __name__ == "__main__":
    generate_wordcloud(segment_and_count(load_poems()))
