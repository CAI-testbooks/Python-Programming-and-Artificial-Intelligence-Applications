import numpy as np
import pyaudio
from pyAudioKits.analyse import power

def play_audio(audio):
    """沿用原库的音量限制，直接播放采样数据，避免tmp.wav被占用。"""
    samples=np.ascontiguousarray(np.real(audio.samples),dtype=np.float32)
    audio_power=power(audio)
    if audio_power>0.003:samples=samples/np.sqrt(audio_power/0.003)
    channels=1 if samples.ndim==1 else samples.shape[1]
    device=pyaudio.PyAudio()
    stream=None
    try:
        stream=device.open(format=pyaudio.paFloat32,channels=channels,rate=int(audio.sr),output=True)
        stream.write(samples.tobytes())
    finally:
        if stream is not None:
            stream.stop_stream()
            stream.close()
        device.terminate()
