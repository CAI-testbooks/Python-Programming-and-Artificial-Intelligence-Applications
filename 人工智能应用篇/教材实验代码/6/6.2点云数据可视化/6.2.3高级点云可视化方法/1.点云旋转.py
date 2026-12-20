import os

import open3d as o3d

BASE = os.path.dirname(os.path.abspath(__file__))
os.chdir(BASE)


def custom_draw_geometry_with_rotation(pcd):
    def rotate_view(vis):
        ctr = vis.get_view_control()
        ctr.rotate(10.0, 0.0)      # 水平旋转 10°、垂直旋转 0°
        return False               # 返回 False 表示不中断动画循环

    o3d.visualization.draw_geometries_with_animation_callback([pcd], rotate_view)


if __name__ == '__main__':
    pcd = o3d.io.read_point_cloud('../../data/pointclouds/room.ply')
    custom_draw_geometry_with_rotation(pcd)
