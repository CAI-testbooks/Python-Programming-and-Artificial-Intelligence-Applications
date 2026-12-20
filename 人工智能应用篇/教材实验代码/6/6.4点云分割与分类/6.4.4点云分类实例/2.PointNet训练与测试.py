import torch
import torch.nn as nn
import torch.optim as optim
from torch.utils.data import DataLoader, TensorDataset


class PointNet(nn.Module):
    def __init__(self, num_classes=40):
        super(PointNet, self).__init__()
        self.num_classes = num_classes
        self.transform = nn.Sequential(
            nn.Conv1d(3, 64, 1),
            nn.BatchNorm1d(64),
            nn.ReLU(),
            nn.Conv1d(64, 128, 1),
            nn.BatchNorm1d(128),
            nn.ReLU(),
            nn.Conv1d(128, 1024, 1),
            nn.BatchNorm1d(1024),
            nn.ReLU()
        )
        self.fc = nn.Sequential(
            nn.Linear(1024, 512),
            nn.BatchNorm1d(512),
            nn.ReLU(),
            nn.Linear(512, 256),
            nn.BatchNorm1d(256),
            nn.ReLU(),
            nn.Linear(256, num_classes)
        )

    def forward(self, x):
        x = self.transform(x)
        x = torch.max(x, 2, keepdim=True)[0]
        x = x.view(-1, 1024)
        x = self.fc(x)
        return x


def build_demo_dataloader(num_samples=256, num_points=512, num_classes=40, batch_size=32):
    """构造随机点云数据集，仅用于跑通训练/测试流程。"""
    points = torch.rand(num_samples, num_points, 3)          # (N, 点数, 3)
    labels = torch.randint(0, num_classes, (num_samples,))
    return DataLoader(TensorDataset(points, labels), batch_size=batch_size, shuffle=True)


if __name__ == '__main__':
    dataloader = build_demo_dataloader()

    # 初始化模型、损失函数和优化器
    model = PointNet(num_classes=40)             # 创建 PointNet 模型实例，分类类别数为 40
    criterion = nn.CrossEntropyLoss()            # 使用交叉熵损失函数
    optimizer = optim.Adam(model.parameters(), lr=0.001)   # 使用 Adam 优化器

    # 训练模型
    num_epochs = 3                               # 演示用 3 轮，教材为 10 轮
    for epoch in range(num_epochs):
        for points, labels in dataloader:
            points = points.transpose(2, 1).float()   # (batch_size, 3, num_points)
            labels = labels.long()                    # 标签转为长整型

            optimizer.zero_grad()                     # 清空梯度
            outputs = model(points)                   # 前向传播
            loss = criterion(outputs, labels)         # 计算损失
            loss.backward()                           # 反向传播
            optimizer.step()                          # 更新参数

        print(f'Epoch [{epoch + 1}/{num_epochs}], Loss: {loss.item():.4f}')   # 当前轮损失

    # 测试模型
    model.eval()                                 # 设置为评估模式
    correct = 0
    total = 0
    with torch.no_grad():                        # 关闭梯度计算
        for points, labels in dataloader:
            points = points.transpose(2, 1).float()
            labels = labels.long()
            outputs = model(points)
            _, predicted = torch.max(outputs, 1)  # 获取预测类别
            total += labels.size(0)
            correct += (predicted == labels).sum().item()
    print(f'Accuracy: {correct / total:.4f}')     # 输出准确率（随机数据，仅验证流程）
