# -*- coding: utf-8 -*-
"""构造监督学习窗口。P339/PDF351，代码行 1..35。"""

import pandas as pd


# 将时间序列数据转换为监督学习数据
def series_to_supervised(data, n_in=1, n_out=1, dropnan=True):
    df = pd.DataFrame(data)
    n_vars = df.shape[1]
    if n_in < 0 or n_out < 1:
        raise ValueError("n_in 须非负，n_out 须为正。")
    cols, namen = list(), list()

    # 为输入变量创建滞后特征
    for i in range(n_in, 0, -1):
        cols.append(df.shift(i))
        namen += [("sensor%d(t-%d)" % (j + 1, i)) for j in range(n_vars)]

    # 为输出变量创建滞后特征
    for i in range(0, n_out):
        cols.append(df.shift(-i))
        if i == 0:
            namen += [("sensor%d(t)" % (j + 1)) for j in range(n_vars)]
        else:
            namen += [("sensor%d(t+%d)" % (j + 1, i)) for j in range(n_vars)]

    agg = pd.concat(cols, axis=1)
    agg.columns = namen
    # 删除具有NaN 值的行
    if dropnan:
        agg.dropna(inplace=True)
    return agg


if __name__ == "__main__":
    demo = pd.DataFrame({"value": [1, 2, 3, 4]})
    print(series_to_supervised(demo, n_in=1, n_out=2).to_string())
