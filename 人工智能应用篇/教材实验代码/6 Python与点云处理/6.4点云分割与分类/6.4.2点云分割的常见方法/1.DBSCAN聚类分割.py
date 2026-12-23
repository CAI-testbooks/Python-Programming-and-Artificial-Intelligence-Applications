import os

import numpy as np
import open3d as o3d
import matplotlib.pyplot as plt

BASE = os.path.dirname(os.path.abspath(__file__))
os.chdir(BASE)

pcd = o3d.io.read_point_cloud('../../data/pointclouds/table_scene.ply')   # 读取点云文件

with o3d.utility.VerbosityContextManager(
        o3d.utility.VerbosityLevel.Debug) as cm:        # 设置输出级别为调试模式
    labels = np.array(
        pcd.cluster_dbscan(eps=0.02, min_points=10, print_progress=True))

max_label = labels.max()
print(f"point cloud has {max_label + 1} clusters")      # 输出簇数量
colors = plt.get_cmap("tab20")(labels / (max_label if max_label > 0 else 1))
colors[labels < 0] = 0                                  # 噪声点设为黑色
pcd.colors = o3d.utility.Vector3dVector(colors[:, :3])
o3d.visualization.draw_geometries([pcd],                # 可视化点云
                                  zoom=0.455,
                                  front=[-0.4999, -0.1659, -0.8499],
                                  lookat=[0.15, 0.15, 0.15],
                                  up=[0.1204, -0.9852, 0.1215])

print("各簇点数：", np.bincount(labels[labels >= 0]).tolist())
print("噪声点数：", int((labels < 0).sum()))
