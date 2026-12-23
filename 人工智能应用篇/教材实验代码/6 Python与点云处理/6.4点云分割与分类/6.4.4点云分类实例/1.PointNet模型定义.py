import torch
import torch.nn as nn
import torch.nn.functional as F


class PointNet(nn.Module):
    def __init__(self, num_classes=40):
        super(PointNet, self).__init__()
        self.num_classes = num_classes           # 分类类别数
        # 点云特征转换网络
        self.transform = nn.Sequential(
            nn.Conv1d(3, 64, 1),                 # 输入通道 3（x,y,z），输出 64
            nn.BatchNorm1d(64),                  # 批量归一化
            nn.ReLU(),                           # 激活函数
            nn.Conv1d(64, 128, 1),               # 输入 64，输出 128
            nn.BatchNorm1d(128),
            nn.ReLU(),
            nn.Conv1d(128, 1024, 1),             # 输入 128，输出 1024
            nn.BatchNorm1d(1024),
            nn.ReLU()
        )
        # 分类网络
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
        x = self.transform(x)                     # 特征转换
        x = torch.max(x, 2, keepdim=True)[0]      # 沿点的维度取最大值，保留特征维度
        x = x.view(-1, 1024)                      # 调整张量形状
        x = self.fc(x)                            # 分类
        return x


if __name__ == '__main__':
    # 补充：构造一个批次 (batch=4, 点数=1024, 特征=3) 的随机点云，检查输出形状
    points = torch.rand(4, 1024, 3)
    model = PointNet(num_classes=40)
    outputs = model(points.transpose(2, 1))       # Conv1d 需要 (batch, 特征, 点数)
    print("输入形状：", tuple(points.shape))
    print("输出形状：", tuple(outputs.shape), "（4 个样本 × 40 类）")
    print("参数量：", sum(p.numel() for p in model.parameters()))
