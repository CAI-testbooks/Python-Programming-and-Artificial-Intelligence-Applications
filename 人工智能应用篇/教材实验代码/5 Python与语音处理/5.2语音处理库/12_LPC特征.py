# -*- coding: utf-8 -*-
# 教材书内页码：187,188
# 整理：去除LPC调用多余的“, p=10)”；补充属性函数调用以验证函数体
import pyAudioKits.audio as ak
import pyAudioKits.analyse as aly

# 获取音频并转换成audioFrames对象
audio = ak.read_Audio("record.wav")
audioFrames=audio.framing(frameDuration=0.03,overlapRate=0.5,window=None)

def get_attribute():
    # 获取音频属性
    duration = audioFrames.getDuration()       # 获取原始音频的持续时间（s），为浮点数
    samples_count = len(audioFrames)           # 获取原始音频的样本数，为整数
    sr = audioFrames.sr                        # 获取原始音频的采样率，为整数
    frame_count = audioFrames.getFrameCount()  # 获取帧的数量，为整数
    frame_length = audioFrames.getFrameLength() # 获取每一帧的样本数，为整数
    print(duration,samples_count,sr,frame_count,frame_length)

    frame_count, frame_length = audioFrames.shape # 同时获得帧的数量和每一帧的样本数量
    print(frame_count,frame_length)

es, ws = aly.LPC(input=audioFrames, p=10) # 提取音频LPC特征
print(len(es),len(ws))

get_attribute()
