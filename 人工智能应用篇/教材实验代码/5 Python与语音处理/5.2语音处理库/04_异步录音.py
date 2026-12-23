# -*- coding: utf-8 -*-
# 教材书内页码：177
# 整理：补齐rate，并等待1秒后结束录音
import pyAudioKits.record as rec

rate=16000
import time
rec.start_record(rate)                           # 开始录制线程
time.sleep(1)
audio = rec.end_record(rate)                     # 结束录制线程

audio.save('record_async.wav')
print('实际异步录音采样点数：',len(audio))
assert len(audio)>0
