from numpy import unique
from numpy import where
from sklearn.datasets import make_blobs
from sklearn.cluster import KMeans
from matplotlib import pyplot

centers = [[1, 1], [-1, -1], [1, -1]]
X, _ = make_blobs(n_samples=10000, centers=centers, cluster_std=0.6)

# 定义模型
model = KMeans(n_clusters=3)

"""
函数原型
sklearn.cluster.KMeans(
    n_clusters=8, init='k-means++', n_init='auto', max_iter=300, tol=1e-4,
    verbose=0, random_state=None, copy_x=True, algorithm='lloyd')
"""

# 模型拟合
model.fit(X)

yhat = model.predict(X)
clusters = unique(yhat)
# 为每个群集的样本创建散点图
for cluster in clusters:
    row_ix = where(yhat == cluster)
    pyplot.scatter(X[row_ix, 0], X[row_ix, 1])
# 绘制散点图
pyplot.title("K-means clustering result")
pyplot.show()

print("簇标签：", clusters)
print("各簇样本数：", [int((yhat == c).sum()) for c in clusters])
