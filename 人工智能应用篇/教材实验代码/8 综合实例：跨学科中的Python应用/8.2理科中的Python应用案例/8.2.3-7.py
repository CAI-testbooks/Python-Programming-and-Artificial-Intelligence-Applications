# -*- coding: utf-8 -*-
"""第三颗恒星初始条件。P316/PDF328，代码行 1..8。"""

import numpy as np

# 第三颗恒星的质量
m3 = 1.0
# 第三颗恒星的位置
r3 = [0, 1, 0]  # m
r3 = np.array(r3, dtype="float64")
# 第三颗恒星的初始速度
v3 = [0, -0.01, 0]
v3 = np.array(v3, dtype="float64")

if __name__ == "__main__":
    print("第三颗恒星：", m3, r3, v3)
