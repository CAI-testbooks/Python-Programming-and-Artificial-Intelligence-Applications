from sklearn.datasets import load_digits
from sklearn.model_selection import train_test_split
from sklearn.neighbors import KNeighborsClassifier

digits = load_digits()
train_data, test_data, train_label, test_label = train_test_split(
    digits.data, digits.target, random_state=6)

# 训练模型
model = KNeighborsClassifier(n_neighbors=10)
model.fit(train_data, train_label)

"""
函数原型
sklearn.neighbors.KNeighborsClassifier(
    n_neighbors=5, weights='uniform', algorithm='auto', leaf_size=30,
    p=2, metric='minkowski', metric_params=None, n_jobs=None)
"""

print("KNN 模型训练完成，邻居数 K =", model.n_neighbors)
print("训练集上的准确率：%.4f" % model.score(train_data, train_label))
