from sklearn.datasets import make_blobs

# 定义数据集：3 个簇中心，共 10000 个样本
centers = [[1, 1], [-1, -1], [1, -1]]
X, _ = make_blobs(n_samples=10000, centers=centers, cluster_std=0.6)

"""
函数原型
sklearn.datasets.make_blobs(
    n_samples=100, n_features=2, centers=None, cluster_std=1.0,
    center_box=(-10.0, 10.0), shuffle=True, random_state=None, return_centers=False)
"""

print("样本集形状：", X.shape)
print("前 5 个样本：\n", X[:5])
