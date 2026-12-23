# -*- coding: utf-8 -*-
"""求解三体方程与提取轨迹。P317/PDF329，代码行 1..13。"""

import numpy as np
import scipy as sci
from data._blocks import load_block

G = load_block("8.2.3-1").G
_block_8_2_3_2 = load_block("8.2.3-2")
r1 = _block_8_2_3_2.r1
r2 = _block_8_2_3_2.r2
v1 = _block_8_2_3_2.v1
v2 = _block_8_2_3_2.v2
m1 = _block_8_2_3_2.m1
m2 = _block_8_2_3_2.m2
_block_8_2_3_7 = load_block("8.2.3-7")
r3 = _block_8_2_3_7.r3
v3 = _block_8_2_3_7.v3
m3 = _block_8_2_3_7.m3
ThreeBodyEquations = load_block("8.2.3-9").ThreeBodyEquations


def solve_three_body():
    # 打包初始参数
    init_params = np.array([r1, r2, r3, v1, v2, v3])  # 创建初始参数数组
    init_params = init_params.flatten()  # 对数组进行flatten，变为1 维
    time_span = np.linspace(0, 20, 500)  # 20 个轨道周期，500 个点

    # 运行ODE 求解器
    import scipy.integrate

    three_body_sol = sci.integrate.odeint(
        ThreeBodyEquations, init_params, time_span, args=(G, m1, m2, m3)
    )

    # 提取三体的位置
    r1_sol = three_body_sol[:, :3]
    r2_sol = three_body_sol[:, 3:6]
    r3_sol = three_body_sol[:, 6:9]
    return r1_sol, r2_sol, r3_sol


if __name__ == "__main__":
    print("轨迹数组：", [orbit.shape for orbit in solve_three_body()])
