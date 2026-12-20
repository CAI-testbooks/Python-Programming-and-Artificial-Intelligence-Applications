import spacy
nlp = spacy.load("en_core_web_sm")
# 如果是中文文本，则需要加载中文模型
# nlp = spacy.load("zh_core_web_sm")
text = "Natural language processing is fascinating. It involves many tasks such as text classification, sentiment analysis, and more."
doc = nlp(text)  # 使用模型对文本进行处理
for token in doc:
    print(token.text, token.pos_)  # 获取分词结果和相应的词性
text2 = "John works at Google in Mountain View, California."
doc2 = nlp(text2)
for ent in doc2.ents:
    print(ent.label_)  # 获取命名实体识别结果
