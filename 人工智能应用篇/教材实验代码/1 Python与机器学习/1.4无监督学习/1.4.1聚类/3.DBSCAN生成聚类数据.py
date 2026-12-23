from sklearn.datasets import make_blobs

# 修正：补充簇中心定义
centers = [[1, 1], [-1, -1], [1, -1]]
X, _ = make_blobs(n_samples=10000, centers=centers, cluster_std=0.6)

print("样本集形状：", X.shape)
print("簇中心：", centers)
