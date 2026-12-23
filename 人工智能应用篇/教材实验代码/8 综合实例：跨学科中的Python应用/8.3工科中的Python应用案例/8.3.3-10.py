# -*- coding: utf-8 -*-
"""准备模型输入。P342–P343/PDF354–PDF355，代码行 1..37。"""

import pandas as pd
from sklearn.preprocessing import MinMaxScaler
from data._blocks import load_block

read_data = load_block("8.3.3-1").read_data
manipulate_X = load_block("8.3.3-2").manipulate_X
Vorverarbeitung_Y = load_block("8.3.3-3").Vorverarbeitung_Y
series_to_supervised = load_block("8.3.3-4").series_to_supervised
splitting_and_shape_data = load_block("8.3.3-5").splitting_and_shape_data
_block_8_3_3_6 = load_block("8.3.3-6")
reshape_for_Lstm = _block_8_3_3_6.reshape_for_Lstm
one_hot = _block_8_3_3_6.one_hot


def prepare_pump():
    data, sensor_names = read_data()
    encoded_y = Vorverarbeitung_Y(data["machine_status"])
    values = manipulate_X(pd.concat([data[sensor_names], encoded_y], axis=1))
    # 保留原始行距，使删除行前后的记录不会被当作相邻的两分钟。
    values = values.reindex(data.index)
    values.loc[data["timestamp"].diff().ne(pd.Timedelta(minutes=1)) & (data.index > 0)] = float(
        "nan"
    )
    future = 1
    window = series_to_supervised(values, n_in=future, n_out=1)
    data_y = window.iloc[:, -1].astype("int64")
    data_x = window.iloc[:, : len(values.columns) - 1]
    train_X, train_Y, val_X, val_Y, test_X, test_Y = splitting_and_shape_data(data_x, data_y)
    train_Y_Hot, val_Y_Hot, test_Y_Hot = one_hot(train_Y, val_Y, test_Y)
    scaler = MinMaxScaler().fit(train_X)
    train_X = reshape_for_Lstm(scaler.transform(train_X))
    val_X = reshape_for_Lstm(scaler.transform(val_X))
    test_X = reshape_for_Lstm(scaler.transform(test_X))
    return (train_X, train_Y, train_Y_Hot), (val_X, val_Y, val_Y_Hot), (test_X, test_Y, test_Y_Hot)


if __name__ == "__main__":
    for name, group in zip(("训练", "验证", "测试"), prepare_pump()):
        print(f"{name}集：{[value.shape for value in group]}")
