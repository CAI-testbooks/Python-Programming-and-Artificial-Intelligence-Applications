# -*- coding: utf-8 -*-
# 教材书内页码：179,180
# 整理：补齐教材要求的两个音频对象；省略列表改为实际两项
import pyAudioKits.audio as ak
import numpy as np
audio1=ak.create_Single_Freq_Audio(0.2,220,16000,1)
audio2=ak.create_Single_Freq_Audio(0.1,440,16000,1)
import pyAudioKits.audio as ak
'''
上面已经保存音频
'''
audio = ak.concatenate(lis = [audio1,audio2]) # 连接
audio = ak.synthesis(lis = [audio1,audio2])   # 合成
print('连接和合成完成',audio.getDuration())
