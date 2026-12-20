# -*- coding: utf-8 -*-
"""绘制气温曲线。P300–P301/PDF312–PDF313，代码行 1..25。"""

import matplotlib.pyplot as plt
from data._blocks import load_block

load_daily = load_block("8.2.1-2").load_daily


def plot_daily(data):
    # 绘制图表
    plt.figure(figsize=(10, 5))
    plt.plot(
        data["日期"], data["平均气温"], marker="o", linestyle="-", color="b", label="temperature"
    )

    # 设置标题和标签
    plt.title("The average temperature of Nanjing in 2023")
    plt.xlabel("Date")
    plt.ylabel("Average weather (℃)")
    plt.xticks(rotation=45)
    plt.grid()
    plt.legend()
    plt.tight_layout()

    # 显示图表
    plt.show()


if __name__ == "__main__":
    plot_daily(load_daily())
