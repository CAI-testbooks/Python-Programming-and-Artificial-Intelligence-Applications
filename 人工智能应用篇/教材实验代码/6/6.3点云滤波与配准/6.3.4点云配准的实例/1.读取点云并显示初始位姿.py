import copy
import os

import numpy as np
import open3d as o3d

BASE = os.path.dirname(os.path.abspath(__file__))
os.chdir(BASE)


def draw_registration_result_original_color(source, target, transformation):
    source_temp = copy.deepcopy(source)
    source_temp.transform(transformation)
    o3d.visualization.draw_geometries([source_temp, target],
                                      zoom=0.5,
                                      front=[-0.2458, -0.8088, 0.5342],
                                      lookat=[1.7745, 2.2305, 0.9787],
                                      up=[0.3109, -0.5878, -0.7468])


if __name__ == '__main__':
    print("1. Load two point clouds and show initial pose")
    source = o3d.io.read_point_cloud('../../data/pointclouds/fragment_115.ply')
    target = o3d.io.read_point_cloud('../../data/pointclouds/fragment_116.ply')
    print("源点云：", len(source.points), "个点；目标点云：", len(target.points), "个点")

    # 绘制初始配准：单位矩阵表示两块点云之间没有相对变换
    current_transformation = np.identity(4)
    draw_registration_result_original_color(source, target, current_transformation)
