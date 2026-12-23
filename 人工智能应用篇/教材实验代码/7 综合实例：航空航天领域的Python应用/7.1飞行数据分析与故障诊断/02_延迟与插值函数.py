# -*- coding: utf-8 -*-
# 教材书内页码：243
# 整理：独立验证原文函数；使用正弦测试输入，不冒充完整飞行日志案例
import numpy as np
from scipy import interpolate
from scipy.fftpack import fft,ifft
from numpy import conj,argmax
def calc_delay(a,b):
    a_fft   = fft(np.hamming(len(a)) *a)   # 对信号a加汉明窗后做傅里叶变换
    b_fft   = fft(np.hamming(len(b)) *b)   # 对信号b加汉明窗后做傅里叶变换
    c       = ifft(a_fft*conj(b_fft))      # 对a和b的频域乘积做逆傅里叶变换
    time_shift  = argmax(abs(c))           # 找到逆变换后峰值的位置，表示时间延迟
    return time_shift

def inter(x):
    tmp_a = np.arange(0,len(x),1)          # 创建原始信号x的索引
    tmp_b = interpolate.interp1d(tmp_a,x)  # 创建插值函数
    y = tmp_b(np.arange(0,len(x)-10,0.1))  # 插值到新的采样点上
    return y

if __name__=='__main__':
    x=np.sin(np.arange(256)*0.1)
    print('相同信号延迟：',calc_delay(x,x))
    print('插值长度：',len(inter(x)))
    assert calc_delay(x,x)==0
