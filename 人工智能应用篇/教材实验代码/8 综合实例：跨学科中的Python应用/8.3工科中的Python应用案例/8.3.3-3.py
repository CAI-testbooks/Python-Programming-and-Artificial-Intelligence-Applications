# -*- coding: utf-8 -*-
"""数据绘图与标签编码。P338–P339/PDF350–PDF351，代码行 1..62。"""

import pandas as pd
import matplotlib.pyplot as plt
from data._blocks import load_block

read_data = load_block("8.3.3-1").read_data


# 绘制数据图表
def plotting_stuff(data, plottype, Title, saving=False):

    _, ax = plt.subplots()
    data.plot(kind=plottype, ax=ax)

    plt.title(Title)

    if saving == True:
        plt.savefig(Title + ".png", format="png", dpi=300, transparent=True)


# 绘制合并数据图表
def plotting_merged(data, encoded_y, senorname, saving=False):
    from sklearn.preprocessing import MinMaxScaler

    scaler = MinMaxScaler()
    scaled_dat = pd.DataFrame(scaler.fit_transform(data), columns=data.columns, index=data.index)
    # 遍历传感器名称，为每个传感器绘制图表
    for i in senorname:
        fig = plt.figure()
        ax = scaled_dat[i].plot.line()
        encoded_y.plot(ax=ax)
        plt.title("together_" + str(i))
        plt.legend(["sensor", "target"])
        if saving == True:
            fig.savefig("Sensor_" + str(i) + ".png", format="png", dpi=300, transparent=True)
        plt.show()


# 绘制多个子图
def plotting_together(Values):
    Values.plot(subplots=True, sharex=True, figsize=(30, 55))
    plt.savefig("Overview.png", format="png", dpi=300, transparent=True)
    plt.show()


# 绘制目标变量的函数
def plot_Y(data, col="target", saving=False, name="target"):
    import numpy as np

    y = data[col]
    if col == "machine_status":
        y = Vorverarbeitung_Y(y)["target"]
    x = np.arange(1, len(y) + 1)
    plt.plot(x, y)
    plt.ylabel("class")
    plt.title("Target")
    labels = ["Normal", "Broken", "Recovering"]
    plt.yticks([1, 0, 2], labels, rotation="vertical")
    if saving == True:
        plt.savefig(name + ".png", format="png", dpi=300, transparent=True)
    plt.show()


# 对目标变量进行预处理
def Vorverarbeitung_Y(data):
    from sklearn import preprocessing

    # 标签映射
    le = preprocessing.LabelEncoder()
    le.fit(data)
    encoded_y = le.transform(data)

    le_name_mapping = {label: int(code) for code, label in enumerate(le.classes_)}
    print(le_name_mapping)
    return pd.DataFrame(encoded_y, columns=["target"], index=data.index)


if __name__ == "__main__":
    data, _ = read_data()
    target = Vorverarbeitung_Y(data["machine_status"])
    plot_Y(target)
