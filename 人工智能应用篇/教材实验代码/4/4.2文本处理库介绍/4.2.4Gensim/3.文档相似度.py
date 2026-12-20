from gensim import models,corpora

text_corpus = ["Natural language processing is fascinating .", "It involves many tasks such as text classification , sentiment analysis, and more ."]
stop_list = set('is it and for the . ,'.split(' ')) 
texts = [[word for word in document.lower().split() if word not in stop_list] for document in text_corpus]
dictionary = corpora.Dictionary(texts)
# 使用词袋模型将语料库进行向量化表示
bow_corpus = [dictionary.doc2bow(text) for text in texts]
# 在新文档中使用上述字典进行向量化表示
new_text = "Learning natural language processing is interesting"
new_bow = dictionary.doc2bow(new_text.lower().split())
# 构建TF-IDF模型
tfidf = models.TfidfModel(bow_corpus)  
new_tfidf = tfidf[new_bow]  # 将新文档的bow向量输入TF-IDF模型，转换得到tfidf向量

tfidf_corpus = tfidf[bow_corpus]
print(tfidf_corpus)

from gensim import similarities
index = similarities.MatrixSimilarity(tfidf[tfidf_corpus])

sims = index[new_tfidf]
print(list(enumerate(sims)))
"""
    [(0, 0.8660254), (1, 0.0)]
"""
