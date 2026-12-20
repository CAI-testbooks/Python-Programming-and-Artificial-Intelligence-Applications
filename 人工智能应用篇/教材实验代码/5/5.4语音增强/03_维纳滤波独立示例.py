# -*- coding: utf-8 -*-
# 教材书内页码：199
# 整理：将作者本机子目录路径改为同目录test.wav
import pyAudioKits.audio as ak
import pyAudioKits.analyse as aly
import pyAudioKits.algorithm as alg
import matplotlib.pyplot  as plt

# 设置中文字体
plt.rcParams['font.sans-serif'] = ['SimHei']  # 'SimHei'是黑体的字体名称
plt.rcParams['axes.unicode_minus'] = False    # 正确显示负号

def show_wiener(f):
    # 绘制维纳滤波后的音频波形图
    plt.ylabel('Amplitude')
    plt.title('维纳滤波波形图')
    f.plot(imgPath='波形图-维纳滤波.png')
    aly.FFT(f.framing()).plot(freq_scale="mel", plot_type="dB",imgPath= '频率图-维纳滤波.png')

def show_kalman(f):
    # 绘制卡尔曼滤波后的音频波形图
    plt.ylabel('Amplitude')
    plt.title('卡尔曼滤波波形图')
    f.plot(imgPath='波形图-卡尔曼滤波.png')
    aly.FFT(f.framing()).plot(freq_scale="mel", plot_type="dB",imgPath= '频率图-卡尔曼滤波.png')


if __name__=='__main__':
    s=ak.read_Audio('test.wav')
    f=s.addWgn(10)
    f2=alg.wienerFilter(f,s)
    show_wiener(f2)
