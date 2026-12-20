# -*- coding: utf-8 -*-
# 教材书内页码：208,209
# 整理：无逻辑修改
import wave

def pcm2wav(pcm_file, wav_file, channels=1, bits=16, sample_rate=16000):
    # 打开PCM文件
    pcmf = open(pcm_file, 'rb')
    pcmdata = pcmf.read()
    pcmf.close()
    # 打开将要写入的WAV文件
    wavfile = wave.open(wav_file, 'wb')
    # 设置声道数
    wavfile.setnchannels(channels)
    # 设置采样位宽
    wavfile.setsampwidth(bits // 8)
    # 设置采样率
    wavfile.setframerate(sample_rate)
    # 写入data部分
    wavfile.writeframes(pcmdata)
    wavfile.close()

if __name__ == "__main__":
    pcm2wav("demo.pcm", "demo.wav")
