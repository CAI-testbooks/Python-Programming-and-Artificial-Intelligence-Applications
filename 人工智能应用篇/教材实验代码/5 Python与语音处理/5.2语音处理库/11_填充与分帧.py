# -*- coding: utf-8 -*-
# 教材书内页码：181
# 整理：将错误变量directaudio.paddingion改为direction
import pyAudioKits.audio as ak

def padded(direction,audioDuration):
    audio = ak.read_Audio(direction)                       # 获取音频文件
    audio_padded = audio.padding(audioDuration, start = 0) # 对音频进行零填充
    audio_padded.sound()
padded("record.wav",5.0)

def add_frame(direction):
    audio = ak.read_Audio(direction)          # 获取音频文件
    audioFrames=audio.framing(frameDuration=0.03,overlapRate=0.5,window=None) # 为音频分帧、加窗
add_frame("record.wav")
