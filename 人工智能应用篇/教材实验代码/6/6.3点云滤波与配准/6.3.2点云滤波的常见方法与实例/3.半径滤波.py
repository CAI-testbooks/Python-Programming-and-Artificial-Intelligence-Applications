import os

import open3d as o3d

BASE = os.path.dirname(os.path.abspath(__file__))
os.chdir(BASE)


def display_inlier_outlier(cloud, ind):
    """补充：蓝点为保留点，红点为被剔除的离群点。"""
    inlier_cloud = cloud.select_by_index(ind)
    outlier_cloud = cloud.select_by_index(ind, invert=True)
    outlier_cloud.paint_uniform_color([1, 0, 0])
    inlier_cloud.paint_uniform_color([0, 0.4, 0.8])
    o3d.visualization.draw_geometries([inlier_cloud, outlier_cloud])


pcd = o3d.io.read_point_cloud('../../data/pointclouds/filter_scene.ply')

print("Radius outlier removal")
cl, ind = pcd.remove_radius_outlier(nb_points=16, radius=0.05)
print("剔除后点数：", len(ind), "（原始 %d）" % len(pcd.points))
display_inlier_outlier(pcd, ind)

# 对照：教材的做法（先体素下采样再半径滤波）
voxel_down_pcd = pcd.voxel_down_sample(voxel_size=0.05)
cl2, ind2 = voxel_down_pcd.remove_radius_outlier(nb_points=16, radius=0.05)
print("教材写法（下采样后 nb_points=16）：", len(ind2), "个点")
cl3, ind3 = voxel_down_pcd.remove_radius_outlier(nb_points=6, radius=0.05)
print("下采样后 nb_points=6：", len(ind3), "个点")
