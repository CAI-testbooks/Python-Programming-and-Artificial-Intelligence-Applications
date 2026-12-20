from nltk.sentiment import SentimentIntensityAnalyzer  # 导入情感分析模块
from nltk.sentiment.util import *
sia = SentimentIntensityAnalyzer()  # 创建SentimentIntensityAnalyzer情感分析器对象
text = "Natural language processing is fascinating."
print(sia.polarity_scores(text))  # 调用polarity_scores输出情绪分数
