from pathlib import Path

from mindnlp.transformers import AutoModelForSequenceClassification

model_dir = Path(__file__).resolve().parent / "bert-base-cased"
model = AutoModelForSequenceClassification.from_pretrained(
    str(model_dir), num_labels=2, local_files_only=True
)
