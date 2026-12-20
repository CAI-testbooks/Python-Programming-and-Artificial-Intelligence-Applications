from time import time

import numpy as np
from scipy.stats import randint
from sklearn.datasets import load_digits
from sklearn.model_selection import GridSearchCV, RandomizedSearchCV
from sklearn.neighbors import KNeighborsClassifier

# 导入数据（只取前 3 类，缩小搜索规模）
X, y = load_digits(return_X_y=True, n_class=3)
# 构建分类模型
clf = KNeighborsClassifier(n_neighbors=10)

# 指定要从中采样的参数和分布
# 随机搜索参数
param_dist = {
    'n_neighbors': randint(1, 20),
    'weights': ['uniform', 'distance']
}
# 网格搜索参数
param_grid = {
    'n_neighbors': [1, 3, 5, 7, 9],
    'weights': ['uniform', 'distance']
}


# 用来报告最好结果
def report(results, n_top=3):
    for i in range(1, n_top + 1):
        candidates = np.flatnonzero(results["rank_test_score"] == i)
        for candidate in candidates:
            print("Model with rank: {0}".format(i))
            print(
                "Mean validation score: {0:.3f} (std: {1:.3f})".format(
                    results["mean_test_score"][candidate],
                    results["std_test_score"][candidate],
                )
            )
            print("Parameters: {0}".format(results["params"][candidate]))
            print("")


# -------------------- 随机搜索 ----------------------
n_iter_search = 15
random_search = RandomizedSearchCV(
    clf, param_distributions=param_dist, n_iter=n_iter_search
)
start = time()
random_search.fit(X, y)
print(
    "RandomizedSearchCV took %.2f seconds for %d candidates parameter settings."
    % ((time() - start), n_iter_search)
)
report(random_search.cv_results_)
# ------------------ 随机搜索结束 ---------------------

# -------------------- 网格搜索 -----------------------
grid_search = GridSearchCV(clf, param_grid=param_grid)
start = time()
grid_search.fit(X, y)
print(
    "GridSearchCV took %.2f seconds for %d candidates parameter settings."
    % ((time() - start), len(grid_search.cv_results_["params"]))
)
report(grid_search.cv_results_)
# ----------------- 网格搜索结束 -----------------------
