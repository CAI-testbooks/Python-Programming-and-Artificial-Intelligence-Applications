# -*- coding: utf-8 -*-
# 教材书内页码：197
# 整理：补齐三处回调调用参数；绘图函数使用形参f
import pyAudioKits.audio as ak
import pyAudioKits.analyse as aly
import pyAudioKits.algorithm as alg
import matplotlib.pyplot  as plt
# 设置中文字体
plt.rcParams['font.sans-serif'] = ['SimHei']  # 'SimHei'是黑体的字体名称
plt.rcParams['axes.unicode_minus'] = False    # 正确显示负号

def show_recent(s):
    # 绘制原始音频波形图
    plt.ylabel('Amplitude')                   # 修改纵坐标名字
    plt.title('原始音频波形图')                 # 添加标题
    s.plot(imgPath='波形图-原始音频.png')        # 绘制图形
    aly.FFT(s.framing()).plot(freq_scale="mel", plot_type="dB",imgPath= '频率图-原始音频.png')

def show_addwgn(f):
    # 绘制加噪后的音频波形图
    plt.ylabel('Amplitude')
    plt.title('加噪音频波形图')
    f.plot(imgPath='波形图-加噪音频.png')
    aly.FFT(f.framing()).plot(freq_scale="mel", plot_type="dB",imgPath= '频率图-加噪音频.png')

def show_specSubstract(f):
    # 绘制谱减法后的音频波形图
    plt.ylabel('Amplitude')
    plt.title('谱减法波形图')
    f.plot(imgPath='波形图-谱减法.png')
    aly.FFT(f.framing()).plot(freq_scale="mel", plot_type="dB",imgPath= '频率图-谱减法.png')

if __name__ == '__main__':
    # 读取测试音频
    s = ak.read_Audio("test.wav")
    # 加上噪声
    f = s.addWgn(10)
    # 谱减法降噪
    f1=alg.specSubstract(f,f[f.getDuration()-0.3:])

    show_recent(s)
    show_addwgn(f)
    show_specSubstract(f1)
