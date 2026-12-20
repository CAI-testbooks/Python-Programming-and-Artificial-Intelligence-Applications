from mindnlp.transformers import TrainingArguments

training_args = TrainingArguments(
    output_dir="../../output",
    per_device_train_batch_size=1,  # 每台设备的训练批量大小
    per_device_eval_batch_size=1,   # 每台设备的评估批量大小
    learning_rate=2e-5,             # 学习率
    num_train_epochs=3,             # 训练轮数
    logging_steps=200,              # 每 200 步记录一次日志
    eval_strategy="epoch",          # 每轮结束后评估模型
    save_strategy="epoch",          # 每轮结束后保存检查点
)
