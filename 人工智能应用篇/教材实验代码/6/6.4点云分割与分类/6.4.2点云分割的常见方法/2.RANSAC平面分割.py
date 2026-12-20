import os

import numpy as np
import open3d as o3d

BASE = os.path.dirname(os.path.abspath(__file__))
os.chdir(BASE)

pcd = o3d.io.read_point_cloud('../../data/pointclouds/table_scene.ply')

# 使用 RANSAC 算法进行平面分割
plane_model, inliers = pcd.segment_plane(distance_threshold=0.01,   # 点到平面的最大距离
                                         ransac_n=3,                # 每次选取的点数
                                         num_iterations=1000)       # 迭代次数
print("平面模型 (a, b, c, d)：", np.round(plane_model, 4))
print("内点数：", len(inliers), "／", len(pcd.points))

# 根据内点索引分离内点云和外点云
inlier_cloud = pcd.select_by_index(inliers)
outlier_cloud = pcd.select_by_index(inliers, invert=True)
# 为内点云设置红色，为外点云设置蓝色
inlier_cloud.paint_uniform_color([1.0, 0, 0])
outlier_cloud.paint_uniform_color([0, 0, 1.0])
# 可视化
o3d.visualization.draw_geometries([inlier_cloud, outlier_cloud],
                                  zoom=0.455,
                                  front=[-0.4999, -0.1659, -0.8499],
                                  lookat=[0.15, 0.15, 0.15],
                                  up=[0.1204, -0.9852, 0.1215])
