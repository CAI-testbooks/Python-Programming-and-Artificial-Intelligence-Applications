import spacy
from scipy.spatial.distance import cosine  # 导入cosine函数计算向量化表示的单词的余弦值
nlp = spacy.load('en_core_web_md')  # 加载预训练的词向量模型
# 获取多个词语的词向量表示
words = ['apple', 'banana', 'python']
vectors = [nlp(word).vector for word in words]
# 计算文本相似度（使用余弦相似度）
similarity1 = 1 - cosine(vectors[0], vectors[1])
similarity2 = 1 - cosine(vectors[0], vectors[2])
print("apple和banana之间的相似度为：", similarity1)
print("apple和python之间的相似度为：", similarity2)
