# -*- coding: utf-8 -*-
# 教材书内页码：185
# 整理：保留原文
import mindaudio.data.io as io
import mindaudio.data.augment as augment
import numpy as np

def add_noise():
    # 读取音频
    waveform, sr_old = io.read('record.wav')
    # 创建噪声音频文件
    samples = (np.random.rand(len(waveform)) - 0.5).astype(np.float32)
    io.write('background_noise.wav', samples, sr_old)
    # 噪声音频文件路径列表(也可以是引用路径)
    background_list = ['background_noise.wav']
    # 添加噪声
    noise_added_samples = augment.add_noise(waveform, background_list, 3, 30)

if __name__ == '__main__':
    add_noise()
