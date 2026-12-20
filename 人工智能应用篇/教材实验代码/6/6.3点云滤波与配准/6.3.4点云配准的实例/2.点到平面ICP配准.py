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

    # 修正：点到平面 ICP 需要目标点云的法线
    source.estimate_normals(o3d.geometry.KDTreeSearchParamHybrid(radius=0.04, max_nn=30))
    target.estimate_normals(o3d.geometry.KDTreeSearchParamHybrid(radius=0.04, max_nn=30))

    # 点到平面 ICP
    current_transformation = np.identity(4)
    print("2. Point-to-plane ICP registration is applied on original point")
    print(" clouds to refine the alignment. Distance threshold 0.02.")
    result_icp = reg.registration_icp(
        source, target, 0.02, current_transformation,
        reg.TransformationEstimationPointToPlane())
    print(result_icp)
    draw_registration_result_original_color(source, target, result_icp.transformation)
