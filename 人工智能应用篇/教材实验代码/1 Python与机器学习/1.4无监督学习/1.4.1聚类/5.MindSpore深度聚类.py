import numpy as np
import matplotlib.pyplot as plt
from sklearn.datasets import make_blobs
import mindspore
from mindspore import Tensor, nn
from mindspore.dataset import GeneratorDataset
from mindspore.train import Model

# 生成聚类数据集
centers = [[1, 1], [-1, -1], [1, -1]]
X, y = make_blobs(n_samples=10000, centers=centers, cluster_std=0.6, random_state=42)
# 可视化生成的数据
plt.scatter(X[:, 0], X[:, 1], s=5)
plt.title("Generated Clustering Data")
plt.xlabel("Feature 1")
plt.ylabel("Feature 2")
plt.show()

# 数据类型转变
X_tensor = Tensor(X, dtype=mindspore.float32)
y_tensor = Tensor(y, dtype=mindspore.int32)


# 创建数据集
def generator():
    for i in range(X_tensor.shape[0]):
        yield X_tensor[i], y_tensor[i]


dataset = GeneratorDataset(generator, column_names=["data", "label"])
dataset = dataset.batch(32)


# 定义神经网络
class ClusterNet(nn.Cell):
    def __init__(self, input_dim, n_clusters):
        super(ClusterNet, self).__init__()
        self.fc1 = nn.Dense(input_dim, 64)
        self.fc2 = nn.Dense(64, 32)
        self.fc3 = nn.Dense(32, n_clusters)

    def construct(self, x):
        x = self.fc1(x)
        x = nn.ReLU()(x)
        x = self.fc2(x)
        x = nn.ReLU()(x)
        x = self.fc3(x)
        return x


# 定义模型、损失函数和优化器
input_dim = X.shape[1]
n_clusters = len(centers)
model = ClusterNet(input_dim, n_clusters)
loss_fn = nn.SoftmaxCrossEntropyWithLogits(sparse=True)
optimizer = nn.Adam(model.trainable_params(), learning_rate=0.01)
model = Model(model, loss_fn=loss_fn, optimizer=optimizer)

# 开始训练
model.train(epoch=10, train_dataset=dataset)
# 预测聚类
predictions = model.predict(X_tensor)
predicted_clusters = np.argmax(predictions.asnumpy(), axis=1)
# 可视化聚类结果
plt.scatter(X[:, 0], X[:, 1], c=predicted_clusters, s=5, cmap='viridis')
plt.title("Predicted Clusters")
plt.xlabel("Feature 1")
plt.ylabel("Feature 2")
plt.show()
