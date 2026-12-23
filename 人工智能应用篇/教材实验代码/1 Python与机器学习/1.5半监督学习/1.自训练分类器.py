import numpy as np
from sklearn.datasets import load_digits
from sklearn.model_selection import train_test_split
from sklearn.semi_supervised import SelfTrainingClassifier
from sklearn.neighbors import KNeighborsClassifier
from sklearn.metrics import accuracy_score

# 1. 加载数据集
digits = load_digits()
X, y = digits.data, digits.target

# 2. 制作标注数据和未标注数据
# 将部分标签设置为 -1（表示未标注）
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.5, random_state=42)

# 设置 80% 的训练集为未标注数据
rng = np.random.RandomState(42)
mask_unlabeled = rng.rand(len(y_train)) < 0.8
y_train_unlabeled = y_train.copy()
y_train_unlabeled[mask_unlabeled] = -1      # -1 表示未标注数据

print(f"标注数据比例: {np.mean(y_train_unlabeled != -1):.2%}")

# 3. 定义基础分类器（KNN）和自训练分类器
base_classifier = KNeighborsClassifier(n_neighbors=3)
try:
    # scikit-learn 1.6 起参数 base_estimator 更名为 estimator
    self_training_model = SelfTrainingClassifier(
        estimator=base_classifier, criterion='k_best', k_best=50)
except TypeError:
    self_training_model = SelfTrainingClassifier(
        base_estimator=base_classifier, criterion='k_best', k_best=50)

"""
函数原型（scikit-learn 1.6 之前）
sklearn.semi_supervised.SelfTrainingClassifier(
    base_estimator, *, threshold=0.75, criterion='k_best',
    k_best=10, max_iter=10, verbose=False)
新版写作 SelfTrainingClassifier(estimator=..., ...)
"""

# 4. 使用标注和未标注数据进行训练
self_training_model.fit(X_train, y_train_unlabeled)

# 5. 在测试集上进行评估
y_pred = self_training_model.predict(X_test)
accuracy = accuracy_score(y_test, y_pred)
print(f"自训练模型的准确率: {accuracy:.2%}")
