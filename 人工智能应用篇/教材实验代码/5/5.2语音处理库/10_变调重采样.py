# -*- coding: utf-8 -*-
# 教材书内页码：180,181
# 整理：去除行号、恢复排版；保留教材逻辑
import pyAudioKits.audio as ak
from audio_compat import play_audio

def change_audio(direction,dB,newRate,halfSteps):
    audio = ak.read_Audio(direction)      # 获取音频文件
    audio1 = audio.amplify(dB)            # 修改音量大小
    play_audio(audio1)
    audio2 = audio.resample(newRate)      # 修改采样率
    play_audio(audio2)
    audio3 = audio.pitch_shift(halfSteps) # 修改音调大小
    play_audio(audio3)

change_audio("record.wav",10,12000,2)
