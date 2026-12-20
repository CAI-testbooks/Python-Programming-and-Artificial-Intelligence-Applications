from sklearn.datasets import load_digits
from sklearn.model_selection import train_test_split
from sklearn.neighbors import KNeighborsClassifier
from sklearn.metrics import (accuracy_score, precision_score, recall_score, f1_score,
                             classification_report, confusion_matrix)

# ---- 准备数据与预测结果（教材 1.3.1 的内容）----
digits = load_digits()
train_data, test_data, train_label, test_label = train_test_split(
    digits.data, digits.target, random_state=6)
model = KNeighborsClassifier(n_neighbors=10)
model.fit(train_data, train_label)
predicted = model.predict(test_data)

# ---- 计算分类评估指标 ----
accuracy = accuracy_score(test_label, predicted)
precision = precision_score(test_label, predicted, average='weighted')
recall = recall_score(test_label, predicted, average='weighted')
f1 = f1_score(test_label, predicted, average='weighted')

print(f"Accuracy: {accuracy:.4f}")
print(f"Precision: {precision:.4f}")
print(f"Recall: {recall:.4f}")
print(f"F1 Score: {f1:.4f}")

# 补充：教材导入了混淆矩阵和分类报告却未使用，这里打印出来便于对照各项指标
print("\n混淆矩阵：\n", confusion_matrix(test_label, predicted))
print("\n分类报告：\n", classification_report(test_label, predicted, digits=4))
