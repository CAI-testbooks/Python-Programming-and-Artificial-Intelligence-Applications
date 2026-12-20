# -*- coding: utf-8 -*-
"""绘制二体轨道。P315–P316/PDF327–PDF328，代码行 1..19。"""

import matplotlib.pyplot as plt
from data._blocks import load_block

solve_two_body = load_block("8.2.3-4").solve_two_body
get_two_body_orbits = load_block("8.2.3-5").get_two_body_orbits


def draw_two_body(r1_sol, r2_sol):
    # 创建画板
    fig = plt.figure(figsize=(15, 15))
    # 创建3D 坐标轴
    ax = fig.add_subplot(111, projection="3d")
    # 绘制轨道
    ax.plot(r1_sol[:, 0], r1_sol[:, 1], r1_sol[:, 2], color="darkblue")
    ax.plot(r2_sol[:, 0], r2_sol[:, 1], r2_sol[:, 2], color="tab:red")

    # 画出恒星的最终位置
    ax.scatter(
        r1_sol[-1, 0],
        r1_sol[-1, 1],
        r1_sol[-1, 2],
        color="darkblue",
        marker="o",
        s=100,
        label="AlphaCentauri A",
    )
    ax.scatter(
        r2_sol[-1, 0],
        r2_sol[-1, 1],
        r2_sol[-1, 2],
        color="tab:red",
        marker="o",
        s=100,
        label="AlphaCentauri B",
    )

    # 添加其他信息
    ax.set_xlabel("x-coordinate", fontsize=14)
    ax.set_ylabel("y-coordinate", fontsize=14)
    ax.set_zlabel("z-coordinate", fontsize=14)
    ax.set_title("Visualization of orbits of stars in a two-body system\n", fontsize=14)
    ax.legend(loc="upper left", fontsize=14)


if __name__ == "__main__":
    draw_two_body(*get_two_body_orbits(solve_two_body()))
    plt.show()
