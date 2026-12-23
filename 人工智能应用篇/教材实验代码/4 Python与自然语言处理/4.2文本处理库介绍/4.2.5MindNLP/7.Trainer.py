from mindnlp.transformers import Trainer

# 使用前文准备的模型、数据集、训练参数和评价函数。
trainer = Trainer(
    model=model,
    args=training_args,
    train_dataset=small_dataset_train,
    eval_dataset=small_dataset_val,
    compute_metrics=compute_metrics,
)
