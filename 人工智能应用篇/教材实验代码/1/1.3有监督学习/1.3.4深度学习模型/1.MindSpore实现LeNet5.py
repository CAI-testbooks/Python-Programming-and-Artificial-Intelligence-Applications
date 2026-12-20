import numpy as np
import cv2
from sklearn.datasets import load_digits
from sklearn.model_selection import train_test_split

import mindspore
import mindspore.nn as nn
from mindspore import Model
from mindspore.common.initializer import Normal
from mindspore.dataset import GeneratorDataset
from mindspore.train.callback import LossMonitor
from mindspore.nn import Momentum, SoftmaxCrossEntropyWithLogits

# ---------------- 1. 数据集准备 ----------------
digits = load_digits()
X = digits.images                     # 图像数据，(1797, 8, 8)
y = digits.target                     # 标签数据，(1797,)

# 将图像尺寸从 8×8 调整为 32×32（适配 LeNet5 的输入）
X_resized = np.array([cv2.resize(img, (32, 32)) for img in X])

# 数据集分为训练集和测试集
X_train, X_test, y_train, y_test = train_test_split(
    X_resized, y, test_size=0.2, random_state=42)


# 将数据格式转换为适合 MindSpore 的数据生成器
class DigitsDataset:
    def __init__(self, images, labels):
        self.images = images
        self.labels = labels

    def __getitem__(self, index):
        img = self.images[index]
        label = self.labels[index]
        # 扩充通道维度，转为单通道 (1, 32, 32)，适配 LeNet5 输入格式
        img = np.expand_dims(img, axis=0)
        return img.astype(np.float32), label.astype(np.int32)

    def __len__(self):
        return len(self.images)


train_dataset = DigitsDataset(X_train, y_train)
test_dataset = DigitsDataset(X_test, y_test)

# 使用 MindSpore 的 GeneratorDataset 加载数据
train_ds = GeneratorDataset(train_dataset, column_names=["image", "label"])
test_ds = GeneratorDataset(test_dataset, column_names=["image", "label"])

# 批处理数据
train_ds = train_ds.batch(32)
test_ds = test_ds.batch(32)


# ---------------- 2. 模型构建 ----------------
class LeNet5(nn.Cell):
    def __init__(self, num_class=10, channel=1):
        super(LeNet5, self).__init__()
        self.conv1 = nn.Conv2d(channel, 6, 5, pad_mode='valid')
        self.conv2 = nn.Conv2d(6, 16, 5, pad_mode='valid')
        self.fc1 = nn.Dense(16 * 5 * 5, 120, weight_init=Normal(0.02))
        self.fc2 = nn.Dense(120, 84, weight_init=Normal(0.02))
        self.fc3 = nn.Dense(84, num_class, weight_init=Normal(0.02))
        self.relu = nn.ReLU()
        self.max_pool2d = nn.MaxPool2d(kernel_size=2, stride=2)
        self.flatten = nn.Flatten()

    def construct(self, x):
        x = self.relu(self.conv1(x))
        x = self.max_pool2d(x)
        x = self.relu(self.conv2(x))
        x = self.max_pool2d(x)
        x = self.flatten(x)
        x = self.relu(self.fc1(x))
        x = self.relu(self.fc2(x))
        x = self.fc3(x)
        return x


# ---------------- 3. 模型训练和评估 ----------------
network = LeNet5(num_class=10)

# 定义损失函数和优化器
net_loss = SoftmaxCrossEntropyWithLogits(sparse=True, reduction='mean')
net_opt = Momentum(network.trainable_params(), learning_rate=0.01, momentum=0.9)

# 创建模型
model = Model(network, loss_fn=net_loss, optimizer=net_opt, metrics={"accuracy"})

# 训练模型，共 10 轮
model.train(10, train_ds, callbacks=[LossMonitor()], dataset_sink_mode=False)

# 评估模型
acc = model.eval(test_ds, dataset_sink_mode=False)
print("Test accuracy:", acc)
