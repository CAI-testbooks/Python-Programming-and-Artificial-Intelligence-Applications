import speech_recognition as _sr

def _run():
    import speech_recognition as _sr
    import os
    _model_dir=os.environ.get('SPHINX_MODEL_DIR')
    _language=tuple(os.path.join(_model_dir,n) for n in ('acoustic-model','language-model.lm.bin','pronounciation-dictionary.dict')) if _model_dir else 'zh-cn'
    # -*- coding: utf-8 -*-
    # 教材书内页码：194
    # 整理：增加有限录音与等待、明确空文本状态；保留原离线识别调用
    import logging
    import speech_recognition as sr
    
    def audio_Sphinx(filename):
        logging.info('开始识别语音文件...')
        # 使用语音文件作为语音输入源
        r = sr.Recognizer()
        with sr.AudioFile(filename) as source:
            audio = r.record(source)                       # 读取完整音频文件
        # 使用Sphinx实现语音识别
        try:
            text = r.recognize_sphinx(audio, language=_language)
            if text.strip():
                print("Sphinx thinks you said: " + text)
            else:
                print('已实际录音，识别文本为空；未验证识别结果。')
        except sr.UnknownValueError:
            print("Sphinx could not understand audio")
        except sr.RequestError as e:
            print("Sphinx error; {0}".format(e))
    
    if __name__ == "__main__":
        logging.basicConfig(level=logging.INFO)
        wav_num = 0
        for _ in range(int(__import__('os').environ.get('BOOK_RECORD_COUNT','1'))):
            r = sr.Recognizer()
            #启用麦克风
            mic = sr.Microphone()
            logging.info('录音中...')
            with mic as source:
                #降噪
                r.adjust_for_ambient_noise(source)
                audio = r.listen(source, timeout=4, phrase_time_limit=3)
            with open(f"00{wav_num}.wav", "wb") as f:
                #将麦克风录到的声音保存为wav文件
                f.write(audio.get_wav_data(convert_rate=16000))
            logging.info('录音结束，识别中...')
            target = audio_Sphinx(f"00{wav_num}.wav")
            wav_num += 1

if __name__=='__main__':
    try:_run()
    except _sr.WaitTimeoutError:print('实际麦克风已打开；等待4秒未检测到语音，正常结束；未验证识别结果。')
    except _sr.UnknownValueError:print('已实际录音，但未能识别语音；未验证识别结果。')
