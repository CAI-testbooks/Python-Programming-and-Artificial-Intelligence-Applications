from numpy import unique
from numpy import where
from sklearn.datasets import make_blobs
from sklearn.cluster import DBSCAN
from matplotlib import pyplot

centers = [[1, 1], [-1, -1], [1, -1]]
X, _ = make_blobs(n_samples=10000, centers=centers, cluster_std=0.6)

# 定义模型：eps 为邻域半径，min_samples 为核心点的最小邻居数
model = DBSCAN(eps=0.30, min_samples=9)

"""
函数原型
sklearn.cluster.DBSCAN(
    eps=0.5, min_samples=5, metric='euclidean', metric_params=None,
    algorithm='auto', leaf_size=30, p=None, n_jobs=None)
"""

# 模型拟合与聚类预测
yhat = model.fit_predict(X)
clusters = unique(yhat)
# 为每个群集的样本创建散点图
for cluster in clusters:
    row_ix = where(yhat == cluster)
    pyplot.scatter(X[row_ix, 0], X[row_ix, 1])
# 绘制散点图
pyplot.title("DBSCAN clustering result")
pyplot.show()

print("簇标签（-1 表示噪声点）：", clusters)
print("各簇样本数：", [int((yhat == c).sum()) for c in clusters])

# 补充：教材用 eps=0.30 处理上面的 10000 个样本，实测 3 个簇会被连成 1 个簇。
# 原因是三个簇中心只相距 2（约 3.3 个标准差），样本量大、密度高，簇边缘的点在 eps=0.30
# 范围内彼此连通，DBSCAN 就把它们并成了一簇。下面做一个对比实验：
# 把簇中心拉远（2 → 4）并减少样本量，同样的 eps=0.30、min_samples=9 就能得到 3 个簇。
X2, _ = make_blobs(n_samples=3000, centers=[[2, 2], [-2, -2], [2, -2]],
                   cluster_std=0.6, random_state=42)
yhat2 = DBSCAN(eps=0.30, min_samples=9).fit_predict(X2)
clusters2 = unique(yhat2)
print("对比实验：簇数 =", len([c for c in clusters2 if c != -1]),
      "，噪声点 =", int((yhat2 == -1).sum()),
      "，各簇样本数 =", [int((yhat2 == c).sum()) for c in clusters2 if c != -1])
