# -*- coding: utf-8 -*-
"""定义水泵LSTM模型。P340–P341/PDF352–PDF353，代码行 1..35。"""

import tensorflow as tf


# 设置序列模型
def model_setup_seq(in_shape):
    from tensorflow.keras.models import Sequential
    from tensorflow.keras.layers import Input, LSTM, Dense

    model = Sequential()
    model.add(Input(shape=(in_shape[1], in_shape[2])))
    model.add(LSTM(32, activation="relu", return_sequences=True))
    model.add(LSTM(32, activation="relu"))
    model.add(Dense(1))

    # 设置均方误差作为损失函数，优化器为Adam
    model.compile(loss="mean_squared_error", optimizer="adam")
    return model


def model_setup_Fapi(in_shape):
    from tensorflow.keras.layers import LSTM
    from tensorflow.keras.layers import Dense

    inputs = tf.keras.Input(shape=(in_shape[1], in_shape[2]))  # 第一层
    x = LSTM(42, activation="relu", return_sequences=True)(inputs)
    x = LSTM(42, activation="relu")(x)  # 第二层
    out_signal = Dense(1, name="signal_out")(x)
    out_class = Dense(3, activation="softmax", name="class_out")(x)

    model = tf.keras.Model(inputs=inputs, outputs=[out_signal, out_class])

    model.compile(
        loss={"signal_out": "mean_squared_error", "class_out": "categorical_crossentropy"},
        optimizer="adam",
        metrics={"class_out": ["acc"]},
    )

    model.summary()  # 打印概览
    return model


if __name__ == "__main__":
    sequence_model = model_setup_seq((None, 1, 4))
    functional_model = model_setup_Fapi((None, 1, 4))
    print("顺序模型输出：", sequence_model.output_shape)
    print("函数式模型输出：", functional_model.output_shape)
