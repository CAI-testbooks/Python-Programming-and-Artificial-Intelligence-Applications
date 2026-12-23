# -*- coding: utf-8 -*-
"""绘制预测结果。P303–P304/PDF315–PDF316，代码行 1..16。"""

import numpy as np
import torch
import matplotlib.pyplot as plt
from data._blocks import load_block

prepare_weather = load_block("8.2.1-4").prepare_weather
train_weather = load_block("8.2.1-5").train_weather


def plot_predictions(model, X_test, temperatures, dates, scaler):
    model.eval()
    with torch.inference_mode():
        test_predict = scaler.inverse_transform(model(X_test).cpu().numpy())
    print(f"留出段单步预测 MAE：{np.abs(temperatures - test_predict).mean():.2f} °C")
    plt.figure(figsize=(10, 5))
    plt.plot(dates, temperatures, label="Actual temperature", color="b")
    plt.plot(dates, test_predict, label="Predicted temperature", color="r")
    plt.xlabel("Date")
    plt.ylabel("Temperature (°C)")
    plt.title("Nanjing daily temperature: one-step forecasts")
    plt.legend()
    plt.tight_layout()
    plt.show()


if __name__ == "__main__":
    X_train, y_train, X_test, temperatures, dates, scaler = prepare_weather()
    model = train_weather(X_train, y_train)
    plot_predictions(model, X_test, temperatures, dates, scaler)
