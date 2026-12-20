# -*- coding: utf-8 -*-
"""绘制训练曲线。P341–P342/PDF353–PDF354，代码行 1..22。"""

import matplotlib.pyplot as plt


# 绘制训练过程中损失或准确率的变化曲线
def plot_training(history, what="loss", saving=False, name="training"):
    fig = plt.figure()
    plt.plot(history[0])
    plt.plot(history[1])
    plt.xlabel("epoch")
    plt.legend(["train", "validation"])
    if what == "loss":
        plt.title("model loss")
        plt.ylabel("loss")
    elif what == "acc":
        plt.title("model Acc")
        plt.ylabel("Accuracy")
    if saving:
        fig.savefig(f"{name}_{what}.png", format="png", dpi=300, transparent=True)
    plt.show()
    plt.close(fig)


if __name__ == "__main__":
    plot_training([[0.5, 0.3, 0.2], [0.6, 0.4, 0.3]])
