# -*- coding: utf-8 -*-
"""绘制预测对比。P342/PDF354，代码行 1..10。"""

import matplotlib.pyplot as plt


def plot_signal_hat(Y_test, Y_hat, saving=False, name="results_signal"):
    fig = plt.figure()
    plt.plot(Y_test, label="target")
    plt.plot(Y_hat, label="target_predicted")
    plt.legend()
    plt.ylabel("Status code")
    plt.title("Prediction on test data")
    if saving:
        fig.savefig(f"{name}.png", format="png", dpi=300, transparent=True)
    plt.show()
    plt.close(fig)


if __name__ == "__main__":
    plot_signal_hat([1, 1, 2, 1], [1, 1, 1, 1])
