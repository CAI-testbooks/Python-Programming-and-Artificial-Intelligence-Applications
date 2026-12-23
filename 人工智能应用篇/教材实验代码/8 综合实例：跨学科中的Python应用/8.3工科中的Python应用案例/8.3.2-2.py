# -*- coding: utf-8 -*-
"""生成路网。P331–P332/PDF343–PDF344，代码行 1..25。"""

import numpy as np
from scipy.spatial import KDTree
from data.robot_demo import Planner, demo_map
from data._blocks import load_block

sample_points = load_block("8.3.2-1").sample_points


def generate_road_map(self, sample_x, sample_y, rr, obstacle_kd_tree):

    road_map = []
    n_sample = len(sample_x)
    # 生成二叉树用于高效搜索
    sample_kd_tree = KDTree(np.vstack((sample_x, sample_y)).T)
    # 遍历搜索生成路径
    for i, ix, iy in zip(range(n_sample), sample_x, sample_y):
        _, indexes = sample_kd_tree.query([ix, iy], k=n_sample)
        edge_id = []

        for ii in range(len(indexes)):
            if indexes[ii] == i:
                continue
            nx = sample_x[indexes[ii]]
            ny = sample_y[indexes[ii]]
            # 判断路径是否可达
            if not self.is_collision(ix, iy, nx, ny, rr, obstacle_kd_tree):
                edge_id.append(indexes[ii])
            # 生成设定最大路径数N_KNN
            if len(edge_id) >= self.N_KNN:
                break
        # 存入
        road_map.append(edge_id)

    return road_map


if __name__ == "__main__":
    planner = Planner()
    ox, oy, tree = demo_map()
    x, y = sample_points(planner, 1, 1, 9, 9, 0.6, ox, oy, tree, np.random.default_rng(7))
    road = generate_road_map(planner, x, y, 0.6, tree)
    print(f"{len(road)} 个节点，{sum(map(len, road))} 条有向路网边")
