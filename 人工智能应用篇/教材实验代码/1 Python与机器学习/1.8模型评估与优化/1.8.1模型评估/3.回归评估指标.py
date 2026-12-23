from sklearn.datasets import load_diabetes
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LinearRegression
from sklearn.metrics import mean_squared_error, r2_score, mean_absolute_error
import numpy as np

# ---- 准备数据与回归模型 ----
X, y = load_diabetes(return_X_y=True)
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)
reg = LinearRegression()
reg.fit(X_train, y_train)
model_y_predict = reg.predict(X_test)

# ---- 计算回归评估指标 ----
r2 = r2_score(y_test, model_y_predict)
mae = mean_absolute_error(y_test, model_y_predict)
mse = mean_squared_error(y_test, model_y_predict)
rmse = np.sqrt(mse)          # 补充：均方根误差

print('R2', r2)
print("MAE:", mae)
print("MSE", mse)
print("RMSE:", rmse)
