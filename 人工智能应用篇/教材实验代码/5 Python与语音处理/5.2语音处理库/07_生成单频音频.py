# -*- coding: utf-8 -*-
# 教材书内页码：179
# 整理：去除行号、恢复排版；保留教材逻辑
import pyAudioKits.audio as ak

def simulate_audio(amp,freq,sr,time,phase=0):
    audio = ak.create_Single_Freq_Audio(amp,freq,sr,time,phase) # 根据参数模拟音频
    audio.sound()                                            # 播放音频

simulate_audio(1.0,220,16000,1)
