# -*- coding: utf-8 -*-
"""plot_curve。P328/PDF340，代码行 1..10。"""

import csv
from pathlib import Path
import matplotlib.pyplot as plt
from data.abaqus_stages import RESULTS


def plot_curve(strain_data, stress_data):
    # 绘制应力- 应变曲线
    plt.plot(strain_data, stress_data, label="Stress-strain curve")
    plt.scatter(strain_data, stress_data, color="blue", s=10)
    plt.xlabel("Strain")
    plt.ylabel("Stress (MPa)")
    plt.legend()
    plt.title("Stress-strain curve")
    plt.grid(True)
    plt.show()


if __name__ == "__main__":
    path = Path(RESULTS) / "stress_strain.csv"
    if not path.is_file():
        raise FileNotFoundError(f"缺少 {path}，请先在 Abaqus/CAE 中运行 8.3.1-19.py。")
    with path.open(newline="", encoding="utf-8") as stream:
        rows = list(csv.DictReader(stream))
    if not rows:
        raise ValueError(f"{path} 没有应力应变记录。")
    plot_curve([float(row["strain"]) for row in rows], [float(row["stress_mpa"]) for row in rows])
