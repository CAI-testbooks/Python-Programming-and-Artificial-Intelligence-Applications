# -*- coding: utf-8 -*-
# 教材书内页码：180
# 整理：补齐audio1、audio2、arr和value；沿用原运算顺序
import pyAudioKits.audio as ak
import numpy as np
audio1=ak.create_Single_Freq_Audio(0.2,220,16000,1)
audio2=ak.create_Single_Freq_Audio(0.1,440,16000,1)
arr=np.full_like(audio1.samples,0.2)
value=2.0
'''
确保上面有创建audio对象
'''
audio1=audio1+audio2  # 音频叠加。两个音频应具有相同的长度和采样率
audio1=audio1+arr     # audio对象还可以叠加NumPy数组，其形状应与audio1.samples. shape相同
audio1=audio1-audio2  # 音频减法。两个音频应具有相同的长度和采样率
audio1=audio1-arr     # audio对象还可以减去NumPy数组，其形状应与audio1.samples. shape相同
audio1=audio1*audio2  # 音频调制。两个音频应具有相同的长度和采样率
audio1=audio1*arr     # audio对象也可以通过NumPy数组进行调制，其形状应与audio1. samples.shape相同
audio1=audio1/audio2  # 音频解调。两个音频应具有相同的长度和采样率
audio1=audio1/arr     # audio对象也可以通过NumPy数组进行解调，其形状应与audio1. samples.shape相同
audio1=audio1*value   # 使用乘法放大音频，value为浮点数
audio1=audio1/value   # 使用除法衰减音频，value为浮点数
print('音频运算完成',audio1.samples.shape)
