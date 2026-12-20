from nltk.tokenize import word_tokenize  # 导入单词标记化函数
from nltk import pos_tag, ne_chunk  # 导入词性标注函数和命名实体识别函数
text = "John works at Google in Mountain View, California."
words = word_tokenize(text)  # 利用单词标记化函数将文本拆分为单词
tagged_words = pos_tag(words)  # 再利用词性标注函数进行词性标注
named_entities = ne_chunk(tagged_words)  # 最后利用命名实体识别函数对单词进行类别识别
print(named_entities)
