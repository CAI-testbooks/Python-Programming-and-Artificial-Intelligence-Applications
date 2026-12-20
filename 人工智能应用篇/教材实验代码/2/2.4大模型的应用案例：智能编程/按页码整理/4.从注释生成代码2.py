# 创建一个函数，用于统计文本中每个单词出现的次数

def count_word_frequency(text):
    from collections import Counter
    words = text.split()
    return Counter(words)
