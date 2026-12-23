# -*- coding: utf-8 -*-
"""探索与清洗数据。P337/PDF349，代码行 1..30。"""

import pandas as pd
from data._blocks import load_block

read_data = load_block("8.3.3-1").read_data
plotting_stuff = load_block("8.3.3-3").plotting_stuff


# 输出信息
def explore(data):
    print("Data overview: ")
    print(data.shape)
    print()
    print("keys :")
    print(data.keys())
    print()
    print("status options: ")
    print(data["machine_status"].unique())
    print()
    print(data["machine_status"].value_counts())
    print()

    info = data.describe()
    varianz = pd.DataFrame({"var": data.select_dtypes(include="number").var()})
    info = pd.concat([info, varianz.transpose()])
    return data.head(), data.tail(), info


# 去除坏传感器、修复特定传感器的值、填补缺失值
def manipulate_X(data, printplot=False):
    data = data.drop(labels=["sensor_15"], axis=1)

    data = data.drop(labels=["sensor_00"], axis=1)

    start, stop = 110000, 140000
    data.iloc[start:stop, data.columns.get_loc("sensor_51")] = (
        data["sensor_50"].iloc[start:stop].to_numpy()
    )
    data = data.drop(labels=["sensor_50"], axis=1)

    data = data.drop(labels=["sensor_06", "sensor_07", "sensor_08", "sensor_09"], axis=1)
    data = data.ffill(limit=30)
    if printplot:
        print((data.isna().sum()))
        plotting_stuff(data.isna().sum(), "bar", "fill_nan", saving=True)

    return data.dropna()


if __name__ == "__main__":
    data, sensors = read_data()
    head, tail, stats = explore(data)
    print(stats.iloc[:, :5].to_string())
    clean = manipulate_X(data[sensors])
    print(f"清洗前后形状：{data[sensors].shape} -> {clean.shape}")
