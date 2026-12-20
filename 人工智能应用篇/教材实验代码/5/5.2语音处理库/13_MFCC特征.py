# -*- coding: utf-8 -*-
# 教材书内页码：190
# 整理：去除行号、恢复排版；保留教材逻辑
import pyAudioKits.audio as ak
import pyAudioKits.analyse as aly

audio = ak.read_Audio("record.wav")          # 获取音频

mfcc_feats = aly.MFCC(input=audio,p=13,diff1=True,diff2=True,energy=True, frameDuration = 0.03, overlapRate = 0.5) # 提取MFCC特征
print(mfcc_feats.shape)
