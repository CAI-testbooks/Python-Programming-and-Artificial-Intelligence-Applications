# -*- coding: utf-8 -*-
# 教材书内页码：204,205
# 整理：无逻辑修改
import pyttsx3

def pyttsx3_debug(text,language,rate,volume,filename,sayit=0):
    # 参数说明: 六个重要参数,分别是阅读的文字、语言(0-英文/1-中文)、语速、音量(0-1)、 保存的文件名(以.mp3收尾)、是否发言(0为否；1为是)

    engine = pyttsx3.init()                        # 初始化语音引擎
    engine.setProperty('rate', rate)               # 设置语速
    # 速度调试结果: 50为戏剧化地慢，200为正常，350为用心听小说，500为敷衍了事
    engine.setProperty('volume', volume)           # 设置音量
    voices = engine.getProperty('voices')          # 获取当前语音的详细信息
    if int(language)==0:
        engine.setProperty('voice', voices[0].id)  # 设置第一个语音合成器 # 改变索引，改变声音。0为中文，1为英文(只有这两个选择)
    elif int(language)==1:
        engine.setProperty('voice', voices[1].id)
    if int(sayit)==1:
        engine.say(text)                           # pyttsx3->将结果念出来
    elif int(sayit)==0:
        print("那我就不念了哈")
    engine.save_to_file(text, filename)            # 保存音频文件
    print(filename,"保存成功")
    engine.runAndWait()                            # pyttsx3结束语句(必须加)
    engine.stop()                                  # pyttsx3结束语句(必须加)
pyttsx3_debug(text="我是pyttsx3, 初次见面, 给您拜个早年",language=0,rate=200, volume=0.9,filename="ptttsx3中文测试.mp3",sayit=1)
pyttsx3_debug(text="I'm fake Siri, your smart voice Manager",language=1, rate=200,volume=0.9,filename="ptttsx3英文测试.mp3",sayit=1)
