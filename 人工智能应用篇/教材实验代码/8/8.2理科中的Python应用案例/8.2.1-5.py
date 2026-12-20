# -*- coding: utf-8 -*-
"""训练气温LSTM。P302–P303/PDF314–PDF315，代码行 1..29。"""

import torch
import torch.nn as nn
from data._blocks import load_block

prepare_weather = load_block("8.2.1-4").prepare_weather


# 定义LSTM 模型
class LSTMModel(nn.Module):
    def __init__(self):
        super(LSTMModel, self).__init__()
        self.lstm = nn.LSTM(input_size=1, hidden_size=50, num_layers=1, batch_first=True)
        self.fc = nn.Linear(50, 1)

    def forward(self, x):
        out, _ = self.lstm(x)
        out = self.fc(out[:, -1, :])
        return out


def train_weather(X_train, y_train, num_epochs=100):
    torch.manual_seed(1721)
    # 实例化模型、定义损失函数和优化器
    model = LSTMModel()
    criterion = nn.MSELoss()
    optimizer = torch.optim.Adam(model.parameters(), lr=0.01)

    # 训练模型
    for epoch in range(num_epochs):
        model.train()
        optimizer.zero_grad()
        outputs = model(X_train)
        loss = criterion(outputs, y_train)
        loss.backward()
        optimizer.step()

        if (epoch + 1) % 10 == 0:
            print(f"Epoch [{epoch + 1}/{num_epochs}], Loss: {loss.item():.4f}")
    return model


if __name__ == "__main__":
    X_train, y_train, _, _, _, _ = prepare_weather()
    train_weather(X_train, y_train)
