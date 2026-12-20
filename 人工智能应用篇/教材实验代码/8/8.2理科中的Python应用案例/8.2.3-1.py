# -*- coding: utf-8 -*-
"""定义无量纲常数。P313–P314/PDF325–PDF326，代码行 1..16。"""

import scipy as sci
import numpy as np
import matplotlib.pyplot as plt

# 定义重力常数
G = 6.67408e-11  # N-m2/kg2

# 参考量
m_nd = 1.989e30  # kg，太阳的质量
r_nd = 5.326e12  # m，半人马座阿尔法星中恒星之间的距离
v_nd = 30000  # m/s，地球绕太阳的相对速度
t_nd = 79.91 * 365 * 24 * 3600 * 0.51  # s，半人马座阿尔法星的轨道周期

# 净常数
K1 = G * t_nd * m_nd / (r_nd**2 * v_nd)
K2 = v_nd * t_nd / r_nd

if __name__ == "__main__":
    print(f"K1={K1:.8g}, K2={K2:.8g}")
