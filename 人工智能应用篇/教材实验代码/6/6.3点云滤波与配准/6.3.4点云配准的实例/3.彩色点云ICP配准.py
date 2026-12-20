import copy
import os

import numpy as np
import open3d as o3d

BASE = os.path.dirname(os.path.abspath(__file__))
os.chdir(BASE)

reg = o3d.pipelines.registration


def draw_registration_result_original_color(source, target, transformation):
    source_temp = copy.deepcopy(source)
    source_temp.transform(transformation)
    o3d.visualization.draw_geometries([source_temp, target],
                                      zoom=0.5,
                                      front=[-0.2458, -0.8088, 0.5342],
                                      lookat=[1.7745, 2.2305, 0.9787],
                                      up=[0.3109, -0.5878, -0.7468])


if __name__ == '__main__':
    source = o3d.io.read_point_cloud('../../data/pointclouds/fragment_115.ply')
    target = o3d.io.read_point_cloud('../../data/pointclouds/fragment_116.ply')

    # 彩色点云配准：三个尺度由粗到细
    voxel_radius = [0.04, 0.02, 0.01]      # 定义不同尺度下的体素半径
    max_iter = [50, 30, 14]                # 定义不同尺度下的最大迭代次数
    current_transformation = np.identity(4)  # 初始化当前变换矩阵为单位矩阵
    print("3. Colored point cloud registration")   # 输出提示信息

    for scale in range(3):                 # 遍历三个尺度
        max_iteration = max_iter[scale]    # 当前尺度下的最大迭代次数
        radius = voxel_radius[scale]       # 当前尺度下的体素半径
        print([max_iteration, radius, scale])

        print("3-1. Downsample with a voxel size %.2f" % radius)
        source_down = source.voxel_down_sample(radius)   # 对源点云进行体素下采样
        target_down = target.voxel_down_sample(radius)   # 对目标点云进行体素下采样

        print("3-2. Estimate normal.")
        source_down.estimate_normals(                    # 估计源点云的法线
            o3d.geometry.KDTreeSearchParamHybrid(radius=radius * 2, max_nn=30))
        target_down.estimate_normals(                    # 估计目标点云的法线
            o3d.geometry.KDTreeSearchParamHybrid(radius=radius * 2, max_nn=30))

        print("3-3. Applying colored point cloud registration")
        result_icp = reg.registration_colored_icp(       # 进行彩色点云配准
            source_down, target_down, radius, current_transformation,
            criteria=reg.ICPConvergenceCriteria(
                relative_fitness=1e-6, relative_rmse=1e-6,
                max_iteration=max_iteration))
        current_transformation = result_icp.transformation   # 更新当前变换矩阵
        print(result_icp)

    print("最终变换矩阵：\n", np.round(current_transformation, 4))
    draw_registration_result_original_color(source, target, current_transformation)
