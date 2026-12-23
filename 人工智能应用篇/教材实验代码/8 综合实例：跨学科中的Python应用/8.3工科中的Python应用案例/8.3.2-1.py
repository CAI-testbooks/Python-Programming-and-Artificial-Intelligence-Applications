# -*- coding: utf-8 -*-
"""随机采样。P330–P331/PDF342–PDF343，代码行 1..29。"""

import numpy as np
from data.robot_demo import Planner, demo_map


def sample_points(self, sx, sy, gx, gy, rr, ox, oy, obstacle_kd_tree, rng):
    max_x = max(ox)
    max_y = max(oy)
    min_x = min(ox)
    min_y = min(oy)

    sample_x, sample_y = [], []

    if rng is None:
        rng = np.random.default_rng()

    # 在地图未占用的栅格内生成随机样本，样本数量为self.N_SAMPLE
    if min(obstacle_kd_tree.query(point)[0] for point in ((sx, sy), (gx, gy))) <= rr:
        raise ValueError("起点或目标点与障碍物距离过小。")
    max_attempts = 100 * max(1, self.N_SAMPLE)
    for _ in range(max_attempts):
        if len(sample_x) == self.N_SAMPLE:
            break
        tx = (rng.random() * (max_x - min_x)) + min_x
        ty = (rng.random() * (max_y - min_y)) + min_y

        dist, _ = obstacle_kd_tree.query([tx, ty])

        # 判断采样位置有效性，附近没有障碍物就是有效样本点
        if dist > rr + 0.01:
            sample_x.append(tx)
            sample_y.append(ty)

    if len(sample_x) != self.N_SAMPLE:
        raise RuntimeError("未能在地图中找到足够的无碰撞样本。")
    sample_x.append(sx)
    sample_y.append(sy)
    sample_x.append(gx)
    sample_y.append(gy)

    return sample_x, sample_y


if __name__ == "__main__":
    ox, oy, tree = demo_map()
    x, y = sample_points(Planner(), 1, 1, 9, 9, 0.6, ox, oy, tree, np.random.default_rng(7))
    print(f"{len(x) - 2} 个随机样本，外加起点和终点")
