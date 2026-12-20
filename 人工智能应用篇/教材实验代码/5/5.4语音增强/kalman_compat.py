# 基于pyAudioKits 1.0.6 augment.kalmanFilter的局部兼容修复。
# 保留Kalman预测/更新公式；修正逐帧LPC方向、帧末尾填充空间、写回位置及最终裁剪。
import numpy as np
from pyAudioKits.audio.audio import Audio,srJudge
from pyAudioKits.analyse.modelBasedAnalyse import LPC,LPC1time
def kalman_filter_compatible(input,noise,numIter=7,p=20, frameDuration = 0.05):
    """Using Kalman filtering to reduce noise. 

    input: An Audio object of signal + noise.
    noise: An Audio object of estimate noise.   
    numIter: Iterating times. 
    p: Orders. 
    frameDuration: A float object for the duration of each frame (seconds) or a int object for the length of each fram (sample points). 

    return: An Audio object of filtered signal. 
    """    
    srJudge(input, noise)
    original_length = len(input.samples)
    frame_samples = int(frameDuration * input.sr) if isinstance(frameDuration, float) else int(frameDuration)
    if original_length < p or frame_samples <= p:
        raise ValueError('输入及帧长度必须满足LPC阶数要求')
    padding = (-original_length) % frame_samples
    working = Audio(np.pad(input.samples, (0, padding)), input.sr)
    f = working.framing(frame_samples, 0)
    framedSignal=f.samples
    H=np.zeros([1,p])
    H[0,-1]=1
    H=np.asmatrix(H)
    R = np.var(noise.samples)
    # AudioFrames.samples为(帧数, 每帧采样点数)，逐行计算LPC。
    pairs = [LPC1time(row, p) for row in framedSignal]
    Q = [pair[0] for pair in pairs]
    lpcs = [pair[1] for pair in pairs]
    errCov = np.asmatrix(R * np.eye(p))
    output = np.zeros(framedSignal.shape[0] * framedSignal.shape[1])
    output[0:p] = input.samples[0 : p]
    estOutput = np.asmatrix(input.samples[:p][:,None])
    part1=np.eye(p-1)
    part0=np.zeros([p-1,1])
    part=np.concatenate([part0,part1],axis=1)
    w=framedSignal.shape[1]
    for k in range(framedSignal.shape[0]):
        oldOutput = estOutput
        if k == 0:
            iiStart = p
        else:
            iiStart = 0
        for iter in range(numIter):
            A=np.asmatrix(np.concatenate([part,np.flip(-lpcs[k])[None]],axis=0))
            for ii in range(iiStart,w):
                aheadEstOutput = A * estOutput
                aheadErrCov  = A * errCov * A.T + H.T * Q[k] * H
                K = (aheadErrCov * H.T) / (H * aheadErrCov * H.T + R)
                estOutput = aheadEstOutput + K * (framedSignal[k, ii] - H * aheadEstOutput)
                index = k * w + ii + 1
                output[index - p  : index] = np.squeeze(estOutput)
                errCov  = (np.asmatrix(np.eye(p)) - K * H) * aheadErrCov
            if iter < numIter-1:
                estOutput = oldOutput
            Q[k],lpcs[k] = LPC1time(output[k * w  : (k+1) * w], p)
    f1=Audio(output[:len(input.samples)],input.sr)
    return f1
