text_corpus = ["Natural language processing is fascinating .", "It involves many tasks such as text classification , sentiment analysis, and more ."]
stop_list = set('is it and for the . ,'.split(' '))  # 创建停用词表，也可直接导入已经整理好的停用词表
# 1.将语料库中的文档进行转小写操作，并且以空格分割，同时过滤掉所设置的停用词和符号
texts = [[word for word in document.lower().split() if word not in stop_list] for document in text_corpus]
# 2.此外，得到的词汇列表还需要有ID，故可使用gensim.corpora.Dictionary类，这个类可以定义一个词表，词表中包含所有的单词
from gensim import corpora
dictionary = corpora.Dictionary(texts)
print(dictionary.token2id)  # 可查看字典中每个单词的ID
# 3.使用词袋模型——doc2bow函数将语料库进行向量化表示
bow_corpus = [dictionary.doc2bow(text) for text in texts]
print('bow_corpus: ', bow_corpus)
# 4.引入新的文档，输出该文档在上述字典下的向量化表示
new_text = "Learning natural language processing is interesting"
new_bow = dictionary.doc2bow(new_text.lower().split())
print('new_bow: ', new_bow)

"""
字典中的词语及其ID：
{'fascinating': 0, 'language': 1, 'natural': 2, 'processing': 3, 'analysis,': 4, 'as': 5, 'classification': 6, 'involves': 7, 'many': 8, 'more': 9, 'sentiment': 10, 'such': 11, 'tasks': 12, 'text': 13}
语料库中每个文档的向量表示——bow_corpus:
[[(0, 1), (1, 1), (2, 1), (3, 1)], [(4, 1), (5, 1), (6, 1), (7, 1), (8, 1), (9, 1), (10, 1), (11, 1), (12, 1), (13, 1)]]
新文档在上述字典中的向量化表示：
new_bow: [(1, 1), (2, 1), (3, 1)]
"""