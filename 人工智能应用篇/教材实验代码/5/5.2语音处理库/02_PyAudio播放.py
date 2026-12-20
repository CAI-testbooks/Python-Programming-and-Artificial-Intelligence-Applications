# -*- coding: utf-8 -*-
# 教材书内页码：174,175,176
# 整理：补回共享参数和导入；删除循环前重复读取，避免跳过第一块
import pyaudio
import wave

# 定义音频流的基本参数
CHUNK = 1024                           # 每个读/写块的帧数（样本点数），音频数据块的大小
FORMAT = pyaudio.paInt16               # 音频格式，这里使用16位整型
CHANNELS = 2                           # 声道数，1表示单声道，2表示立体声
RATE = 44100                           # 采样率，即每秒采集的声音样本数
RECORD_SECONDS = 5                     # 录制时长，单位为s
WAVE_OUTPUT_FILENAME = "output.wav"    # 输出的wav文件名
WAVE_INPUT_FILENAME = "output.wav"     # 输入的wav文件名，这里与输出相同，用于播放 刚录制的音频

def record():
    p = pyaudio.PyAudio()              # 创建一个PyAudio实例

    # 打开音频流
    stream = p.open(format=FORMAT,     # 设置音频格式
                    channels=CHANNELS, # 设置声道数
                    rate=RATE,         # 设置采样率
                    input=True,        # 设置输入模式
                    frames_per_buffer=CHUNK)  # 设置每次读取的帧数

    print("* recording")               # 提示开始录音

    frames = []                                 # 用于存储音频帧

    # 循环读取音频数据
    for i in range(0, int(RATE / CHUNK * RECORD_SECONDS)):
        data = stream.read(CHUNK)               # 从音频流中读取指定数量的数据
        frames.append(data)                     # 将读取的数据添加到frames列表中

    print("* done recording")                   # 提示录音结束

    # 清理工作
    stream.stop_stream()                        # 停止音频流
    stream.close()                              # 关闭音频流
    p.terminate()                               # 终止PyAudio实例

    # 保存音频文件
    wf = wave.open(WAVE_OUTPUT_FILENAME, 'wb')  # 以二进制写模式打开文件
    wf.setnchannels(CHANNELS)                   # 设置声道数
    wf.setsampwidth(p.get_sample_size(FORMAT))  # 设置采样宽
    wf.setframerate(RATE)                       # 设置采样率
    wf.writeframes(b''.join(frames))            # 写入音频帧
    wf.close()                                  # 关闭文件

'''
保持上面原有代码不变
'''
def play():
    chunk = CHUNK                               # 读取和写入的块大小
    wf = wave.open(WAVE_INPUT_FILENAME, 'rb')   # 以二进制读模式打开文件
    p = pyaudio.PyAudio()                       # 创建一个PyAudio实例

    # 打开音频流
    stream = p.open(format=p.get_format_from_width(wf.getsampwidth()), # 根据文件的采样宽度设置音频格式
                    channels=wf.getnchannels(),    # 根据文件设置声道数
                    rate=wf.getframerate(),        # 根据文件设置采样率
                    output=True)                   # 设置为输出模式

    # 在循环中读取，避免跳过首个音频块

    # 循环，直到没有更多数据可读
    while True:
        data = wf.readframes(chunk)                # 读取下一个块的数据
        if data == b"":                            # 如果读取的数据为空，则停止
            break
        stream.write(data)                         # 将数据写入音频流

    # 清理工作
    stream.stop_stream()                           # 停止音频流
    stream.close()                                 # 关闭音频流
    p.terminate()                                  # 终止PyAudio实例
    print('play函数结束！')

if __name__ == '__main__':
    play()                                         # 调用play函数播放录音
