from sklearn.datasets import load_digits
from sklearn.model_selection import train_test_split
from sklearn.neighbors import KNeighborsClassifier

digits = load_digits()
train_data, test_data, train_label, test_label = train_test_split(
    digits.data, digits.target, random_state=6)
model = KNeighborsClassifier(n_neighbors=10)
model.fit(train_data, train_label)

# 在测试集上预测
predicted = model.predict(test_data)
correct_number = 0
# 输出预测结果
for prediction, label in zip(predicted, test_label):
    print("预测：%d, 真实：%d" % (prediction, label))
    if prediction == label:
        correct_number += 1

print("正确率为：%f" % (correct_number / len(test_data)))
