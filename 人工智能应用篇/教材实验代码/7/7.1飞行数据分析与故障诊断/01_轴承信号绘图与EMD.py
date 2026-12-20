# -*- coding: utf-8 -*-
# 教材书内页码：247,248,249,251
# 整理：无逻辑修改
from scipy.io import loadmat
import numpy as np
import matplotlib.pyplot as plt
import matplotlib
matplotlib.rc("font", family='Microsoft YaHei')

# 读取MAT文件
data1 = loadmat('0_0.mat')  # 正常信号
data2 = loadmat('21_1.mat') # 内圈
data3 = loadmat('21_2.mat') # 滚珠
data4 = loadmat('21_3.mat') # 外圈


# 读取驱动端加速度数据
data_list1 = data1['X097_DE_time'].reshape(-1)
data_list2 = data2['X209_DE_time'].reshape(-1)
data_list3 = data3['X222_DE_time'].reshape(-1)
data_list4 = data4['X234_DE_time'].reshape(-1)
# 设定窗口大小
time_step= 1024
# 取每个数据序列的前1024个样本值，确保数据在一致的窗口长度上进行处理
data_list1 = data_list1[0:time_step]
data_list2 = data_list2[0:time_step]
data_list3 = data_list3[0:time_step]
data_list4 = data_list4[0:time_step]


# 生成时间序列索引
x_list = [x for x in range(time_step)]
# 创建图形窗口
plt.figure(figsize=(20,10))
# 绘制四个子图
plt.subplot(2,2,1)
plt.plot(data_list1)
plt.title('正常状态')
plt.subplot(2,2,2)
plt.plot(data_list2)
plt.title('内圈故障')
plt.subplot(2,2,3)
plt.plot(data_list3)
plt.title('滚珠故障')
plt.subplot(2,2,4)
plt.plot(data_list4)
plt.title('外圈故障')
plt.show()


import numpy as np
import matplotlib.pyplot as plt
from PyEMD import EMD
# 生成时间轴
t = np.linspace(0, 1, time_step)
# 定义信号数据
data = np.array(data_list1)
# 创建EMD对象
emd = EMD()
# 对信号进行经验模态分解
IMFs = emd(data, max_imf = 10)
# 绘制原始信号和IMF
plt.figure(figsize=(15,10))
plt.subplot(len(IMFs)+1, 1, 1)
plt.plot(t, data, 'r')
plt.title("原始信号", fontsize=10)

for num, imf in enumerate(IMFs):
    plt.subplot(len(IMFs)+1, 1, num+2)
    plt.plot(t, imf)
    plt.title("IMF "+str(num+1), fontsize=10)

plt.subplots_adjust(hspace=0.4, wspace=0.2)
plt.show()
