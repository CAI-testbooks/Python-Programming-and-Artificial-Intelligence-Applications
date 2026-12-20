import os

import numpy as np
import open3d as o3d

BASE = os.path.dirname(os.path.abspath(__file__))
os.chdir(BASE)

print('input')                                   # 输出提示信息，表示开始输入
pcd = o3d.io.read_point_cloud('../../data/pointclouds/room.ply')
print(pcd)                                       # 输出点云基本信息（点数、包围盒等）
o3d.visualization.draw_geometries([pcd])         # 可视化点云

print('octree division')                         # 输出提示信息，表示开始八叉树划分
octree = o3d.geometry.Octree(max_depth=4)        # 创建一个最大深度为 4 的八叉树
octree.convert_from_point_cloud(pcd, size_expand=0.01)   # 将点云转换为八叉树结构
o3d.visualization.draw_geometries([octree])      # 可视化八叉树
