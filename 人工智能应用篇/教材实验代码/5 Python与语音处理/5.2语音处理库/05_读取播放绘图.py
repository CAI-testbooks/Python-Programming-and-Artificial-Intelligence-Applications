# -*- coding: utf-8 -*-
# 教材书内页码：177
# 整理：去除行号、恢复排版；保留教材逻辑
import pyAudioKits.audio as ak

def play(direction):
    audio = ak.read_Audio(direction = direction) # 读取文件信息
    audio.sound()                                # 播放音频
    audio.plot(start=0, end=None, ylim=None, ax=None, imgPath=None, xlabel="t/s") # 绘制音频

play("record.wav")                               # 播放本地的音频文件
