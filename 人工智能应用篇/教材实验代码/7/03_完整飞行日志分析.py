# 教材p240—246；公开BBL替代素材；Python解码适配后保留原分析计算。
import json
from pathlib import Path
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
from scipy import interpolate,signal
from scipy.fftpack import fft,ifft
from numpy import conj,argmax
from mpl_toolkits.axisartist import HostAxes,ParasiteAxes
from blackbox_decoder import FlightLogParser,split_sessions
BASE=Path(__file__).resolve().parent
raw_bytes=(BASE/'flight.bbl').read_bytes()
sessions=split_sessions(raw_bytes)
if not sessions:raise ValueError('未找到有效BBL会话')
parser=FlightLogParser(raw_bytes,*sessions[0])
parser.parse_header();parser.parse_data()
df=pd.DataFrame(parser.main_frames,columns=parser.main_field_names)
if len(df)<512:raise ValueError('有效日志帧数不足')
# 保留真实采样值；仅适配新固件字段名，不把CHIRP调试值冒充未滤波陀螺。
for c in list(df.columns):
    if c=='time':df[' time (us)']=df[c]
    elif c!='loopIteration':df[' '+c]=df[c]
for i in range(3):
    df[f' debug[{i}]']=df[f'gyroUnfilt[{i}]']
if ' rcCommand[3]' not in df:
    throttle=df['setpoint[3]']
    df[' rcCommand[3]']=throttle+1000 if throttle.max()<=1000 else throttle
print('真实解码行数：',len(df),'会话数量：',len(sessions),flush=True)
print('油门范围：',df[' rcCommand[3]'].min(),df[' rcCommand[3]'].max(),flush=True)
export_columns=['loopIteration',' time (us)',' rcCommand[3]']+[f' {name}[{i}]' for name in ('setpoint','gyroADC','debug') for i in range(3)]
df[export_columns].to_csv(BASE/'flight.01.csv',index=False)
loopIteration=df['loopIteration'].values.T
time=df[' time (us)'].values.T
time=time-time[0]
samplingRate=1000000/np.median(np.diff(time))
print('实际采样率：',samplingRate,flush=True)
setpointData  = df[[' setpoint[0]', ' setpoint[1]', ' setpoint[2]']].values.T
gyroADCData   = df[[' gyroADC[0]',  ' gyroADC[1]',  ' gyroADC[2]']].values.T
gyroScaleData = df[[' debug[0]',    ' debug[1]',    ' debug[2]']].values.T
thrData       = df[[' rcCommand[3]']].values.T[0]

def calc_delay(a,b):
    a_fft   = fft(np.hamming(len(a)) *a)   # 对信号a加汉明窗后做傅里叶变换
    b_fft   = fft(np.hamming(len(b)) *b)   # 对信号b加汉明窗后做傅里叶变换
    c       = ifft(a_fft*conj(b_fft))      # 对a和b的频域乘积做逆傅里叶变换
    time_shift  = argmax(abs(c))           # 找到逆变换后峰值的位置，表示时间延迟
    return time_shift

def inter(x):
    tmp_a = np.arange(0,len(x),1)          # 创建原始信号x的索引
    tmp_b = interpolate.interp1d(tmp_a,x)  # 创建插值函数
    y = tmp_b(np.arange(0,len(x)-10,0.1))  # 插值到新的采样点上
    return y

def get_delay(axis, mode, skip_rate):
# 选择轴（roll、pitch、yaw）
    if axis == 'roll':
        ax = 0
    if axis == 'pitch':
        ax = 1
    if axis == 'yaw':
        ax = 2
# 选择信号（filter模式和io模式）
    if mode == 'filter':
        ip = gyroScaleData[ax]
        op = gyroADCData[ax]
    if mode == 'io':
        ip = setpointData[ax]
        op = gyroADCData[ax]
# 计算整个信号的延迟作为参考值
    ov_delay = calc_delay(op,ip)
# 初始化数组thr_delay和thr_count，分别记录不同油门范围的延迟和计数
    thr = thrData
    buffer_size = 256
    thr_delay = np.zeros(100, dtype=np.float64)
    thr_count = np.zeros(100, dtype=np.int32)
# 分段处理信号，遍历ip信号，根据buffer_size分成多个小段，计算每段的平均油门值avgThr （以10为步长，范围为0到99）
    for i in range(0, len(ip)-buffer_size, int(skip_rate*buffer_size)):
        idx = i
        avgThr = int(np.sum(thr[idx:idx+buffer_size])/buffer_size/10) - 100
        if avgThr < 0:
            avgThr = 0
        if avgThr > 99:
            avgThr = 99
# 插值与延迟计算
        inter_ip = inter(ip[idx:idx+buffer_size])  # 对输入信号进行插值
        inter_op = inter(op[idx:idx+buffer_size])  # 对输出信号进行插值
        tmp_delay = calc_delay(inter_op,inter_ip)  # 计算插值后信号的延迟
# 延迟分配和跳过异常延迟。如果计算的延迟异常大，则跳过此段数据。否则，将其纳入对应油门范围的延迟统计
        if tmp_delay > 20*ov_delay:
            continue
        delay = tmp_delay/(int(samplingRate/100))
        thr_delay[avgThr] = thr_delay[avgThr]+delay
        thr_count[avgThr] += 1
# 计算平均延迟
    for i in range(100):
        if thr_count[i] != 0:
            thr_delay[i]=thr_delay[i]/thr_count[i]

    return thr_delay

filter_delay = get_delay('pitch', 'filter', 0.1)
io_delay = get_delay('pitch', 'io', 0.1)

# 油门数据归一化
x = (thrData/10)-100
# 创建滤波器
b, a = signal.butter(1,0.2)
mask_filt_delay = np.zeros(100, dtype=np.float64)
mask_io_delay = np.zeros(100, dtype=np.float64)
mask_filt_delay = signal.filtfilt(b, a, filter_delay)
mask_io_delay = signal.filtfilt(b, a, io_delay)

# 计算常用油门区间（20%～45%)下的平均延迟
num_bins = 100
general_filt_delay = np.sum(mask_filt_delay[20:45]) / 25
general_io_delay = np.sum(mask_io_delay[20:45]) / 25
# 创建图形和主坐标轴
fig = plt.figure(figsize=(6, 4), dpi= 80)
ax_thr = HostAxes(fig, [0, 0, 0.9, 0.9])  #

# 使用ParasiteAxes在ax_thr上创建两个共享x轴的副轴ax_filt和ax_io，分别用于绘制滤波 器延迟和I/O延迟
ax_filt = ParasiteAxes(ax_thr, sharex=ax_thr)
ax_io = ParasiteAxes(ax_thr, sharex=ax_thr)
ax_thr.parasites.append(ax_filt)
ax_thr.parasites.append(ax_io)

# 设置轴的可见性
ax_thr.axis['right'].set_visible(False)
ax_thr.axis['top'].set_visible(True)
ax_filt.axis['right'].set_visible(True)
ax_filt.axis['right'].major_ticklabels.set_visible(True)
ax_filt.axis['right'].label.set_visible(True)

# 设置轴标签
ax_thr.set_ylabel('Throttle Density', color="sienna")
ax_thr.set_xlabel('Filter and I/O Delay vs. Throttle')
ax_filt.set_ylabel('Filter delay(ms)')
ax_io.set_ylabel('I/O delay(ms)')

# 设置副轴的位置
load_axisline = ax_io.get_grid_helper().new_fixed_axis
ax_io.axis['right2'] = load_axisline(loc='right', axes=ax_io, offset=(40,0))
fig.add_axes(ax_thr)

# 绘制油门密度直方图
ax_thr.set_xlim(0,100)
n, bins, patches = ax_thr.hist(x, num_bins, density=True, color="darkorange")
ax_thr.grid(True,linestyle='-.',axis = 'x')

# 绘制滤波器延迟和I/O延迟曲线并显示常用油门区间（20%～45%)下的延迟值
ax_filt.set_ylabel('Signal Delay (ms)', color='steelblue')
ax_filt.set_ylim(0,max(mask_filt_delay)*1.05)
ax_filt.plot(np.arange(20,45,1),mask_filt_delay[20:45],color='red',linewidth=3)
ax_filt.plot(mask_filt_delay, color='steelblue')
ax_filt.grid(True,linestyle='-.',axis = 'y', color = 'deepskyblue')
ax_filt.text(98, max(mask_filt_delay)*0.95, "Filter delay: %.2f ms"  %general_filt_delay, size= 'large', ha='right')

ax_io.set_ylabel('I/O Delay (ms)', color='g')
ax_io.set_ylim(0,max(mask_io_delay)*1.05)
ax_io.plot(np.arange(20,45,1),mask_io_delay[20:45],color='y',linewidth=3)
ax_io.plot(mask_io_delay, color='g')
ax_io.grid(True,linestyle='-.',axis = 'y',color = 'limegreen')
ax_io.text(98, max(mask_io_delay)*0.85, "I/O delay: %.2f ms"  %general_io_delay, size= 'large', ha='right')

# 调整颜色和样式
ax_filt.axis['right'].label.set_color('steelblue')
ax_io.axis['right2'].label.set_color('green')

ax_filt.axis['right'].major_ticks.set_color('steelblue')
ax_io.axis['right2'].major_ticks.set_color('green')

ax_filt.axis['right'].major_ticklabels.set_color('steelblue')
ax_io.axis['right2'].major_ticklabels.set_color('green')

ax_filt.axis['right'].line.set_color('steelblue')
ax_io.axis['right2'].line.set_color('green')

plt.savefig(BASE/'flight_delay_analysis.png',bbox_inches='tight')
plt.show()

assert np.isfinite(mask_filt_delay).all() and np.isfinite(mask_io_delay).all()
print("PASS：真实BBL解码、延迟计算、油门密度和图形全部执行")
