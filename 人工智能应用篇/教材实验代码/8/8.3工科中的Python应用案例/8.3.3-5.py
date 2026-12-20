# -*- coding: utf-8 -*-
"""切分数据。P340/PDF352，代码行 1..15。"""


def splitting_and_shape_data(data_x, data_y, train_end=120000, val_end=150000):
    if not 0 < train_end < val_end < len(data_x) or len(data_x) != len(data_y):
        raise ValueError("样本不足或 X/Y 长度不一致，无法按时间划分训练、验证和测试集。")

    def features(start, end):
        return data_x.iloc[start:end].to_numpy(dtype="float32")

    def targets(start, end):
        return data_y.iloc[start:end].to_numpy()

    return (
        features(0, train_end),
        targets(0, train_end),
        features(train_end, val_end),
        targets(train_end, val_end),
        features(val_end, None),
        targets(val_end, None),
    )


if __name__ == "__main__":
    import pandas as pd

    x = pd.DataFrame({"sensor": range(12)})
    y = pd.Series(range(12))
    print([part.shape for part in splitting_and_shape_data(x, y, train_end=6, val_end=9)])
