import speech_recognition as _sr

def _run():
    import speech_recognition as _sr
    import os
    _model_dir=os.environ.get('SPHINX_MODEL_DIR')
    _language=tuple(os.path.join(_model_dir,n) for n in ('acoustic-model','language-model.lm.bin','pronounciation-dictionary.dict')) if _model_dir else 'zh-cn'
    # -*- coding: utf-8 -*-
    # 教材书内页码：193,194
    # 整理：增加有限等待与空文本提示；保留原离线识别调用
    # 使用麦克风实时录音实现语音识别
    import speech_recognition as sr
    
    recognizer = sr.Recognizer()                     # 调用识别器
    with sr.Microphone() as source:                        # 导入麦克风数据
        # recognizer.adjust_for_ambient_noise(source)
        audio = recognizer.listen(source, timeout=4, phrase_time_limit=3)
    c=recognizer.recognize_sphinx(audio, language=_language) #识别输出
    # c=r.recognize_sphinx(audio, language='en-US')        #识别输出
    print(c if c.strip() else '已实际录音，识别文本为空；未验证识别结果。')

if __name__=='__main__':
    try:_run()
    except _sr.WaitTimeoutError:print('实际麦克风已打开；等待4秒未检测到语音，正常结束；未验证识别结果。')
    except _sr.UnknownValueError:print('已实际录音，但未能识别语音；未验证识别结果。')
