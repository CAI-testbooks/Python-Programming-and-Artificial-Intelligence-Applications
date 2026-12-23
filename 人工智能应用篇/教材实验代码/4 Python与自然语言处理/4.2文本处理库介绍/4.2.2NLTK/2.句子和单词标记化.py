from nltk.tokenize import sent_tokenize, word_tokenize  # 导入句子和单词标记化函数
text = "Natural language processing is fascinating. It involves many tasks such as text classification, sentiment analysis, and more."
sentences = sent_tokenize(text)  # 句子标记化函数
print(sentences)
words = word_tokenize(text)  # 单词标记化函数
print(words)