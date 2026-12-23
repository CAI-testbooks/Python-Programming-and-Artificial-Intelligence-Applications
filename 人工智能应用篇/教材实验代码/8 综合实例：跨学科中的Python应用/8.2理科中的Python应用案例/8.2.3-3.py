# -*- coding: utf-8 -*-
"""二体运动方程。P314–P315/PDF326–PDF327，代码行 1..15。"""

import scipy as sci
import numpy as np
from data._blocks import load_block

_block_8_2_3_1 = load_block("8.2.3-1")
G = _block_8_2_3_1.G
K1 = _block_8_2_3_1.K1
K2 = _block_8_2_3_1.K2
_block_8_2_3_2 = load_block("8.2.3-2")
m1 = _block_8_2_3_2.m1
m2 = _block_8_2_3_2.m2
r1 = _block_8_2_3_2.r1
r2 = _block_8_2_3_2.r2
v1 = _block_8_2_3_2.v1
v2 = _block_8_2_3_2.v2


# 定义运动方程的函数
def TwoBodyEquations(w, t, G, m1, m2):
    r1 = w[:3]  # 提取向量w 的前三个元素，表示物体的位置
    r2 = w[3:6]
    v1 = w[6:9]  # 提取向量w 的第7 ～9 个元素，表示物体的速度
    v2 = w[9:12]

    r = sci.linalg.norm(r2 - r1)  # 计算物体1 和物体2 之间的距离（向量的模）
    dv1bydt = K1 * m2 * (r2 - r1) / r**3  # 计算物体1 的速度变化率
    dv2bydt = K1 * m1 * (r1 - r2) / r**3  # 计算物体2 的速度变化率
    dr1bydt = K2 * v1
    dr2bydt = K2 * v2
    r_derivs = np.concatenate((dr1bydt, dr2bydt))  # 将物体1 和物体2 的位置 变化率合并成一个数组
    derivs = np.concatenate((r_derivs, dv1bydt, dv2bydt))  # 将位置变化率和速度变化率 合并成一个数组
    return derivs  # 返回导数值


if __name__ == "__main__":
    print(TwoBodyEquations(np.concatenate((r1, r2, v1, v2)), 0, G, m1, m2))
