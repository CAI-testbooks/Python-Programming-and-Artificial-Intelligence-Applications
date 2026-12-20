from sklearn.datasets import make_blobs
from sklearn.cluster import KMeans
from sklearn.metrics import (silhouette_score, davies_bouldin_score,
                             calinski_harabasz_score)

# ---- 准备聚类数据与聚类结果（教材 1.4.1 的内容）----
centers = [[1, 1], [-1, -1], [1, -1]]
X, _ = make_blobs(n_samples=3000, centers=centers, cluster_std=0.6, random_state=42)
yhat = KMeans(n_clusters=3, n_init=10, random_state=42).fit_predict(X)

# ---- 计算聚类评估指标 ----
s = silhouette_score(X, yhat)
DBI = davies_bouldin_score(X, yhat)
CH = calinski_harabasz_score(X, yhat)
print("轮廓系数：", s)
print("DBI:", DBI)
print("CH 系数：", CH)
