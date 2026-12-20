from mindnlp.transformers import AutoTokenizer

# 要获得相应的分词器，可以向 from_pretrained 方法提供模型名称
tokenizer = AutoTokenizer.from_pretrained('bert-base-cased')

"""
# 离线加载方式
from pathlib import Path
model_dir = Path(__file__).resolve().parent / "bert-base-cased"
tokenizer = AutoTokenizer.from_pretrained(str(model_dir), local_files_only=True)
"""