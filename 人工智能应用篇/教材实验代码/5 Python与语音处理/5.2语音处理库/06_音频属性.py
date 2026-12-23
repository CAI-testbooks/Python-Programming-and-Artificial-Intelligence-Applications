# -*- coding: utf-8 -*-
# 教材书内页码：179
# 整理：去除行号、恢复排版；保留教材逻辑
import pyAudioKits.audio as ak
'''
上面已经保存音频
'''
def get_attribute(direction):
    audio = ak.read_Audio(direction = direction)             # 获取音频文件
    duration = audio.getDuration()                           # 获取音频时长
    samples_count = len(audio)                               # 获取音频采样点数
    sr = audio.sr                                            # 获取音频采样率
    print(duration,samples_count,sr)                         # 打印参数

get_attribute("record.wav")
