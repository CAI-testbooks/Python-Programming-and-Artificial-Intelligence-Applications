# 教材环境 nltk_book：Python 3.11.18，NLTK 3.8.1，NumPy 1.26.4（示例 5 需要）。
# 激活环境后安装依赖：python -m pip install nltk==3.8.1 numpy==1.26.4
# 1. 将 nltk_data-gh-pages.zip 解压到 D:\nltk_data。
# 2. 打开 D:\nltk_data\nltk_data-gh-pages\packages，将下列文件按相对路径
#    复制到 D:\nltk_data 下，保留分类目录。仅使用来源可信的旧版模型。
#    tokenizers\punkt.zip
#    taggers\averaged_perceptron_tagger.zip
#    chunkers\maxent_ne_chunker.zip
#    corpora\words.zip
#    sentiment\vader_lexicon.zip
# 3. 将前四个 ZIP 分别解压到各自所在目录，避免多套一层同名文件夹。
#    分句模型应位于 D:\nltk_data\tokenizers\punkt\PY3\english.pickle。
#    情感分析直接读取 vader_lexicon.zip，请保留该压缩包。
# 离线配置完成后，直接运行示例 2～6。以下代码仅用于打开在线下载器。
import nltk  # 导入NLTK
nltk.download()  # 下载必要的语料库
