# -*- coding: utf-8 -*-
"""调整LSTM输入与独热编码。P340/PDF352，代码行 1..20。"""

import numpy as np


def reshape_for_Lstm(data):
    # 重塑LSTM 输入维度
    timesteps = 1
    samples = int(np.floor(data.shape[0] / timesteps))

    data = data.reshape(
        (samples, timesteps, data.shape[1])
    )  # 输出维度，样本数，时间步， 传感器特征数
    return data

    # 对目标进行分类预测/ 不进行信号预测


def one_hot(train_Y, val_Y, test_Y):
    from sklearn.preprocessing import OneHotEncoder

    oneHot = OneHotEncoder(categories=[[0, 1, 2]])
    oneHot.fit(train_Y.reshape(-1, 1))

    train_Y_Hot = oneHot.transform(train_Y.reshape(-1, 1)).toarray()
    val_Y_Hot = oneHot.transform(val_Y.reshape(-1, 1)).toarray()
    test_Y_Hot = oneHot.transform(test_Y.reshape(-1, 1)).toarray()

    return train_Y_Hot, val_Y_Hot, test_Y_Hot


if __name__ == "__main__":
    data = np.arange(6).reshape(3, 2)
    train, valid, test = one_hot(np.array([0, 1]), np.array([2]), np.array([1]))
    print(reshape_for_Lstm(data).shape, train.shape, valid.shape, test.shape)
