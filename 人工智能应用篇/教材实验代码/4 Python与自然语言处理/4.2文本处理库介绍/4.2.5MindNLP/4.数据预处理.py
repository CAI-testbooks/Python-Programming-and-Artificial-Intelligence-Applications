import mindspore as ms
from mindnlp.dataset import BaseMapFunction

from pathlib import Path
from mindnlp.transformers import AutoTokenizer
# 离线加载方式
model_dir = Path(__file__).resolve().parent / "bert-base-cased"
tokenizer = AutoTokenizer.from_pretrained(str(model_dir), local_files_only=True)

class ModifiedMapFunction(BaseMapFunction):
    def __call__(self, text, label):
        tokenized = tokenizer(
            text, max_length=512, padding="max_length", truncation=True
        )
        labels = label.astype(ms.int32)
        return (
            tokenized["input_ids"],
            tokenized["token_type_ids"],
            tokenized["attention_mask"],
            labels,
        )


map_fn = ModifiedMapFunction(
    ["text", "label"],
    ["input_ids", "token_type_ids", "attention_mask", "labels"],
)
