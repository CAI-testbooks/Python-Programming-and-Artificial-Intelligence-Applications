# -*- coding: utf-8 -*-
"""分词与词频统计。P281–P282/PDF293–PDF294，代码行 1..15。"""

import jieba
from collections import Counter
from data._blocks import load_block

load_poems = load_block("8.1.1-1").load_poems


# 分词与词频统计
def segment_and_count(poems):
    words = []
    for poem in poems:
        words.extend(jieba.cut(poem))

    # 过滤单字词和无意义的词语
    meaningful_words = [
        word for word in words if len(word) > 1 and word not in ["的", "了", "在", "是", "和", "与"]
    ]

    word_counts = Counter(meaningful_words)

    return word_counts


if __name__ == "__main__":
    word_counts = segment_and_count(load_poems())
    print("词频统计结果：", word_counts.most_common(20))
