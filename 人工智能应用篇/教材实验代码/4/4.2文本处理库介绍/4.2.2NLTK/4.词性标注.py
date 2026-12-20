from nltk.tokenize import word_tokenize  # 导入单词标记化函数
from nltk import pos_tag  # 导入词性标注函数
text = "Natural language processing is fascinating. It involves many tasks such as text classification, sentiment analysis, and more."
words = word_tokenize(text)  # 利用单词标记化函数将文本拆分为单词
tagged_words = pos_tag(words)  # 再利用词性标注函数进行词性标注
print(tagged_words)
