# -*- coding: utf-8 -*-
# 教材书内页码：176,177
# 整理：去除行号、恢复排版；保留教材逻辑
import pyAudioKits.record as rec

def my_record(rate=16000,recordSeconds=3,channels=1):
    print("please say something")
    audio= rec.record(rate,recordSeconds,channels) # 录制音频
    audio.save(direction = "record_microphone.wav")           # 保存音频

my_record()
