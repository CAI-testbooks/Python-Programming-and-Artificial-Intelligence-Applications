import spacy
nlp = spacy.load('en_core_web_md')  # 加载预训练的词向量模型
# 获取多个词语的词向量表示
words = ['apple', 'banana', 'python']
vectors = [nlp(word).vector for word in words]  # 利用nlp对象通过调用vector属性得到其词向量表示
for vector in vectors:
    print(vector)
