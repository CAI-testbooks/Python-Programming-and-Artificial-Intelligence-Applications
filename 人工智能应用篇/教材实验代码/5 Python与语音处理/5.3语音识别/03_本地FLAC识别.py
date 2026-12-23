import os
_model_dir=os.environ.get('SPHINX_MODEL_DIR')
_language=tuple(os.path.join(_model_dir,n) for n in ('acoustic-model','language-model.lm.bin','pronounciation-dictionary.dict')) if _model_dir else 'zh-cn'
# -*- coding: utf-8 -*-
# 教材书内页码：193
# 整理：无逻辑修改
# 使用本地语音文件实现语音识别
import speech_recognition as sr

# 保证在保存这个代码的文件夹下存在语音文件
from os import path
# AUDIO_FILE = path.join(path.dirname(path.realpath(__file__)), "english.wav")
# AUDIO_FILE = path.join(path.dirname(path.realpath(__file__)), "french.aiff")
AUDIO_FILE = path.join(path.dirname(path.realpath(__file__)), "chinese.flac")

# 使用语音文件作为语音输入源
r = sr.Recognizer()
with sr.AudioFile(AUDIO_FILE) as source:
    audio = r.record(source)  # 读取完整音频文件

# 使用Sphinx实现语音识别
try:
    print("Sphinx thinks you said " + r.recognize_sphinx(audio, language=_language))
except sr.UnknownValueError:
    print("Sphinx could not understand audio")
except sr.RequestError as e:
    print("Sphinx error; {0}".format(e))
