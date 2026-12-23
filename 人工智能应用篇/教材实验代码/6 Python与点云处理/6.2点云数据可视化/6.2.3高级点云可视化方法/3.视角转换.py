import os

import open3d as o3d

BASE = os.path.dirname(os.path.abspath(__file__))
os.chdir(BASE)


def custom_draw_geometry_with_custom_fov(pcd, fov_step):
    vis = o3d.visualization.Visualizer()
    vis.create_window()
    vis.add_geometry(pcd)
    ctr = vis.get_view_control()
    print("Field of view (before changing) %.2f" % ctr.get_field_of_view())
    ctr.change_field_of_view(step=fov_step)
    print("Field of view (after changing) %.2f" % ctr.get_field_of_view())
    vis.run()
    vis.destroy_window()


if __name__ == '__main__':
    pcd = o3d.io.read_point_cloud('../../data/pointclouds/room.ply')
    # FoV 取值范围 [5, 90]，默认 60°；这里分别增加 0° 和 90°（超过上限只显示 90°）
    custom_draw_geometry_with_custom_fov(pcd, 0.0)
    custom_draw_geometry_with_custom_fov(pcd, 90.0)
