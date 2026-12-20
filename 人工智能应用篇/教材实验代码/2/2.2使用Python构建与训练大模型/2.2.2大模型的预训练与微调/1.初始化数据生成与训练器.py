import numpy as np
from mindspore.dataset import GeneratorDataset

def generator():
    """Text dataset generator."""
    seq_len = 1024                                      # 输入序列的长度
    input_ids = np.random.randint(low=0, high=15, size=(seq_len,)).astype(np.int32) 
                                                        # 随机生成词ID
    for _ in range(512):                                # 模拟生成 512 条数据
        yield input_ids

dataset = GeneratorDataset(generator, column_names=["input_ids"])
                                                        # 封装为 MindSpore 数据集
train_dataset = dataset.batch(batch_size=4)             # 按批处理
eval_dataset = dataset.batch(batch_size=4)

# 定义训练参数
from mindformers import TrainingArguments

training_args = TrainingArguments(
    num_train_epochs=3,                                 # 训练的总轮数
    batch_size=2,                                       # 每次更新使用的样本数
    learning_rate=0.001,                                # 学习率
    warmup_steps=1000,                                  # 预热步数
    sink_mode=True                                      # 数据下沉模式,用于提升训练速度
)

# 加载一个预训练模型
from mindformers import AutoModel

pangu_model = AutoModel.from_pretrained("pangualpha_2_6b")

# 将数据集、模型、训练参数整合到训练器Trainer中
from mindformers import Trainer

text_generation = Trainer(
    task="text_generation",                             # 定义任务类型为文本生成
    model=pangu_model,                                  # 加载的预训练模型
    args=training_args,                                 # 设置的训练参数
    train_dataset=train_dataset,                        # 训练数据集
    eval_dataset=eval_dataset                           # 验证数据集
)
                
# 通过run_mode参数动态切换任务模式
run_mode = 'train'                                      # 运行模式: train, finetune, eval, predict
task = 'text_generation'
config = "run_baichuan_13b.yaml"
ckpt = "baichuan_13b.ckpt"
resume = False
train_dataset = "/data/train"
eval_dataset = "/data/eval"
predict_data= "今天天气怎么样?"
max_length = 100

if run_mode == 'train':
    trainer = Trainer(args=config, task=task)
    trainer.train(train_dataset=train_dataset, train_checkpoint=ckpt, resume=resume)
elif run_mode == 'finetune' :
    trainer = Trainer(args=config, task=task)
    trainer.finetune(train_dataset=train_dataset, finetune_checkpoint=ckpt, resume=resume)
elif run_mode == 'eval' :
    trainer = Trainer(args=config, task=task)
    trainer.evaluate(eval_dataset=eval_dataset, eval_checkpoint=ckpt)
elif run_mode == 'predict' :
    trainer = Trainer(args=config, task=task)
    result = trainer.predict(input_data=predict_data, predict_checkpoint=ckpt, max_length=int(max_length))
    print(result)
