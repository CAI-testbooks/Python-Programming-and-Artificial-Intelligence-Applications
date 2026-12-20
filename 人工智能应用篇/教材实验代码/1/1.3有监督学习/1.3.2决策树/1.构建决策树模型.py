from sklearn.datasets import load_digits
from sklearn.model_selection import train_test_split
from sklearn.tree import DecisionTreeClassifier

digits = load_digits()
train_data, test_data, train_label, test_label = train_test_split(
    digits.data, digits.target, random_state=6)

model = DecisionTreeClassifier()

"""
函数原型
class sklearn.tree.DecisionTreeClassifier(
    criterion='gini', max_depth=None, min_samples_split=2, min_samples_leaf=1,
    min_weight_fraction_leaf=0.0, max_features=None, random_state=None,
    max_leaf_nodes=None, min_impurity_decrease=0.0, class_weight=None,
    ccp_alpha=0.0, splitter='best')
"""

model.fit(train_data, train_label)
print("决策树测试集准确率：%.4f" % model.score(test_data, test_label))
