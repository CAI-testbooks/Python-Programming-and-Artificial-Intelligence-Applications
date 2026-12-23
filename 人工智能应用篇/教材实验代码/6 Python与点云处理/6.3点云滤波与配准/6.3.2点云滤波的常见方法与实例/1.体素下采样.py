import os

import open3d as o3d

BASE = os.path.dirname(os.path.abspath(__file__))
os.chdir(BASE)

pcd = o3d.io.read_point_cloud('../../data/pointclouds/filter_scene.ply')
print("原始点数：", len(pcd.points))

print("Downsample the point cloud with a voxel of 0.05")
downpcd = pcd.voxel_down_sample(voxel_size=0.05)
print("下采样后点数：", len(downpcd.points))

o3d.visualization.draw_geometries([downpcd])
