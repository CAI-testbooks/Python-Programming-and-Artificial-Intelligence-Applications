import os

import matplotlib.pyplot as plt
import numpy as np
import open3d as o3d

BASE = os.path.dirname(os.path.abspath(__file__))
os.chdir(BASE)

test_data_path = '../../data/capture'          # 输出目录（教材此处变量未定义）


def custom_draw_geometry_with_camera_trajectory(pcd, render_option_path,
                                                camera_trajectory_path):
    # 初始化函数的静态变量，用于记录当前索引
    custom_draw_geometry_with_camera_trajectory.index = -1
    # 读取相机轨迹文件
    custom_draw_geometry_with_camera_trajectory.trajectory = \
        o3d.io.read_pinhole_camera_trajectory(camera_trajectory_path)
    # 创建一个可视化窗口对象
    custom_draw_geometry_with_camera_trajectory.vis = o3d.visualization.Visualizer()
    # 创建存储图像的路径
    image_path = os.path.join(test_data_path, 'image')
    if not os.path.exists(image_path):
        os.makedirs(image_path)
    # 创建存储深度图的路径
    depth_path = os.path.join(test_data_path, 'depth')
    if not os.path.exists(depth_path):
        os.makedirs(depth_path)

    # 定义一个回调函数，用于在动画中移动相机并捕获图像
    def move_forward(vis):
        ctr = vis.get_view_control()
        glb = custom_draw_geometry_with_camera_trajectory
        # 如果索引大于等于 0，则捕获图像
        if glb.index >= 0:
            print("Capture image {:05d}".format(glb.index))
            depth = vis.capture_depth_float_buffer(False)      # 捕获深度图
            image = vis.capture_screen_float_buffer(False)     # 捕获屏幕图像
            plt.imsave(os.path.join(depth_path, '{:05d}.png'.format(glb.index)),
                       np.asarray(depth), dpi=1)
            plt.imsave(os.path.join(image_path, '{:05d}.png'.format(glb.index)),
                       np.asarray(image), dpi=1)
            # 另一种保存方法（教材注释掉，未使用）：
            # vis.capture_depth_image("depth/{:05d}.png".format(glb.index), False)
            # vis.capture_screen_image("image/{:05d}.png".format(glb.index), False)
        glb.index = glb.index + 1
        # 如果索引小于轨迹参数长度，则更新相机参数
        if glb.index < len(glb.trajectory.parameters):
            ctr.convert_from_pinhole_camera_parameters(
                glb.trajectory.parameters[glb.index], allow_arbitrary=True)
        else:
            # 否则，取消动画回调
            custom_draw_geometry_with_camera_trajectory.vis.register_animation_callback(None)
        return False        # 返回 False，表示动画继续

    vis = custom_draw_geometry_with_camera_trajectory.vis
    vis.create_window()
    vis.add_geometry(pcd)
    vis.get_render_option().load_from_json(render_option_path)   # 从 JSON 加载渲染选项
    vis.register_animation_callback(move_forward)                # 注册动画回调
    vis.run()
    vis.destroy_window()


if __name__ == '__main__':
    pcd = o3d.io.read_point_cloud('../../data/pointclouds/room.ply')
    custom_draw_geometry_with_camera_trajectory(
        pcd,
        render_option_path='../../data/render_option.json',
        camera_trajectory_path='../../data/camera_trajectory.json')
    print("图像序列已保存到", os.path.abspath(test_data_path))
