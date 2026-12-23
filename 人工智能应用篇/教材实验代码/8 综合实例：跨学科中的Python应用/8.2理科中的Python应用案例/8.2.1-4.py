# -*- coding: utf-8 -*-
"""构造气温训练集。P301–P302/PDF313–PDF314，代码行 1..32。"""

import numpy as np
import torch
from sklearn.preprocessing import MinMaxScaler
from data._blocks import load_block

load_daily = load_block("8.2.1-2").load_daily


def create_dataset(data, time_step=3):
    X, y = [], []
    for i in range(len(data) - time_step):
        X.append(data[i : i + time_step, 0])
        y.append(data[i + time_step, 0])
    return np.asarray(X), np.asarray(y)


def prepare_weather(time_step=3):
    if time_step < 1:
        raise ValueError("时间步长须为正整数。")
    data = load_daily()
    if not data["日期"].diff().iloc[1:].eq(np.timedelta64(1, "D")).all():
        raise ValueError("气温表的日期须逐日连续，每天仅一条记录。")
    temperatures = data[["平均气温"]].to_numpy(dtype=float)
    split = int(len(temperatures) * 0.8)
    if split <= time_step or split >= len(temperatures) or not np.isfinite(temperatures).all():
        raise ValueError("需要连续、有效且足够长的日均气温数据。")
    scaler = MinMaxScaler().fit(temperatures[:split])
    scaled_data = scaler.transform(temperatures)
    X, y = create_dataset(scaled_data, time_step)
    X = torch.tensor(X[:, :, None], dtype=torch.float32)
    y = torch.tensor(y[:, None], dtype=torch.float32)
    train_size = split - time_step
    dates = data["日期"].iloc[split:]
    return X[:train_size], y[:train_size], X[train_size:], temperatures[split:], dates, scaler


if __name__ == "__main__":
    X_train, y_train, X_test, _, _, _ = prepare_weather()
    print(
        f"训练 X/y：{tuple(X_train.shape)} / {tuple(y_train.shape)}；测试 X：{tuple(X_test.shape)}"
    )
