import os

import open3d as o3d

BASE = os.path.dirname(os.path.abspath(__file__))
os.chdir(BASE)

render_option_path = '../../data/render_option.json'


def custom_draw_geometry_load_option(pcd, render_option_path):
    vis = o3d.visualization.Visualizer()
    vis.create_window()
    vis.add_geometry(pcd)
    vis.get_render_option().load_from_json(render_option_path)
    vis.run()
    vis.destroy_window()


if __name__ == '__main__':
    pcd = o3d.io.read_point_cloud('../../data/pointclouds/room.ply')
    custom_draw_geometry_load_option(pcd, render_option_path)
