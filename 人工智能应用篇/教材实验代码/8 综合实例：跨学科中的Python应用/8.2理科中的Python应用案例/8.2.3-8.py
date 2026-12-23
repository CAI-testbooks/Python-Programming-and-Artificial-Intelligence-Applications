# -*- coding: utf-8 -*-
"""计算三体质心。P317/PDF329，代码行 1..4。"""

from data._blocks import load_block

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

# 更新质心公式
r_com = (m1 * r1 + m2 * r2 + m3 * r3) / (m1 + m2 + m3)
# 更新质心速率公式
v_com = (m1 * v1 + m2 * v2 + m3 * v3) / (m1 + m2 + m3)

if __name__ == "__main__":
    print("三体质心：", r_com, "质心速度：", v_com)
