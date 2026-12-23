import numpy as np
import torch
import torch.nn as nn
import torch.optim as optim
from torchvision import transforms
from sklearn.datasets import load_digits
from sklearn.model_selection import train_test_split

# ---------------- （1）数据准备与处理 ----------------
# 加载手写数字数据集
digits = load_digits()
X = digits.images                     # 输入图像数据
y = digits.target                     # 目标标签

# 将图像从 (8, 8) 调整为 (64,) 的向量
X_flat = X.reshape(-1, 64)

# 进行训练集和测试集的划分
X_train, X_test, y_train, y_test = train_test_split(
    X_flat, y, test_size=0.2, random_state=42)

# 转换为 Tensor
X_train_tensor = torch.tensor(X_train, dtype=torch.float32)
X_test_tensor = torch.tensor(X_test, dtype=torch.float32)
y_train_tensor = torch.tensor(y_train, dtype=torch.long)
y_test_tensor = torch.tensor(y_test, dtype=torch.long)


# 定义旋转图像的函数，只使用 4 个旋转角度：0°、90°、180°、270°
def rotate_image(image, angle):
    image = torch.tensor(image, dtype=torch.float32).reshape(8, 8).unsqueeze(0)
    rotation_transform = transforms.Compose([
        transforms.ToPILImage(),
        transforms.RandomRotation(degrees=(angle, angle)),
        transforms.ToTensor()
    ])
    return rotation_transform(image).flatten().numpy()


# 生成旋转数据
def generate_rotated_data(X, angles):
    rotated_images = []
    rotated_labels = []
    for i, img in enumerate(X):
        angle = angles[i]
        rotated_img = rotate_image(img, angle)
        rotated_images.append(rotated_img)
        rotated_labels.append(angle // 90)   # 0°/90°/180°/270° → 类别 0/1/2/3
    return np.array(rotated_images), np.array(rotated_labels)


# 生成旋转角度标签，角度为 0°、90°、180°、270°
angles = np.random.choice([0, 90, 180, 270], size=X_train_tensor.shape[0])
X_train_rot, y_train_rot = generate_rotated_data(X_train_tensor.numpy(), angles)
X_train_rot_tensor = torch.tensor(X_train_rot, dtype=torch.float32)
y_train_rot_tensor = torch.tensor(y_train_rot, dtype=torch.long)


# ---------------- （2）模型构建 ----------------
class MultiTaskNN(nn.Module):
    def __init__(self):
        super(MultiTaskNN, self).__init__()
        self.fc1 = nn.Linear(64, 128)     # 输入层 64 维，隐藏层 128 维
        self.fc2 = nn.Linear(128, 64)     # 隐藏层 64 维

        # 旋转角度预测任务的输出层（4 类）
        self.fc_rot = nn.Linear(64, 4)

        # 手写数字识别任务的输出层（10 类）
        self.fc_digit = nn.Linear(64, 10)

    def forward(self, x):
        x = torch.relu(self.fc1(x))
        x = torch.relu(self.fc2(x))

        # 旋转角度预测输出
        rot_output = self.fc_rot(x)

        # 手写数字识别输出
        digit_output = self.fc_digit(x)

        return rot_output, digit_output


# ---------------- （3）模型预训练 ----------------
# 初始化模型和优化器
model = MultiTaskNN()
optimizer = optim.Adam(model.parameters(), lr=0.001)

# 定义损失函数
criterion_rot = nn.CrossEntropyLoss()      # 旋转角度预测的损失函数
criterion_digit = nn.CrossEntropyLoss()    # 手写数字识别的损失函数

# 训练阶段：在前置任务（旋转角度预测）上预训练
epochs = 5
for epoch in range(epochs):
    model.train()
    total_loss_rot = 0
    for i in range(0, len(X_train_rot_tensor), 32):
        batch_X = X_train_rot_tensor[i:i + 32]
        batch_y_rot = y_train_rot_tensor[i:i + 32]

        rot_output, digit_output = model(batch_X)
        # 计算损失
        loss_rot = criterion_rot(rot_output, batch_y_rot)
        # 反向传播
        optimizer.zero_grad()
        loss_rot.backward()
        optimizer.step()

        total_loss_rot += loss_rot.item()
    print(f'Epoch [{epoch + 1}/{epochs}], '
          f'Rotation Loss: {total_loss_rot / len(X_train_rot_tensor):.4f}')

# ---------------- （4）模型微调 ----------------
for epoch in range(epochs):
    model.train()
    total_loss = 0
    for i in range(0, len(X_train_tensor), 32):
        batch_X = X_train_tensor[i:i + 32]
        batch_y = y_train_tensor[i:i + 32]

        # 前向传播
        rot_output, digit_output = model(batch_X)
        # 计算数字分类任务的损失
        loss_digit = criterion_digit(digit_output, batch_y)
        # 反向传播
        optimizer.zero_grad()
        loss_digit.backward()
        optimizer.step()
        total_loss += loss_digit.item()

    print(f'Epoch [{epoch + 1}/{epochs}], '
          f'Digit Loss: {total_loss / len(X_train_tensor):.4f}')

# 补充：在测试集上评估下游任务
model.eval()
with torch.no_grad():
    _, digit_output = model(X_test_tensor)
    predicted = digit_output.argmax(dim=1)
    accuracy = (predicted == y_test_tensor).float().mean().item()
print(f"测试集手写数字识别准确率：{accuracy:.2%}")
