# -*- coding: utf-8 -*-
"""三体运动方程。P317/PDF329，代码行 1..25。"""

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
_block_8_2_3_7 = load_block("8.2.3-7")
m3 = _block_8_2_3_7.m3
r3 = _block_8_2_3_7.r3
v3 = _block_8_2_3_7.v3


def ThreeBodyEquations(w, t, G, m1, m2, m3):
    r1 = w[:3]
    r2 = w[3:6]
    r3 = w[6:9]
    v1 = w[9:12]
    v2 = w[12:15]
    v3 = w[15:18]

    r12 = sci.linalg.norm(r2 - r1)
    r13 = sci.linalg.norm(r3 - r1)
    r23 = sci.linalg.norm(r3 - r2)

    dv1bydt = K1 * m2 * (r2 - r1) / r12**3 + K1 * m3 * (r3 - r1) / r13**3
    dv2bydt = K1 * m1 * (r1 - r2) / r12**3 + K1 * m3 * (r3 - r2) / r23**3
    dv3bydt = K1 * m1 * (r1 - r3) / r13**3 + K1 * m2 * (r2 - r3) / r23**3
    dr1bydt = K2 * v1
    dr2bydt = K2 * v2
    dr3bydt = K2 * v3

    r12_derivs = np.concatenate((dr1bydt, dr2bydt))
    r_derivs = np.concatenate((r12_derivs, dr3bydt))
    v12_derivs = np.concatenate((dv1bydt, dv2bydt))
    v_derivs = np.concatenate((v12_derivs, dv3bydt))
    derivs = np.concatenate((r_derivs, v_derivs))
    return derivs


if __name__ == "__main__":
    print(ThreeBodyEquations(np.concatenate((r1, r2, r3, v1, v2, v3)), 0, G, m1, m2, m3))
