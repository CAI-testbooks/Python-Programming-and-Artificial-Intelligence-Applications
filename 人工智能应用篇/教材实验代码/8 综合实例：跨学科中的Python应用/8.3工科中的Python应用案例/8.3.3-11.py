# -*- coding: utf-8 -*-
"""训练与预测。P343/PDF355，代码行 1..26。"""

import argparse
from pathlib import Path
import numpy as np
import tensorflow as tf
from sklearn.metrics import classification_report, mean_absolute_error
from data._blocks import load_block

model_setup_Fapi = load_block("8.3.3-7").model_setup_Fapi
plot_training = load_block("8.3.3-8").plot_training
plot_signal_hat = load_block("8.3.3-9").plot_signal_hat
prepare_pump = load_block("8.3.3-10").prepare_pump


def dataset(group, batch_size):
    features, signal, category = group
    labels = {
        "signal_out": signal.astype("float32")[:, None],
        "class_out": category.astype("float32"),
    }
    data = tf.data.Dataset.from_tensor_slices((features, labels)).batch(batch_size)
    options = tf.data.Options()
    options.threading.private_threadpool_size = 2
    return data.with_options(options)


def run(model_path, epochs=5, batch_size=32, predict_only=False):
    train, val, test = prepare_pump()
    model_path.parent.mkdir(parents=True, exist_ok=True)
    if predict_only:
        model = tf.keras.models.load_model(model_path)
    else:
        tf.keras.utils.set_random_seed(1721)
        model = model_setup_Fapi(train[0].shape)
        history = model.fit(
            dataset(train, batch_size),
            epochs=epochs,
            validation_data=dataset(val, batch_size),
            shuffle=False,
            verbose=2,
        ).history
        for metric, suffix in (("class_out_loss", "loss"), ("class_out_acc", "acc")):
            plot_training(
                [history[metric], history[f"val_{metric}"]],
                what=suffix,
                saving=True,
                name=str(model_path.parent / "training_1"),
            )
        model.save(model_path)

    pred_data = dataset(test, batch_size).map(lambda features, labels: features)
    yhat, probabilities = model.predict(pred_data, verbose=0)
    yclass = np.argmax(probabilities, axis=1)
    print(f"测试集状态编码 MAE：{mean_absolute_error(test[1], yhat):.4f}")
    print(
        classification_report(
            test[1],
            yclass,
            labels=[0, 1, 2],
            target_names=["BROKEN", "NORMAL", "RECOVERING"],
            zero_division=0,
        )
    )
    plot_signal_hat(
        test[1], yhat.ravel(), saving=True, name=str(model_path.parent / "prediction_test_1")
    )


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--epochs", type=int, default=5)
    parser.add_argument("--batch-size", type=int, default=32)
    parser.add_argument("--predict-only", action="store_true", help="加载既有 Keras 模型")
    parser.add_argument(
        "--model",
        type=Path,
        default=Path(__file__).resolve().parent / "model" / "Pump_LSTM_Fapi_4_1.keras",
    )
    args = parser.parse_args()
    run(args.model, args.epochs, args.batch_size, args.predict_only)
