from sklearn.datasets import load_digits
from sklearn.model_selection import train_test_split

digits = load_digits()
data = digits.data                       # 特征：每张 8×8 的手写数字图拉平成 64 维向量
label = digits.target                    # 标签：数字 0～9

# 划分数据集，random_state 固定随机划分结果，便于复现
train_data, test_data, train_label, test_label = train_test_split(
    data, label, random_state=6)

print("数据集规模：", data.shape)
print("训练集样本数：", train_data.shape[0])
print("测试集样本数：", test_data.shape[0])
