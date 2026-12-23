# -*- coding: utf-8 -*-
# 教材书内页码：192
# 整理：无逻辑修改
import speech_recognition as sr
print(sr.__version__) # 打印版本信息
# 打印麦克风的特定于硬件的索引
for index, name in enumerate(sr.Microphone.list_microphone_names()):
    print("Microphone with name \"{1}\" found for `Microphone(device_index={0})`". format(index, name))
