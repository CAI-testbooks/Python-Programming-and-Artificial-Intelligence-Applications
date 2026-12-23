# -*- coding: utf-8 -*-
# 教材书内页码：182,183
# 整理：仅修复write误调用自身
import mindaudio.data.io as io
import numpy as np
import matplotlib.pyplot as plt

def read(file,offset=0.0,duration=None):
    audio_data, sr = io.read(file,offset,duration)

def write(file,sr=44100):
    # 设置模拟的正弦波频率
    fs = 100
    # 创建了1s的时间轴数组
    t = np.linspace(0., 1., sr)
    # 获取最大值作为音频的振幅
    amplitude = np.iinfo(np.int16).max
    # 生成了实际的音频数据，它是基于时间t和给定频率fs的正弦波，乘以最大振幅
    data = amplitude * np.sin(2. * np.pi * fs * t)
    io.write(file, data.astype(np.int16), sr)

if __name__ == '__main__':
    read('record.wav')
    write("example.wav")
