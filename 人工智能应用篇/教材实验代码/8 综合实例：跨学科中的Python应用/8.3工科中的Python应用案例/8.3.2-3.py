# -*- coding: utf-8 -*-
"""Dijkstra路径搜索。P332–P333/PDF344–PDF345，代码行 1..70。"""

import math
import numpy as np
import matplotlib.pyplot as plt
from data.robot_demo import PNode, Planner, demo_map
from data._blocks import load_block

sample_points = load_block("8.3.2-1").sample_points
generate_road_map = load_block("8.3.2-2").generate_road_map


def dijkstra_planning(self, sx, sy, gx, gy, road_map, sample_x, sample_y, show_animation=False):

    start_node = PNode(sx, sy, 0.0, -1)
    goal_node = PNode(gx, gy, 0.0, -1)

    open_set, closed_set = dict(), dict()
    open_set[len(road_map) - 2] = start_node

    path_found = True

    while True:
        if not open_set:
            print("Cannot find path")
            path_found = False
            break

        c_id = min(open_set, key=lambda o: open_set[o].cost)
        current = open_set[c_id]
        # 显示图表

        if show_animation and len(closed_set.keys()) % 2 == 0:
            plt.plot(current.x, current.y, "xg")
            plt.pause(0.001)

        if c_id == (len(road_map) - 1):
            print("goal is found!")
            goal_node.parent_index = current.parent_index
            goal_node.cost = current.cost
            break

        del open_set[c_id]
        # 将其添加到封闭集
        closed_set[c_id] = current

        # 基于运动模型扩展搜索网格
        for i in range(len(road_map[c_id])):
            n_id = road_map[c_id][i]
            dx = sample_x[n_id] - current.x
            dy = sample_y[n_id] - current.y
            d = math.hypot(dx, dy)
            node = PNode(sample_x[n_id], sample_y[n_id], current.cost + d, c_id)

            if n_id in closed_set:
                continue

            if n_id in open_set:
                if open_set[n_id].cost > node.cost:
                    open_set[n_id].cost = node.cost
                    open_set[n_id].parent_index = c_id
            else:
                open_set[n_id] = node

    if path_found is False:
        return [], []

    # 生成最终方向
    rx, ry = [goal_node.x], [goal_node.y]
    parent_index = goal_node.parent_index
    while parent_index != -1:
        n = closed_set[parent_index]
        rx.append(n.x)
        ry.append(n.y)
        parent_index = n.parent_index

    return rx[::-1], ry[::-1]


def demo_path():
    planner = Planner()
    ox, oy, tree = demo_map()
    x, y = sample_points(planner, 1, 1, 9, 9, 0.6, ox, oy, tree, np.random.default_rng(7))
    road = generate_road_map(planner, x, y, 0.6, tree)
    return dijkstra_planning(planner, 1, 1, 9, 9, road, x, y)


if __name__ == "__main__":
    x, y = demo_path()
    if not x:
        raise RuntimeError("演示地图未找到路径。")
    print(
        f"{len(x)} 个路径点，长度 {sum(math.hypot(dx, dy) for dx, dy in zip(np.diff(x), np.diff(y))):.3f}"
    )
