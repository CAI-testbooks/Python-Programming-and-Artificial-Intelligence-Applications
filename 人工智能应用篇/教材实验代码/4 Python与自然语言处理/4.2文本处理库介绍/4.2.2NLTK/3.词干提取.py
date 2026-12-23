from nltk.stem import PorterStemmer  # 导入词干分析器PorterStemmer
from nltk.tokenize import word_tokenize  # 导入单词标记化函数
text = "Natural language processing is fascinating. It involves many tasks such as text classification, sentiment analysis, and more."
porter_stemmer = PorterStemmer()  # 创建词干分析器实例
words = word_tokenize(text)  # 先利用单词标记化函数将文本拆分为单词
stemmed_words = [porter_stemmer.stem(word) for word in words]
# 词干分析器实例对每个单词调用stem函数，获取该单词的词干
print(stemmed_words)
