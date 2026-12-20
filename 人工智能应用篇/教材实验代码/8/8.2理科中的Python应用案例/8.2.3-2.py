# -*- coding: utf-8 -*-
"""二体初始条件。P314/PDF326，代码行 1..21。"""

import numpy as np

# 定义质量
m1 = 1.1  #
m2 = 0.907  # 半人马座阿尔法星B

# 定义初始位置向量
r1 = [-0.5, 0, 0]  # m
r2 = [0.5, 0, 0]  # m
# 将pos 向量转换为数组
r1 = np.array(r1, dtype="float64")
r2 = np.array(r2, dtype="float64")
# 找到质心
r_com = (m1 * r1 + m2 * r2) / (m1 + m2)
# 定义初始速度
v1 = [0.01, 0.01, 0]  # m/s
v2 = [-0.05, 0, -0.1]  # m/s
# 将速度向量转换为数组
v1 = np.array(v1, dtype="float64")
v2 = np.array(v2, dtype="float64")

# 求COM 速度
v_com = (m1 * v1 + m2 * v2) / (m1 + m2)

if __name__ == "__main__":
    print("二体质心：", r_com, "质心速度：", v_com)
