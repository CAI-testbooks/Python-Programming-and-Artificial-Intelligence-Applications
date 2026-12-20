import os

import numpy as np
import open3d as o3d

BASE = os.path.dirname(os.path.abspath(__file__))
os.chdir(BASE)


def display_inlier_outlier(cloud, ind):
    """补充：把保留下来的点染成蓝色、被剔除的点染成红色并一起显示。"""
    inlier_cloud = cloud.select_by_index(ind)
    outlier_cloud = cloud.select_by_index(ind, invert=True)
    outlier_cloud.paint_uniform_color([1, 0, 0])
    inlier_cloud.paint_uniform_color([0, 0.4, 0.8])
    o3d.visualization.draw_geometries([inlier_cloud, outlier_cloud])


pcd = o3d.io.read_point_cloud('../../data/pointclouds/filter_scene.ply')

print("Statistical outlier removal")
cl, ind = pcd.remove_statistical_outlier(nb_neighbors=20, std_ratio=2.0)
print("剔除后点数：", len(ind), "（原始 %d）" % len(pcd.points))
display_inlier_outlier(pcd, ind)
