from sklearn.datasets import load_digits
from sklearn.model_selection import train_test_split
from sklearn import svm

digits = load_digits()
train_data, test_data, train_label, test_label = train_test_split(
    digits.data, digits.target, random_state=6)

model = svm.SVC()

"""
函数原型
class sklearn.svm.SVC(
    *, C=1.0, kernel='rbf', degree=3, gamma='scale', coef0=0.0, shrinking=True,
    probability=False, tol=0.001, cache_size=200, class_weight=None, verbose=False,
    max_iter=-1, decision_function_shape='ovr', break_ties=False, random_state=None)
"""

model.fit(train_data, train_label)
print("SVM 测试集准确率：%.4f" % model.score(test_data, test_label))
