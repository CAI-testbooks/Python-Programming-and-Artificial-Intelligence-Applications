import os

import open3d as o3d

BASE = os.path.dirname(os.path.abspath(__file__))
os.chdir(BASE)

print("Load a ply point cloud, print it, and render it")
pcd = o3d.io.read_point_cloud('../../data/pointclouds/room.ply')
print(pcd)
print('按下 H 查看可视化窗口的快捷键说明，Q 或 Esc 退出')

o3d.visualization.draw_geometries(
    [pcd],
    window_name='Point cloud',
    width=1024, height=768,
    # 教材示例（Redwood 数据集）的视角参数：
    # zoom=0.3412,
    # front=[0.4257, -0.2125, -0.8795],
    # lookat=[2.6172, 2.0475, 1.532],
    # up=[-0.0694, -0.9768, 0.2024]
)
