# -*- coding: utf-8 -*-
"""求解二体方程。P315/PDF327，代码行 1..8。"""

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
TwoBodyEquations = load_block("8.2.3-3").TwoBodyEquations


def solve_two_body():
    # 打包初始参数
    init_params = np.array([r1, r2, v1, v2])  # 创建初始参数数组
    init_params = init_params.flatten()  # 对数组进行flatten，变为1 维
    time_span = np.linspace(0, 8, 500)  # 8 个轨道周期，500 个点

    # 运行ODE 求解器
    import scipy.integrate

    two_body_sol = sci.integrate.odeint(TwoBodyEquations, init_params, time_span, args=(G, m1, m2))
    return two_body_sol


if __name__ == "__main__":
    print("状态数组：", solve_two_body().shape)
