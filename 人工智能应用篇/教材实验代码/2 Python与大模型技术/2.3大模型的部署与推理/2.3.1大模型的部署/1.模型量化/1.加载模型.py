from llmcompressor.transformers import SparseAutoModelForCausalLM
from transformers import AutoTokenizer

# 指定模型路径
MODEL_ID = "meta-llama/Meta-Llama-3-8B-Instruct"

# 加载模型和分词器
model = SparseAutoModelForCausalLM.from_pretrained(
    MODEL_ID, device_map="auto", torch_dtype="auto",
)
tokenizer = AutoTokenizer.from_pretrained(MODEL_ID)
