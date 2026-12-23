import collections
import collections.abc

import matplotlib.pyplot as plt
from sklearn.datasets import load_iris
from sklearn.linear_model import LogisticRegression

# alipy 1.2.5 内部仍引用 Python 3.10 起移除的 collections.Iterable，此处补回别名
if not hasattr(collections, "Iterable"):
    collections.Iterable = collections.abc.Iterable

try:
    from alipy.experiment.al_experiment import AlExperiment
except ImportError:
    raise SystemExit("未安装 ALiPy，请先执行：pip install alipy")

X, y = load_iris(return_X_y=True)
# alipy 默认用 liblinear 求解器，新版 scikit-learn 已不支持它做多分类，这里改用默认的 lbfgs
al = AlExperiment(X, y, model=LogisticRegression(max_iter=1000),
                  stopping_criteria='num_of_queries', stopping_value=50,)
al.split_AL()
al.set_query_strategy(strategy="QueryInstanceUncertainty", measure='least_confident')
al.set_performance_metric('accuracy_score')
al.start_query(multi_thread=True)
al.plot_learning_curve()
plt.show()
