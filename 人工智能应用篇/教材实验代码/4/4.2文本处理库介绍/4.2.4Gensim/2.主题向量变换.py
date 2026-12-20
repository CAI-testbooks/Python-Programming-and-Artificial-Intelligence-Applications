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
print(new_tfidf)
# 保存和加载模型
tfidf.save("./model.tfidf")  # 保存模型到磁盘
tfidf = models.TfidfModel.load("./model.tfidf")  # 加载磁盘上的模型使用
"""
[(1, 0.5773502691896258), (2, 0.5773502691896258), (3, 0.5773502691896258)]
"""