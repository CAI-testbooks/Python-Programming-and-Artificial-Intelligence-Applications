# 教材书内p180—181；拆分独立播放，处理操作不变。
import pyAudioKits.audio as ak
audio=ak.read_Audio('record.wav')
result=audio.resample(12000)
result.sound()
print('实际处理完成',result.sr,len(result))
