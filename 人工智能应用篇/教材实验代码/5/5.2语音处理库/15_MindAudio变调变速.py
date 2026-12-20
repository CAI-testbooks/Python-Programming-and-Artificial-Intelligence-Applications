# -*- coding: utf-8 -*-
# 教材书内页码：183
# 整理：保留原文
import mindaudio.data.io as io
import mindaudio.data.augment as augment
import numpy as np

def change_audio():
    # 读取音频
    waveform, sr_old = io.read('record.wav')
    # 对音频变调
    hift_waveform = augment.pitch_shift(waveform, sr=16000, n_steps=4)
    # 对音频变速
    perturbed_mindaudio = augment.speed_perturb(waveform, orig_freq=16000, speeds=[90])
    # 时间上拉伸或压缩音频
    audio_fast = augment.time_stretch(waveform, rate=2.0)

if __name__ == '__main__':
    change_audio()
