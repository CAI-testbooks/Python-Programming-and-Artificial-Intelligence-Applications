from vllm import LLM

# 加载量化模型
model = LLM("./Meta-Llama-3-8B-Instruct-W8A8-Dynamic-Per-Token")
