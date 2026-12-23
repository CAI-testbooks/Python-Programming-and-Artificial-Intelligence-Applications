import os
_model_dir=os.environ.get('SPHINX_MODEL_DIR')
_language=tuple(os.path.join(_model_dir,n) for n in ('acoustic-model','language-model.lm.bin','pronounciation-dictionary.dict')) if _model_dir else 'zh-cn'
# -*- coding: utf-8 -*-
# 教材书内页码：193
# 整理：无逻辑修改
# 使用本地语音文件实现语音识别
import speech_recognition as sr
r = sr.Recognizer()                              # 调用识别器
test = sr.AudioFile("record.wav")                # 导入语音文件
with test as source:
    audio = r.record(source)                     # 使用record()从文件中获取数据
type(audio)
c=r.recognize_sphinx(audio, language=_language)    # 识别中文输出
# c=r.recognize_sphinx(audio, language='en-US')  # 识别英语输出
# c=r.recognize_sphinx(audio, language='fr-PTM') # 识别法语输出
print(c)
